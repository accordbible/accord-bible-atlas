#!/usr/bin/env python3
"""
Builds and validates the complete 70-map AccordBible 4K Bible Atlas manifest
(data/atlas_manifest.json + manifest.tsv) across all 8 canonical volumes.
"""

import csv
import json
import sqlite3
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
ABT_EN_DB = Path("/home/eliran/dev/ABT/ABT.bible")
ABT_TC_DB = Path("/home/eliran/dev/ABT-TC/ABT-TC.bible")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from atlas_gazetteer import Gazetteer, auto_bounds
from atlas_volumes_ot import get_ot_maps
from atlas_volumes_nt import get_nt_maps
from atlas_expansion_regional_ot1 import get_expansion_regional_ot1
from atlas_expansion_ot2 import get_expansion_ot2
from atlas_expansion_nt import get_expansion_nt
from atlas_expansion_journeys import get_expansion_journeys


def compile_map(raw, gaz):
    """Resolve all place keys to exlbli BL-IDs / coords and compute clean bounds."""
    all_pts = []
    stops = []
    for idx, st in enumerate(raw["stops"], 1):
        ref, (lat, lon) = gaz.resolve(st["place"])
        all_pts.append((lat, lon))
        item = {
            "num": st.get("num", idx),
            "name_en": st["en"],
            "name_tc": st["tc"],
            "note_en": st["note_en"],
            "note_tc": st["note_tc"],
            **ref,
        }
        for opt in ("label_dx", "label_dy", "anchor", "leader", "color"):
            if opt in st:
                item[opt] = st[opt]
        stops.append(item)

    routes = []
    for rt in raw.get("routes", []):
        pts = []
        for p in rt["points"]:
            if isinstance(p, str):
                ref, (lat, lon) = gaz.resolve(p)
                all_pts.append((lat, lon))
                pts.append(ref)
            else:
                # (lon, lat) tuple/list
                lon, lat = float(p[0]), float(p[1])
                all_pts.append((lat, lon))
                pts.append({"lon": lon, "lat": lat})
        routes.append({
            "style": rt.get("style", "primary"),
            "arrows": rt.get("arrows", True),
            "points": pts,
        })

    bounds = raw.get("bounds") or auto_bounds(all_pts)

    spec = {
        "id": raw["id"],
        "volume": raw["volume"],
        "book": raw["book"],
        "chapter": raw["chapter"],
        "verse": raw["verse"],
        "bounds": bounds,
        "title_en": raw["title_en"],
        "subtitle_en": raw["subtitle_en"],
        "title_tc": raw["title_tc"],
        "subtitle_tc": raw["subtitle_tc"],
        "sidebar_title_en": raw["sidebar_title_en"],
        "sidebar_title_tc": raw["sidebar_title_tc"],
        "water_labels": raw.get("water_labels", []),
        "region_labels": raw.get("region_labels", []),
        "regions": raw.get("regions", []),
        "stops": stops,
        "routes": routes,
        "legend": raw.get("legend", []),
    }
    for opt in ("quote_en", "quote_tc", "quote_ref_en", "quote_ref_tc"):
        if opt in raw:
            spec[opt] = raw[opt]
    return spec


def main():
    gaz = Gazetteer()
    raw_maps = (
        get_expansion_regional_ot1()
        + get_ot_maps()
        + get_expansion_ot2()
        + get_nt_maps()
        + get_expansion_nt()
        + get_expansion_journeys()
    )

    # Check unique IDs
    ids = [m["id"] for m in raw_maps]
    dups = [x for x in set(ids) if ids.count(x) > 1]
    if dups:
        raise ValueError(f"Duplicate map IDs: {dups}")

    # Verify every anchor (book, chapter, verse) exists in ABT and ABT-TC
    con_en = sqlite3.connect(ABT_EN_DB)
    con_tc = sqlite3.connect(ABT_TC_DB)

    compiled = []
    for raw in raw_maps:
        spec = compile_map(raw, gaz)
        b, c, v = spec["book"], spec["chapter"], spec["verse"]
        r_en = con_en.execute("SELECT Scripture FROM VersesPlain WHERE Book=? AND Chapter=? AND Verse=?", (b, c, v)).fetchone()
        r_tc = con_tc.execute("SELECT Scripture FROM VersesPlain WHERE Book=? AND Chapter=? AND Verse=?", (b, c, v)).fetchone()
        if not r_en or not r_tc:
            raise ValueError(f"Anchor verse missing in ABT/ABT-TC for {spec['id']}: ({b},{c},{v})")
        compiled.append(spec)

    con_en.close()
    con_tc.close()

    out_json = DATA_DIR / "atlas_manifest.json"
    out_json.write_text(json.dumps(compiled, indent=2, ensure_ascii=False), encoding="utf-8")

    # Write human-readable manifest.tsv
    tsv_path = BASE_DIR / "manifest.tsv"
    with open(tsv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["filename", "volume", "book", "chapter", "verse", "stops", "title_en", "title_tc", "subtitle_en", "subtitle_tc"])
        for s in compiled:
            w.writerow([
                f"{s['id']}.png", s["volume"], s["book"], s["chapter"], s["verse"],
                len(s["stops"]), s["title_en"], s["title_tc"], s["subtitle_en"], s["subtitle_tc"]
            ])

    # Volume summary
    vols = {}
    for s in compiled:
        vols[s["volume"]] = vols.get(s["volume"], 0) + 1
    print(f"Built {len(compiled)} verified maps -> {out_json.name} & {tsv_path.name}")
    for v, cnt in sorted(vols.items()):
        print(f"  {v}: {cnt} maps ({cnt*2} 4K PNGs)")


if __name__ == "__main__":
    main()
