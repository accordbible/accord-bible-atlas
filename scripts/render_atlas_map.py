#!/usr/bin/env python3
"""
AccordBible 4K UHD (3840x2160) Dark-Mode Cartography Renderer (Production).

Features:
- Natural Earth 1:10m coastlines, rivers, lakes + wide 10m shaded-relief hillshade
  covering Spain/Tarshish (-10°W) to Persia (+62°E) and Sheba (15°N) to Europe (50°N).
- Exact GPS coordinates from exlbli (exlb3.data) + optional explicit lon/lat.
- Automatic verbatim ABT & ABT-TC anchor verse lookup from VersesPlain.
- Automatic non-overlapping label placement with leader lines for dense clusters.
- Multi-style routes (primary gold, return teal dashed, secondary coral dashed, sea cyan)
  and optional translucent territory/region highlights.
- Parallel 4K UHD rendering via Headless Chrome (1920x1080 @ 2x DPR -> 3840x2160 PNG).
"""

import argparse
import base64
import concurrent.futures
import html
import json
import math
import sqlite3
import subprocess
import sys
import tempfile
import time
from pathlib import Path
import opencc

_T2S = opencc.OpenCC("t2s")


def _loc(obj, key, lang):
    """Fetch localized field; for 'sc', fall back to OpenCC t2s conversion of 'tc'."""
    if lang == "sc":
        sc_key = key.replace("_tc", "_sc") if key.endswith("_tc") else ("sc" if key == "tc" else key)
        if sc_key in obj:
            return obj[sc_key]
        return _T2S.convert(obj[key])
    return obj[key]


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"
EXLB_DB = Path("/home/eliran/accordbible/data/data/exlb3.data")
ABT_EN_DB = Path("/home/eliran/dev/ABT/ABT.bible")
ABT_TC_DB = Path("/home/eliran/dev/ABT-TC/ABT-TC.bible")
ABT_SC_DB = Path("/home/eliran/dev/ABT-SC/ABT-SC.bible")

# Wide hillshade crop bounds (from GRAY_HR_SR.tif: lon [-10, 62], lat [15, 50], 4320x2100)
HS_LON_MIN, HS_LON_MAX = -10.0, 62.0
HS_LAT_MIN, HS_LAT_MAX = 15.0, 50.0

BOOK_NAMES_EN = {
    1: "GENESIS", 2: "EXODUS", 3: "LEVITICUS", 4: "NUMBERS", 5: "DEUTERONOMY",
    6: "JOSHUA", 7: "JUDGES", 8: "RUTH", 9: "1 SAMUEL", 10: "2 SAMUEL",
    11: "1 KINGS", 12: "2 KINGS", 13: "1 CHRONICLES", 14: "2 CHRONICLES",
    15: "EZRA", 16: "NEHEMIAH", 17: "ESTHER", 18: "JOB", 19: "PSALMS",
    20: "PROVERBS", 21: "ECCLESIASTES", 22: "SONG OF SONGS", 23: "ISAIAH",
    24: "JEREMIAH", 25: "LAMENTATIONS", 26: "EZEKIEL", 27: "DANIEL",
    28: "HOSEA", 29: "JOEL", 30: "AMOS", 31: "OBADIAH", 32: "JONAH",
    33: "MICAH", 34: "NAHUM", 35: "HABAKKUK", 36: "ZEPHANIAH", 37: "HAGGAI",
    38: "ZECHARIAH", 39: "MALACHI", 40: "MATTHEW", 41: "MARK", 42: "LUKE",
    43: "JOHN", 44: "ACTS", 45: "ROMANS", 46: "1 CORINTHIANS", 47: "2 CORINTHIANS",
    48: "GALATIANS", 49: "EPHESIANS", 50: "PHILIPPIANS", 51: "COLOSSIANS",
    52: "1 THESSALONIANS", 53: "2 THESSALONIANS", 54: "1 TIMOTHY", 55: "2 TIMOTHY",
    56: "TITUS", 57: "PHILEMON", 58: "HEBREWS", 59: "JAMES", 60: "1 PETER",
    61: "2 PETER", 62: "1 JOHN", 63: "2 JOHN", 64: "3 JOHN", 65: "JUDE",
    66: "REVELATION",
}

BOOK_NAMES_TC = {
    1: "創世記", 2: "出埃及記", 3: "利未記", 4: "民數記", 5: "申命記",
    6: "約書亞記", 7: "士師記", 8: "路得記", 9: "撒母耳記上", 10: "撒母耳記下",
    11: "列王紀上", 12: "列王紀下", 13: "歷代志上", 14: "歷代志下",
    15: "以斯拉記", 16: "尼希米記", 17: "以斯帖記", 18: "約伯記", 19: "詩篇",
    20: "箴言", 21: "傳道書", 22: "雅歌", 23: "以賽亞書", 24: "耶利米書",
    25: "耶利米哀歌", 26: "以西結書", 27: "但以理書", 28: "何西阿書", 29: "約珥書",
    30: "阿摩司書", 31: "俄巴底亞書", 32: "約拿書", 33: "彌迦書", 34: "那鴻書",
    35: "哈巴谷書", 36: "西番雅書", 37: "哈該書", 38: "撒迦利亞書", 39: "瑪拉基書",
    40: "馬太福音", 41: "馬可福音", 42: "路加福音", 43: "約翰福音", 44: "使徒行傳",
    45: "羅馬書", 46: "哥林多前書", 47: "哥林多後書", 48: "加拉太書", 49: "以弗所書",
    50: "腓立比書", 51: "歌羅西書", 52: "帖撒羅尼迦前書", 53: "帖撒羅尼迦後書",
    54: "提摩太前書", 55: "提摩太後書", 56: "提多書", 57: "腓利門書", 58: "希伯來書",
    59: "雅各書", 60: "彼得前書", 61: "彼得後書", 62: "約翰一書", 63: "約翰二書",
    64: "約翰三書", 65: "猶大書", 66: "啟示錄",
}


def load_exlbli():
    con = sqlite3.connect(EXLB_DB)
    coords = {}
    for path, loc, lat, lng in con.execute("SELECT path, location, lat, lng FROM exlbli"):
        try:
            coords[path] = (loc, float(lat), float(lng))
        except Exception:
            pass
    con.close()
    return coords


def load_verses_cache(specs):
    """Preload verbatim ABT, ABT-TC, and ABT-SC VersesPlain for all anchor refs."""
    refs = {(s["book"], s["chapter"], s["verse"]) for s in specs}
    out = {"en": {}, "tc": {}, "sc": {}}
    for lang, db in (("en", ABT_EN_DB), ("tc", ABT_TC_DB), ("sc", ABT_SC_DB)):
        if not db.exists():
            continue
        con = sqlite3.connect(db)
        for b, c, v in refs:
            row = con.execute(
                "SELECT Scripture FROM VersesPlain WHERE Book=? AND Chapter=? AND Verse=?",
                (b, c, v),
            ).fetchone()
            if row:
                txt = row[0].strip()
                # Close dangling opening quotation mark when verse is start of multi-verse speech
                if lang == "en" and txt.count("“") > txt.count("”"):
                    txt = txt + "”"
                if lang in ("tc", "sc") and txt.count("「") > txt.count("」"):
                    txt = txt + "」"
                out[lang][(b, c, v)] = txt
        con.close()
    return out


def preload_geojson_layers():
    """Load Natural Earth 10m GeoJSONs once into memory with per-feature bounding boxes."""
    layers = {}
    for key, fname in [
        ("land", "ne_10m_land.geojson"),
        ("lakes", "ne_10m_lakes.geojson"),
        ("riv1", "ne_10m_rivers_lake_centerlines.geojson"),
        ("riv2", "ne_10m_rivers_europe.geojson"),
    ]:
        with open(DATA_DIR / fname, encoding="utf-8") as f:
            gj = json.load(f)
        items = []
        for feat in gj.get("features", []):
            geom = feat.get("geometry")
            if not geom:
                continue
            gtype = geom["type"]
            coords = geom["coordinates"]
            # Compute fast bbox for culling
            xs, ys = [], []
            if gtype == "Polygon":
                for r in coords:
                    for p in r:
                        xs.append(p[0]); ys.append(p[1])
            elif gtype == "MultiPolygon":
                for poly in coords:
                    for r in poly:
                        for p in r:
                            xs.append(p[0]); ys.append(p[1])
            elif gtype == "LineString":
                for p in coords:
                    xs.append(p[0]); ys.append(p[1])
            elif gtype == "MultiLineString":
                for line in coords:
                    for p in line:
                        xs.append(p[0]); ys.append(p[1])
            if not xs:
                continue
            bbox = (min(xs), min(ys), max(xs), max(ys))
            # Skip features entirely outside the wide Biblical World (-15..68, 10..55)
            if bbox[2] < -15 or bbox[0] > 68 or bbox[3] < 10 or bbox[1] > 55:
                continue
            items.append((gtype, coords, bbox))
        layers[key] = items
    return layers


def filter_layer(items, bounds, pad=2.5):
    lon_min = bounds["lon_min"] - pad
    lon_max = bounds["lon_max"] + pad
    lat_min = bounds["lat_min"] - pad
    lat_max = bounds["lat_max"] + pad
    out = []
    for gtype, coords, (x0, y0, x1, y1) in items:
        if x1 < lon_min or x0 > lon_max or y1 < lat_min or y0 > lat_max:
            continue
        out.append((gtype, coords))
    return out


class Projector:
    """Cosine-latitude aspect-corrected equirectangular projector."""

    def __init__(self, bounds, width, height):
        self.width = width
        self.height = height
        lon_min, lon_max = bounds["lon_min"], bounds["lon_max"]
        lat_min, lat_max = bounds["lat_min"], bounds["lat_max"]
        self.center_lat = 0.5 * (lat_min + lat_max)
        self.cos_lat = math.cos(math.radians(self.center_lat))

        geo_w = (lon_max - lon_min) * self.cos_lat
        geo_h = lat_max - lat_min
        self.scale = min(width / geo_w, height / geo_h)

        actual_lon_span = (width / self.scale) / self.cos_lat
        actual_lat_span = height / self.scale
        mid_lon = 0.5 * (lon_min + lon_max)
        mid_lat = 0.5 * (lat_min + lat_max)
        self.lon_min = mid_lon - actual_lon_span / 2.0
        self.lon_max = mid_lon + actual_lon_span / 2.0
        self.lat_min = mid_lat - actual_lat_span / 2.0
        self.lat_max = mid_lat + actual_lat_span / 2.0

    def project(self, lon, lat):
        x = (lon - self.lon_min) * self.cos_lat * self.scale
        y = (self.lat_max - lat) * self.scale
        return x, y

    def km_per_px(self):
        return 111.32 / self.scale


def coords_to_path(ring, proj, close=False):
    pts = [proj.project(p[0], p[1]) for p in ring]
    if len(pts) < 2:
        return ""
    parts = [f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"]
    parts.extend(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    if close:
        parts.append("Z")
    return "".join(parts)


def features_to_svg_d(features, proj, close=False):
    chunks = []
    for gtype, coords in features:
        if gtype == "Polygon":
            for r in coords:
                d = coords_to_path(r, proj, close=True)
                if d:
                    chunks.append(d)
        elif gtype == "MultiPolygon":
            for poly in coords:
                for r in poly:
                    d = coords_to_path(r, proj, close=True)
                    if d:
                        chunks.append(d)
        elif gtype == "LineString":
            d = coords_to_path(coords, proj, close=close)
            if d:
                chunks.append(d)
        elif gtype == "MultiLineString":
            for line in coords:
                d = coords_to_path(line, proj, close=close)
                if d:
                    chunks.append(d)
    return " ".join(chunks)


def catmull_rom_segments(pts, tension=0.35):
    segs = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(n - 1, i + 2)]
        cp1 = (p1[0] + (p2[0] - p0[0]) * tension / 2.0, p1[1] + (p2[1] - p0[1]) * tension / 2.0)
        cp2 = (p2[0] - (p3[0] - p1[0]) * tension / 2.0, p2[1] - (p3[1] - p1[1]) * tension / 2.0)
        segs.append((p1, cp1, cp2, p2))
    return segs


def bezier_point_and_angle(p1, cp1, cp2, p2, t=0.5):
    u = 1.0 - t
    x = u**3 * p1[0] + 3 * u**2 * t * cp1[0] + 3 * u * t**2 * cp2[0] + t**3 * p2[0]
    y = u**3 * p1[1] + 3 * u**2 * t * cp1[1] + 3 * u * t**2 * cp2[1] + t**3 * p2[1]
    dx = 3 * u**2 * (cp1[0] - p1[0]) + 6 * u * t * (cp2[0] - cp1[0]) + 3 * t**2 * (p2[0] - cp2[0])
    dy = 3 * u**2 * (cp1[1] - p1[1]) + 6 * u * t * (cp2[1] - cp1[1]) + 3 * t**2 * (p2[1] - cp2[1])
    return x, y, math.degrees(math.atan2(dy, dx))


def catmull_rom_svg_path(pts, tension=0.35):
    if len(pts) < 2:
        return ""
    if len(pts) == 2:
        return f"M{pts[0][0]:.2f},{pts[0][1]:.2f} L{pts[1][0]:.2f},{pts[1][1]:.2f}"
    d = [f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"]
    for _, cp1, cp2, p2 in catmull_rom_segments(pts, tension):
        d.append(f"C{cp1[0]:.2f},{cp1[1]:.2f} {cp2[0]:.2f},{cp2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}")
    return " ".join(d)


def compute_scale_bar(km_per_px):
    candidates = [10, 20, 25, 40, 50, 75, 100, 150, 200, 250, 300, 400, 500, 750, 1000]
    best_km = 100
    for km in candidates:
        px = km / km_per_px
        if 105 <= px <= 220:
            best_km = km
            break
    else:
        # pick closest to 150px
        best_km = min(candidates, key=lambda k: abs((k / km_per_px) - 150))
    px = best_km / km_per_px
    miles = max(1, round(best_km * 0.621371))
    return best_km, miles, px


def estimate_text_width(text, is_tc):
    w = 0.0
    for ch in text:
        if ord(ch) > 127:
            w += 16.8 if is_tc else 15.5
        else:
            w += 9.2
    return w + 8.0


def rects_overlap(a, b, pad=4.0):
    return not (a[2] + pad < b[0] or b[2] + pad < a[0] or a[3] + pad < b[1] or b[3] + pad < a[1])


def place_labels_smart(stops_xy, lang, map_w, map_h, route_samples):
    """
    Automatic non-overlapping label placement with leader-line fallback.
    Respects manual label_dx / label_dy if provided in stop spec.
    """
    is_tc = lang in ("tc", "sc")
    # Reserved UI boxes: compass rose (top-right), scale bar (bottom-left), legend (bottom-right)
    reserved = [
        (map_w - 115, 12, map_w - 10, 115),
        (10, map_h - 75, 270, map_h - 10),
        (map_w - 360, map_h - 90, map_w - 10, map_h - 10),
    ]
    pin_rects = [(x - 14, y - 14, x + 14, y + 14) for _, x, y in stops_xy]
    placed_rects = []
    results = []

    # Candidate offsets: close ring first, then medium & extended leader rings
    close_cands = [
        (16, 5, "start", False),
        (-16, 5, "end", False),
        (0, -18, "middle", False),
        (0, 26, "middle", False),
        (15, -13, "start", False),
        (-15, -13, "end", False),
        (15, 22, "start", False),
        (-15, 22, "end", False),
    ]
    far_cands = []
    for dist in (46, 72, 98):
        for ang_deg in (0, 180, -30, 30, -150, 150, -60, 60, -120, 120, -90, 90):
            rad = math.radians(ang_deg)
            dx = dist * math.cos(rad)
            dy = dist * math.sin(rad) + 5
            anchor = "start" if dx > 12 else ("end" if dx < -12 else "middle")
            far_cands.append((dx, dy, anchor, True))

    all_cands = close_cands + far_cands

    for idx, (st, x, y) in enumerate(stops_xy):
        name = _loc(st, "name_tc" if lang in ("tc", "sc") else "name_en", lang)
        tw = estimate_text_width(name, is_tc)
        th = 20.0

        def make_rect(lx, ly, anchor):
            if anchor == "start":
                return (lx, ly - 15, lx + tw, ly + 5)
            elif anchor == "end":
                return (lx - tw, ly - 15, lx, ly + 5)
            return (lx - tw / 2, ly - 15, lx + tw / 2, ly + 5)

        if "label_dx" in st and "label_dy" in st:
            dx, dy = st["label_dx"], st["label_dy"]
            anchor = st.get("anchor", "start")
            leader = bool(st.get("leader", math.hypot(dx, dy) > 28))
            lx, ly = x + dx, y + dy
            placed_rects.append(make_rect(lx, ly, anchor))
            results.append((st, x, y, lx, ly, anchor, leader))
            continue

        best = None
        best_score = 1e18
        for dx, dy, anchor, leader in all_cands:
            lx, ly = x + dx, y + dy
            rect = make_rect(lx, ly, anchor)
            score = 0.0
            # Out of bounds penalty
            if rect[0] < 14 or rect[2] > map_w - 14 or rect[1] < 16 or rect[3] > map_h - 24:
                score += 50000.0
            # Overlap with reserved UI boxes
            for rb in reserved:
                if rects_overlap(rect, rb, pad=6):
                    score += 15000.0
            # Overlap with any pin
            for pr in pin_rects:
                if rects_overlap(rect, pr, pad=3):
                    score += 8000.0
            # Overlap with already-placed labels
            for lr in placed_rects:
                if rects_overlap(rect, lr, pad=5):
                    score += 12000.0
            # Proximity to route samples
            for rx, ry in route_samples:
                if rect[0] - 4 <= rx <= rect[2] + 4 and rect[1] - 4 <= ry <= rect[3] + 4:
                    score += 350.0
            # Slight preference for close clean labels over long leader lines
            score += (math.hypot(dx, dy) * 2.2) + (45.0 if leader else 0.0)
            if score < best_score:
                best_score = score
                best = (lx, ly, anchor, leader, rect)
                if score < 60.0:
                    break

        lx, ly, anchor, leader, rect = best
        placed_rects.append(rect)
        results.append((st, x, y, lx, ly, anchor, leader))

    return results


def b64_uri(path, mime="image/png"):
    raw = Path(path).read_bytes()
    return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"


def build_html(spec, lang, exlbli, verses_cache, geo_layers, hillshade_uri, badge_uri):
    map_w, map_h = 1260, 820
    proj = Projector(spec["bounds"], map_w, map_h)

    view_bounds = {
        "lon_min": proj.lon_min,
        "lon_max": proj.lon_max,
        "lat_min": proj.lat_min,
        "lat_max": proj.lat_max,
    }
    land_feats = filter_layer(geo_layers["land"], view_bounds, pad=4.0)
    lake_feats = filter_layer(geo_layers["lakes"], view_bounds, pad=1.5)
    riv1_feats = filter_layer(geo_layers["riv1"], view_bounds, pad=2.0)
    riv2_feats = filter_layer(geo_layers["riv2"], view_bounds, pad=2.0)

    land_d = features_to_svg_d(land_feats, proj, close=True)
    lake_d = features_to_svg_d(lake_feats, proj, close=True)
    riv_d = features_to_svg_d(riv1_feats + riv2_feats, proj, close=False)

    # Wide hillshade placement
    hs_x0, hs_y0 = proj.project(HS_LON_MIN, HS_LAT_MAX)
    hs_x1, hs_y1 = proj.project(HS_LON_MAX, HS_LAT_MIN)
    hs_w = hs_x1 - hs_x0
    hs_h = hs_y1 - hs_y0

    # Graticule lines
    lon_span = proj.lon_max - proj.lon_min
    step = 10 if lon_span > 35 else (5 if lon_span > 14 else (2 if lon_span > 6 else (1 if lon_span > 2.2 else 0.5)))
    grat_lines = []
    grat_labels = []
    lon_cur = math.ceil(proj.lon_min / step) * step
    while lon_cur <= proj.lon_max + 1e-6:
        x, _ = proj.project(lon_cur, proj.center_lat)
        grat_lines.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{map_h}" class="grat"/>')
        if 38 < x < map_w - 38:
            lbl = f"{abs(lon_cur):.1f}°{'W' if lon_cur < 0 else 'E'}" if step < 1 else f"{abs(int(round(lon_cur)))}°{'W' if lon_cur < 0 else 'E'}"
            grat_labels.append(f'<text x="{x:.1f}" y="{map_h - 8}" class="grat-lbl" text-anchor="middle">{lbl}</text>')
        lon_cur += step
    lat_cur = math.ceil(proj.lat_min / step) * step
    while lat_cur <= proj.lat_max + 1e-6:
        _, y = proj.project(proj.lon_min, lat_cur)
        grat_lines.append(f'<line x1="0" y1="{y:.1f}" x2="{map_w}" y2="{y:.1f}" class="grat"/>')
        if 25 < y < map_h - 32:
            lbl = f"{lat_cur:.1f}°N" if step < 1 else f"{int(round(lat_cur))}°N"
            grat_labels.append(f'<text x="10" y="{y - 4:.1f}" class="grat-lbl">{lbl}</text>')
        lat_cur += step

    def resolve_pt(item):
        if "bl_id" in item and item["bl_id"] in exlbli:
            _, lat, lon = exlbli[item["bl_id"]]
            return proj.project(lon, lat)
        return proj.project(item["lon"], item["lat"])

    # Optional highlighted regions / territories
    regions_svg = []
    for reg in spec.get("regions", []):
        pts = [proj.project(p[0], p[1]) for p in reg["polygon"]]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
        color = reg.get("color", "#F2BE5C")
        regions_svg.append(
            f'<path d="{d}" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-opacity="0.55" stroke-width="1.6" stroke-dasharray="6 4"/>'
        )

    # Routes SVG + sample points for smart label avoidance
    routes_svg = []
    route_samples = []
    style_map = {
        "primary": ("route-glow", "route-main", "chev-main"),
        "return": ("route-ret-glow", "route-ret", "chev-ret"),
        "secondary": ("route-sec-glow", "route-sec", "chev-sec"),
        "sea": ("route-sea-glow", "route-sea", "chev-sea"),
    }
    for rt in spec.get("routes", []):
        pts = [resolve_pt(p) for p in rt["points"]]
        if len(pts) < 2:
            continue
        d = catmull_rom_svg_path(pts, tension=0.35)
        st_name = rt.get("style", "primary")
        glow_cls, line_cls, chev_cls = style_map.get(st_name, style_map["primary"])
        routes_svg.append(f'<path d="{d}" class="{glow_cls}"/>')
        routes_svg.append(f'<path d="{d}" class="{line_cls}"/>')
        show_arrows = rt.get("arrows", True)
        for p1, cp1, cp2, p2 in catmull_rom_segments(pts, tension=0.35):
            for t in (0.25, 0.5, 0.75):
                sx, sy, _ = bezier_point_and_angle(p1, cp1, cp2, p2, t=t)
                route_samples.append((sx, sy))
            seg_len = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
            if show_arrows and seg_len >= 52:
                mx, my, ang = bezier_point_and_angle(p1, cp1, cp2, p2, t=0.5)
                routes_svg.append(
                    f'<path d="M-5.5,-4.5 L4.5,0 L-5.5,4.5" class="{chev_cls}" transform="translate({mx:.1f},{my:.1f}) rotate({ang:.1f})"/>'
                )

    # Water & region labels
    geo_labels_svg = []
    lkey = "tc" if lang in ("tc", "sc") else "en"
    for wl in spec.get("water_labels", []):
        x, y = proj.project(wl["lon"], wl["lat"])
        geo_labels_svg.append(f'<text x="{x:.1f}" y="{y:.1f}" class="water-lbl" text-anchor="middle">{html.escape(_loc(wl, lkey, lang))}</text>')
    for rl in spec.get("region_labels", []):
        x, y = proj.project(rl["lon"], rl["lat"])
        cls = "river-lbl" if rl.get("italic") else "region-lbl"
        geo_labels_svg.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="middle">{html.escape(_loc(rl, lkey, lang))}</text>')

    # Smart label placement for stops
    stops_xy = [(st, *resolve_pt(st)) for st in spec["stops"]]
    placed = place_labels_smart(stops_xy, lang, map_w, map_h, route_samples)

    pins_svg = []
    labels_svg = []
    for st, x, y, lx, ly, anchor, leader in placed:
        name = html.escape(_loc(st, f"name_{lkey}", lang))
        if leader:
            tx = lx - 4 if anchor == "start" else (lx + 4 if anchor == "end" else lx)
            labels_svg.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ly - 4:.1f}" class="leader"/>')
        labels_svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" class="stop-lbl-halo" text-anchor="{anchor}">{name}</text>')
        labels_svg.append(f'<text x="{lx:.1f}" y="{ly:.1f}" class="stop-lbl" text-anchor="{anchor}">{name}</text>')
        pin_color = st.get("color")
        dot_attr = f'fill="{pin_color}" stroke="#FFF4D4" stroke-width="1.1"' if pin_color else 'class="pin-dot"'
        pins_svg.append(
            f'<g class="pin" transform="translate({x:.1f},{y:.1f})">'
            f'<circle r="13.5" class="pin-halo"/>'
            f'<circle r="10.5" {dot_attr}/>'
            f'<text y="4" class="pin-num" text-anchor="middle">{st["num"]}</text>'
            f'</g>'
        )

    # Scale bar
    km, miles, sb_px = compute_scale_bar(proj.km_per_px())
    sb_x, sb_y = 26, map_h - 46

    # Legend items
    legend_html = ""
    if spec.get("legend"):
        items = []
        leg_cls_map = {"primary": "leg-main", "return": "leg-ret", "secondary": "leg-sec", "sea": "leg-sea"}
        for lg in spec["legend"]:
            cls = leg_cls_map.get(lg.get("style", "primary"), "leg-main")
            items.append(f'<div class="leg-item"><span class="leg-line {cls}"></span><span>{html.escape(_loc(lg, lkey, lang))}</span></div>')
        legend_html = f'<div class="map-legend">{"".join(items)}</div>'

    # Sidebar stops (adaptive density for 6..12 stops)
    n_stops = len(spec["stops"])
    dense = n_stops >= 9
    very_dense = n_stops >= 11
    stops_html = []
    for st in spec["stops"]:
        stops_html.append(
            f'<div class="stop-row">'
            f'  <div class="stop-badge">{st["num"]}</div>'
            f'  <div class="stop-text">'
            f'    <div class="stop-name">{html.escape(_loc(st, f"name_{lkey}", lang))}</div>'
            f'    <div class="stop-note">{html.escape(_loc(st, f"note_{lkey}", lang))}</div>'
            f'  </div>'
            f'</div>'
        )

    is_sc = (lang == "sc")
    is_tc = lang in ("tc", "sc")
    title = html.escape(_loc(spec, f"title_{lkey}", lang))
    subtitle = html.escape(_loc(spec, f"subtitle_{lkey}", lang))
    b, c, v = spec["book"], spec["chapter"], spec["verse"]
    if is_sc:
        default_ref = f"{_T2S.convert(BOOK_NAMES_TC[b])} {c}:{v}（ABT-SC）"
    elif lang == "tc":
        default_ref = f"{BOOK_NAMES_TC[b]} {c}:{v}（ABT-TC）"
    else:
        default_ref = f"{BOOK_NAMES_EN[b]} {c}:{v} (ABT)"
    if f"quote_ref_{lang}" in spec:
        quote_ref = html.escape(spec[f"quote_ref_{lang}"])
    elif is_sc and "quote_ref_tc" in spec:
        quote_ref = html.escape(_T2S.convert(spec["quote_ref_tc"]).replace("ABT-TC", "ABT-SC"))
    else:
        quote_ref = html.escape(default_ref)
    if f"quote_{lang}" in spec:
        quote_raw = spec[f"quote_{lang}"]
    elif is_sc and "quote_tc" in spec:
        quote_raw = _T2S.convert(spec["quote_tc"])
    else:
        quote_raw = verses_cache[lang].get((b, c, v), "")
    quote_txt = html.escape(quote_raw)
    sidebar_title = html.escape(_loc(spec, f"sidebar_title_{lkey}", lang))
    if is_sc:
        footer_right = "ABT-SC · 同心圣经地图集"
        font_sans = "'Noto Sans CJK SC', 'Inter', sans-serif"
        font_display = "'Noto Serif CJK SC', 'Inter Display', serif"
        html_lang = "zh-Hans"
    elif lang == "tc":
        footer_right = "ABT-TC · 同心聖經地圖集"
        font_sans = "'Noto Sans CJK TC', 'Inter', sans-serif"
        font_display = "'Noto Serif CJK TC', 'Inter Display', serif"
        html_lang = "zh-Hant"
    else:
        footer_right = "ABT · AccordBible Atlas"
        font_sans = "'Inter', 'Noto Sans CJK TC', sans-serif"
        font_display = "'Inter Display', 'Inter', sans-serif"
        html_lang = "en"
    scale_label = f"{km} 公里 / {miles} 英里" if is_tc else f"{km} km  /  {miles} mi"

    # Trim quote font slightly if verse is very long
    q_size = ("17px" if len(quote_raw) > 150 else "19px") if is_tc else ("16px" if len(quote_raw) > 185 else "18px")

    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8"/>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1920px; height: 1080px; overflow: hidden;
    background: radial-gradient(circle at 25% 18%, #151E2B 0%, #0D131C 58%, #090E15 100%);
    color: #E6EDF6;
    font-family: {font_sans};
    -webkit-font-smoothing: antialiased;
  }}
  .top-bar {{
    position: absolute; top: 0; left: 0; right: 0; height: 5px;
    background: linear-gradient(90deg, #D99B38 0%, #F5C76B 50%, #D99B38 100%);
  }}
  .page {{
    width: 1920px; height: 1080px;
    padding: 36px 52px 26px 52px;
    display: flex; flex-direction: column;
  }}
  .header {{ margin-bottom: 22px; }}
  .title {{
    font-family: {font_display};
    font-size: {'42px' if is_tc else '40px'};
    font-weight: 800;
    letter-spacing: {'0.05em' if is_tc else '0.035em'};
    color: #F2BE5C;
    line-height: 1.12;
    text-shadow: 0 2px 18px rgba(242, 190, 92, 0.18);
  }}
  .subtitle {{
    margin-top: 6px;
    font-size: {'18.5px' if is_tc else '16.5px'};
    font-weight: 500;
    letter-spacing: {'0.09em' if is_tc else '0.15em'};
    color: #8EA4BE;
  }}
  .content {{ display: flex; gap: 28px; flex: 1; min-height: 0; }}
  .map-frame {{
    position: relative;
    width: {map_w}px; height: {map_h}px;
    border-radius: 16px;
    overflow: hidden;
    background: #0A131E;
    border: 1.5px solid #263648;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55), inset 0 0 0 1px rgba(255,255,255,0.03);
    flex-shrink: 0;
  }}
  .map-legend {{
    position: absolute; bottom: 16px; right: 20px;
    background: rgba(11, 18, 28, 0.86);
    border: 1px solid rgba(72, 102, 134, 0.45);
    border-radius: 10px;
    padding: 9px 15px;
    display: flex; flex-direction: column; gap: 6px;
    backdrop-filter: blur(6px);
  }}
  .leg-item {{ display: flex; align-items: center; gap: 10px; font-size: 13.5px; color: #CBD8E6; font-weight: 500; }}
  .leg-line {{ width: 28px; height: 3.5px; border-radius: 2px; display: inline-block; }}
  .leg-main {{ background: #F2BE5C; box-shadow: 0 0 8px rgba(242,190,92,0.55); }}
  .leg-ret {{ background: repeating-linear-gradient(90deg, #4FD1C5 0 7px, transparent 7px 11px); }}
  .leg-sec {{ background: repeating-linear-gradient(90deg, #F687B3 0 7px, transparent 7px 11px); }}
  .leg-sea {{ background: repeating-linear-gradient(90deg, #63B3ED 0 5px, transparent 5px 9px); }}

  .sidebar {{ flex: 1; display: flex; flex-direction: column; gap: 18px; min-width: 0; height: {map_h}px; }}
  .card {{
    background: linear-gradient(180deg, rgba(25, 34, 47, 0.92) 0%, rgba(19, 26, 36, 0.95) 100%);
    border: 1.2px solid #2A3A4E;
    border-radius: 16px;
    padding: 20px 24px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
  }}
  .quote-card {{ flex-shrink: 0; }}
  .quote-header {{
    display: flex; align-items: center; gap: 10px;
    font-size: 13.5px; font-weight: 700; letter-spacing: 0.12em;
    color: #C79A4B; margin-bottom: 8px;
  }}
  .quote-mark {{ font-size: 24px; line-height: 1; color: #F2BE5C; font-family: Georgia, serif; }}
  .quote-body {{
    font-size: {q_size};
    line-height: {'1.50' if is_tc else '1.42'};
    color: #F0F5FA; font-weight: 400;
  }}
  .stops-card {{
    flex: 1; display: flex; flex-direction: column; min-height: 0;
    padding: {'15px 22px' if very_dense else ('18px 24px' if dense else '22px 26px')};
  }}
  .stops-title {{
    font-size: 14px; font-weight: 700; letter-spacing: 0.12em;
    color: #F2BE5C; margin-bottom: {'9px' if very_dense else ('12px' if dense else '16px')};
    padding-bottom: 9px;
    border-bottom: 1px solid rgba(142, 164, 190, 0.16);
  }}
  .stops-list {{
    display: flex; flex-direction: column; justify-content: space-between;
    flex: 1; gap: {'4px' if very_dense else ('6px' if dense else '10px')};
  }}
  .stop-row {{ display: flex; align-items: flex-start; gap: 12px; }}
  .stop-badge {{
    width: {'22px' if very_dense else ('25px' if dense else '28px')};
    height: {'22px' if very_dense else ('25px' if dense else '28px')};
    border-radius: 50%;
    background: linear-gradient(135deg, #F5C96E 0%, #D99B38 100%);
    color: #0D131C;
    font-size: {'12px' if very_dense else ('13.5px' if dense else '14.5px')};
    font-weight: 800;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0; margin-top: 2px;
    box-shadow: 0 2px 8px rgba(242, 190, 92, 0.3);
  }}
  .stop-name {{
    font-size: {'14.5px' if very_dense else ('15.5px' if dense else '17px')};
    font-weight: 700; color: #F2F6FB; line-height: 1.22;
  }}
  .stop-note {{
    font-size: {'12.5px' if very_dense else ('13.2px' if dense else '14.2px')};
    color: #9BB0C9; line-height: 1.28; margin-top: 1.5px;
  }}
  .footer {{ margin-top: 18px; display: flex; align-items: center; justify-content: space-between; }}
  .brand-left {{ display: flex; align-items: center; gap: 12px; }}
  .brand-badge {{ width: 34px; height: 34px; border-radius: 7px; box-shadow: 0 2px 10px rgba(0, 0, 0, 0.45); }}
  .brand-url {{ font-family: 'Inter', sans-serif; font-size: 16.5px; font-weight: 500; color: #C5D3E3; letter-spacing: 0.02em; }}
  .brand-right {{ font-size: 16px; font-weight: 500; color: #7C92AC; letter-spacing: 0.04em; }}

  svg.atlas {{ width: 100%; height: 100%; display: block; }}
  .grat {{ stroke: rgba(120, 160, 200, 0.11); stroke-width: 1; stroke-dasharray: 4 6; }}
  .grat-lbl {{ fill: rgba(145, 175, 205, 0.48); font-size: 11px; font-family: 'Inter', sans-serif; font-weight: 500; }}
  .land-base {{ fill: #182330; }}
  .coast-glow {{ fill: none; stroke: rgba(56, 189, 248, 0.22); stroke-width: 4.5; stroke-linejoin: round; }}
  .coast-line {{ fill: none; stroke: #3E7B96; stroke-width: 1.35; stroke-linejoin: round; }}
  .lake-fill {{ fill: #0D1B2A; stroke: #3E8BA8; stroke-width: 1.1; }}
  .river-glow {{ fill: none; stroke: rgba(56, 189, 248, 0.18); stroke-width: 4.2; stroke-linecap: round; stroke-linejoin: round; }}
  .river-line {{ fill: none; stroke: #3B8FA8; stroke-width: 1.45; stroke-linecap: round; stroke-linejoin: round; }}
  .water-lbl {{
    fill: rgba(110, 172, 204, 0.46);
    font-size: {'15px' if is_tc else '13.5px'}; font-weight: 600;
    letter-spacing: {'0.28em' if is_tc else '0.26em'}; font-style: italic;
  }}
  .region-lbl {{
    fill: rgba(176, 198, 222, 0.30);
    font-size: {'16px' if is_tc else '14px'}; font-weight: 700;
    letter-spacing: {'0.24em' if is_tc else '0.22em'};
  }}
  .river-lbl {{
    fill: rgba(102, 184, 212, 0.56);
    font-size: 12.5px; font-weight: 500; font-style: italic; letter-spacing: 0.06em;
  }}
  .route-glow {{ fill: none; stroke: rgba(242, 190, 92, 0.32); stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
  .route-main {{ fill: none; stroke: #F2BE5C; stroke-width: 3.2; stroke-linecap: round; stroke-linejoin: round; }}
  .route-ret-glow {{ fill: none; stroke: rgba(79, 209, 197, 0.24); stroke-width: 7.5; stroke-linecap: round; }}
  .route-ret {{ fill: none; stroke: #4FD1C5; stroke-width: 2.6; stroke-dasharray: 9 7; stroke-linecap: round; }}
  .route-sec-glow {{ fill: none; stroke: rgba(246, 135, 179, 0.24); stroke-width: 7.5; stroke-linecap: round; }}
  .route-sec {{ fill: none; stroke: #F687B3; stroke-width: 2.6; stroke-dasharray: 9 6; stroke-linecap: round; }}
  .route-sea-glow {{ fill: none; stroke: rgba(99, 179, 237, 0.26); stroke-width: 7.5; stroke-linecap: round; }}
  .route-sea {{ fill: none; stroke: #63B3ED; stroke-width: 2.6; stroke-dasharray: 6 6; stroke-linecap: round; }}
  .chev-main {{ fill: none; stroke: #FFE199; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }}
  .chev-ret {{ fill: none; stroke: #81E6D9; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }}
  .chev-sec {{ fill: none; stroke: #FBB6CE; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }}
  .chev-sea {{ fill: none; stroke: #90CDF4; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }}
  .leader {{ stroke: rgba(226, 236, 248, 0.62); stroke-width: 1.25; }}
  .pin-halo {{ fill: rgba(10, 17, 26, 0.85); stroke: rgba(242, 190, 92, 0.45); stroke-width: 1.4; }}
  .pin-dot {{ fill: url(#goldGrad); stroke: #FFF4D4; stroke-width: 1.1; }}
  .pin-num {{ fill: #0C121B; font-size: 12.5px; font-weight: 800; font-family: 'Inter', sans-serif; }}
  .stop-lbl-halo {{
    fill: none; stroke: rgba(9, 15, 24, 0.92); stroke-width: 5.5; stroke-linejoin: round;
    font-size: {'16px' if is_tc else '15px'}; font-weight: 700;
  }}
  .stop-lbl {{
    fill: #F5F8FC;
    font-size: {'16px' if is_tc else '15px'}; font-weight: 700;
  }}
</style>
</head>
<body>
  <div class="top-bar"></div>
  <div class="page">
    <div class="header">
      <div class="title">{title}</div>
      <div class="subtitle">{subtitle}</div>
    </div>
    <div class="content">
      <div class="map-frame">
        <svg class="atlas" viewBox="0 0 {map_w} {map_h}" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="oceanGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#0B1522"/>
              <stop offset="55%" stop-color="#0D1A29"/>
              <stop offset="100%" stop-color="#09121D"/>
            </linearGradient>
            <linearGradient id="goldGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#F9D584"/>
              <stop offset="100%" stop-color="#D79630"/>
            </linearGradient>
            <clipPath id="landClip">
              <path d="{land_d}"/>
            </clipPath>
            <filter id="darkRelief">
              <feColorMatrix type="matrix" values="
                0.20 0    0    0 0.015
                0    0.24 0    0 0.03
                0    0    0.30 0 0.055
                0    0    0    1 0"/>
            </filter>
          </defs>

          <rect width="{map_w}" height="{map_h}" fill="url(#oceanGrad)"/>
          {"".join(grat_lines)}
          <path d="{land_d}" class="land-base"/>
          <image href="{hillshade_uri}" x="{hs_x0:.2f}" y="{hs_y0:.2f}" width="{hs_w:.2f}" height="{hs_h:.2f}"
                 preserveAspectRatio="none" clip-path="url(#landClip)" filter="url(#darkRelief)" opacity="0.72"/>
          <path d="{land_d}" class="coast-glow"/>
          <path d="{land_d}" class="coast-line"/>
          <path d="{riv_d}" class="river-glow"/>
          <path d="{riv_d}" class="river-line"/>
          <path d="{lake_d}" class="lake-fill"/>
          {"".join(regions_svg)}
          {"".join(geo_labels_svg)}
          {"".join(routes_svg)}
          {"".join(labels_svg)}
          {"".join(pins_svg)}
          {"".join(grat_labels)}

          <!-- Compass Rose -->
          <g transform="translate({map_w - 64}, 64)" opacity="0.82">
            <circle r="34" fill="rgba(10,18,28,0.65)" stroke="rgba(160,188,216,0.32)" stroke-width="1.2"/>
            <circle r="27" fill="none" stroke="rgba(160,188,216,0.18)" stroke-width="0.9"/>
            <polygon points="0,-28 5,-5 0,-9 -5,-5" fill="#F2BE5C"/>
            <polygon points="0,28 5,5 0,9 -5,5" fill="#7D98B5"/>
            <polygon points="28,0 5,5 9,0 5,-5" fill="#7D98B5"/>
            <polygon points="-28,0 -5,5 -9,0 -5,-5" fill="#7D98B5"/>
            <circle r="3" fill="#F2BE5C"/>
            <text y="-36" text-anchor="middle" fill="#F2BE5C" font-size="11.5" font-weight="700" font-family="Inter, sans-serif">N</text>
          </g>

          <!-- Dynamic Scale Bar -->
          <g transform="translate({sb_x}, {sb_y})">
            <rect x="-10" y="-14" width="{sb_px + 22:.1f}" height="38" rx="7" fill="rgba(10,18,28,0.78)" stroke="rgba(72,102,134,0.42)" stroke-width="1"/>
            <line x1="0" y1="8" x2="{sb_px:.1f}" y2="8" stroke="#CBD8E6" stroke-width="2.2"/>
            <line x1="0" y1="2" x2="0" y2="12" stroke="#CBD8E6" stroke-width="2"/>
            <line x1="{sb_px/2:.1f}" y1="4" x2="{sb_px/2:.1f}" y2="12" stroke="#8EA4BE" stroke-width="1.4"/>
            <line x1="{sb_px:.1f}" y1="2" x2="{sb_px:.1f}" y2="12" stroke="#CBD8E6" stroke-width="2"/>
            <text x="{sb_px/2:.1f}" y="-1" text-anchor="middle" fill="#CBD8E6" font-size="12" font-weight="600" font-family="Inter, Noto Sans CJK TC, sans-serif">{scale_label}</text>
          </g>
        </svg>
        {legend_html}
      </div>

      <div class="sidebar">
        <div class="card quote-card">
          <div class="quote-header">
            <span class="quote-mark">“</span>
            <span>{quote_ref}</span>
          </div>
          <div class="quote-body">{quote_txt}</div>
        </div>
        <div class="card stops-card">
          <div class="stops-title">{sidebar_title}</div>
          <div class="stops-list">
            {"".join(stops_html)}
          </div>
        </div>
      </div>
    </div>

    <div class="footer">
      <div class="brand-left">
        <img class="brand-badge" src="{badge_uri}" alt="AccordBible"/>
        <span class="brand-url">https://accordbible.org</span>
      </div>
      <div class="brand-right">{footer_right}</div>
    </div>
  </div>
</body>
</html>
"""


def render_png(html_str, out_png):
    with tempfile.TemporaryDirectory() as td:
        html_path = Path(td) / "map.html"
        html_path.write_text(html_str, encoding="utf-8")
        cmd = [
            "google-chrome",
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            "--window-size=1920,1080",
            "--force-device-scale-factor=2",
            f"--screenshot={out_png}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec_path", nargs="?", default=str(DATA_DIR / "atlas_manifest.json"))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--langs", nargs="+", default=["en", "tc", "sc"], choices=["en", "tc", "sc"])
    ap.add_argument("--only", nargs="*", help="Only render these map IDs")
    args = ap.parse_args()

    t0 = time.time()
    specs = json.loads(Path(args.spec_path).read_text(encoding="utf-8"))
    if args.only:
        want = set(args.only)
        specs = [s for s in specs if s["id"] in want]

    exlbli = load_exlbli()
    verses_cache = load_verses_cache(specs)
    geo_layers = preload_geojson_layers()
    hillshade_uri = b64_uri(DATA_DIR / "biblical_hillshade_wide.png")
    badge_uri = b64_uri(ASSETS_DIR / "accordbible_badge_96.png")

    jobs = []
    for spec in specs:
        mid = spec["id"]
        for lang in args.langs:
            out_dir = BASE_DIR / lang
            out_dir.mkdir(parents=True, exist_ok=True)
            out_png = out_dir / f"{mid}.png"
            if args.skip_existing and out_png.exists() and out_png.stat().st_size > 100_000:
                continue
            jobs.append((spec, lang, out_png))

    print(f"Prepared {len(jobs)} 4K render jobs ({len(specs)} maps) in {time.time()-t0:.1f}s; workers={args.workers}")

    def run_one(job):
        spec, lang, out_png = job
        html_str = build_html(spec, lang, exlbli, verses_cache, geo_layers, hillshade_uri, badge_uri)
        render_png(html_str, out_png)
        return out_png

    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(run_one, j) for j in jobs]
        for fut in concurrent.futures.as_completed(futs):
            p = fut.result()
            done += 1
            if done % 10 == 0 or done == len(jobs):
                print(f"[{done}/{len(jobs)}] Rendered {p.relative_to(BASE_DIR)} ({p.stat().st_size // 1024} KB) elapsed={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
