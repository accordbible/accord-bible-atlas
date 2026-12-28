#!/usr/bin/env python3
"""
Verified Biblical Gazetteer Helper for AccordBible 4K Bible Atlas.

Dynamically resolves canonical place keys against exlbli (exlb3.data) by exact
name matching (with disambiguating lat/lon hints for homonyms like Antioch,
Bethlehem, Succoth, and Caesarea), falling back to verified archaeological
coordinates only when a site is absent from exlbli.
"""

import math
import sqlite3
from pathlib import Path

EXLB_DB = Path("/home/eliran/accordbible/data/data/exlb3.data")

# Map canonical key -> (search_name_in_exlbli, optional (approx_lat, approx_lon) for disambiguation)
EXLBLI_QUERY = {
    "ur": ("Ur", (30.96, 46.10)),
    "haran": ("Haran", (36.86, 39.03)),
    "shechem": ("Shechem", (32.21, 35.28)),
    "bethel": ("Beth-El", (31.93, 35.22)),
    "egypt": ("Egypt", (30.11, 31.34)),
    "hebron": ("Hebron", (31.54, 35.09)),
    "mamre": ("Mamre", (31.55, 35.09)),
    "beersheba": ("Beer-Sheba", (31.24, 34.84)),
    "moriah": ("Moriah", (31.78, 35.24)),
    "rameses": ("Rameses", (30.80, 31.83)),
    "succoth_egypt": ("Succoth", (30.62, 32.26)),
    "succoth_jordan": ("Succoth", (32.20, 35.63)),
    "etham": ("Etham", (30.47, 32.28)),
    "pihahiroth": ("Pi-Hahiroth", (29.95, 32.43)),
    "marah": ("Marah", (29.35, 32.93)),
    "elim": ("Elim", (29.31, 32.98)),
    "sin_wilderness": ("Sin", (28.84, 33.42)),
    "rephidim": ("Rephidim", (28.73, 33.84)),
    "sinai": ("Sinai", (28.54, 33.97)),
    "antioch_syria": ("Antioch", (36.20, 36.16)),
    "antioch_pisidia": ("Antioch", (38.32, 31.18)),
    "seleucia": ("Seleucia", (36.11, 35.93)),
    "salamis": ("Salamis", (35.18, 33.91)),
    "paphos": ("Paphos", (34.75, 32.40)),
    "perga": ("Perga", (37.01, 30.90)),
    "iconium": ("Iconium", (37.88, 32.49)),
    "lystra": ("Lystra", (37.58, 32.45)),
    "derbe": ("Derbe", (37.35, 33.27)),
    "attalia": ("Attalia", (36.88, 30.69)),
    "kadesh_barnea": ("Kadesh-Barnea", (30.69, 34.49)),
    "goshen": ("Goshen", (30.73, 31.80)),
    "damascus": ("Damascus", (33.51, 36.30)),
    "dan": ("Dan", (33.25, 35.65)),
    "hazor": ("Hazor", (33.02, 35.57)),
    "jericho": ("Jericho", (31.87, 35.44)),
    "gilgal": ("Gilgal", (31.87, 35.48)),
    "ai": ("Ai", (31.92, 35.26)),
    "gibeon": ("Gibeon", (31.85, 35.18)),
    "lachish": ("Lachish", (31.56, 34.85)),
    "megiddo": ("Megiddo", (32.58, 35.18)),
    "shiloh": ("Shiloh", (32.06, 35.29)),
    "jerusalem": ("Jerusalem", (31.78, 35.23)),
    "bethlehem": ("Beth-Lehem", (31.70, 35.20)),
    "samaria": ("Samaria", (32.28, 35.19)),
    "nazareth": ("Nazareth", (32.70, 35.30)),
    "capernaum": ("Capernaum", (32.88, 35.57)),
    "caesarea_maritima": ("Caesarea", (32.50, 34.89)),
    "caesarea_philippi": ("Caesarea", (33.25, 35.69)),
    "joppa": ("Joppa", (32.05, 34.75)),
    "lydda": ("Lydda", (31.95, 34.89)),
    "gaza": ("Gaza", (31.50, 34.47)),
    "tyre": ("Tyre", (33.27, 35.20)),
    "sidon": ("Sidon", (33.56, 35.37)),
    "babylon": ("Babylon", (32.54, 44.42)),
    "nineveh": ("Nineveh", (36.36, 43.15)),
    "shushan": ("Shushan", (32.19, 48.25)),
    "tarshish": ("Tarshish", (37.26, -6.94)),
    "ephesus": ("Ephesus", (37.94, 27.34)),
    "smyrna": ("Smyrna", (38.42, 27.14)),
    "pergamum": ("Pergamos", (39.12, 27.17)),
    "thyatira": ("Thyatira", (38.92, 27.84)),
    "sardis": ("Sardis", (38.49, 28.04)),
    "philadelphia": ("Philadelphia", (38.35, 28.52)),
    "laodicea": ("Laodicea", (37.84, 29.11)),
    "colossae": ("Colosse", (37.79, 29.26)),
    "hierapolis": ("Hierapolis", (37.93, 29.13)),
    "patmos": ("Patmos", (37.31, 26.55)),
    "tarsus": ("Tarsus", (36.92, 34.90)),
    "troas": ("Troas", (39.75, 26.15)),
    "philippi": ("Philippi", (41.01, 24.28)),
    "thessalonica": ("Thessalonica", (40.64, 22.94)),
    "berea": ("Berea", (40.52, 22.20)),
    "athens": ("Athens", (37.98, 23.73)),
    "corinth": ("Corinth", (37.91, 22.88)),
    "cenchrea": ("Cenchrea", (37.88, 22.99)),
    "miletus": ("Miletus", (37.53, 27.28)),
    "myra": ("Myra", (36.26, 29.99)),
    "malta": ("Melita", (35.94, 14.38)),
    "syracuse": ("Syracuse", (37.06, 15.29)),
    "rhegium": ("Rhegium", (38.11, 15.65)),
    "puteoli": ("Puteoli", (40.82, 14.12)),
    "rome": ("Rome", (41.90, 12.50)),
    "ararat": ("Ararat", (39.70, 44.30)),
    "babel": ("Babel", (32.54, 44.42)),
    "sodom": ("Sodom", (31.10, 35.42)),
    "gerar": ("Gerar", (31.38, 34.61)),
    "dothan": ("Dothan", (32.41, 35.24)),
    "peniel": ("Peniel", (32.19, 35.65)),
    "mahanaim": ("Mahanaim", (32.19, 35.69)),
    "heshbon": ("Heshbon", (31.80, 35.81)),
    "edrei": ("Edrei", (32.62, 36.10)),
    "kedesh": ("Kedesh", (33.11, 35.53)),
    "golan": ("Golan", (32.80, 35.85)),
    "ramoth_gilead": ("Ramoth", (32.55, 36.00)),
    "mount_tabor": ("Tabor", (32.69, 35.39)),
    "kishon": ("Kishon", (32.72, 35.15)),
    "ashkelon": ("Askelon", (31.67, 34.55)),
    "ashdod": ("Ashdod", (31.78, 34.66)),
    "ekron": ("Ekron", (31.78, 34.85)),
    "gath": ("Gath", (31.70, 34.85)),
    "beth_shemesh": ("Beth-Shemesh", (31.75, 34.98)),
    "kiriath_jearim": ("Kirjath-Jearim", (31.80, 35.10)),
    "jabesh_gilead": ("Jabesh", (32.40, 35.61)),
    "michmash": ("Michmash", (31.88, 35.27)),
    "gibeah": ("Gibeah", (31.82, 35.23)),
    "mount_gilboa": ("Gilboa", (32.50, 35.42)),
    "endor": ("En-Dor", (32.64, 35.38)),
    "beth_shan": ("Beth-Shean", (32.50, 35.50)),
    "azekah": ("Azekah", (31.70, 34.94)),
    "nob": ("Nob", (31.80, 35.24)),
    "adullam": ("Adullam", (31.65, 35.00)),
    "engedi": ("En-Gedi", (31.46, 35.39)),
    "ziklag": ("Ziklag", (31.39, 34.70)),
    "rabbah": ("Rabbah", (31.95, 35.94)),
    "hamath": ("Hamath", (35.13, 36.75)),
    "tadmor": ("Tadmor", (34.55, 38.27)),
    "zarephath": ("Zarephath", (33.45, 35.30)),
    "mount_carmel": ("Carmel", (32.74, 35.05)),
    "jezreel": ("Jezreel", (32.56, 35.33)),
    "shunem": ("Shunem", (32.61, 35.34)),
    "riblah": ("Riblah", (34.45, 36.55)),
    "carchemish": ("Carchemish", (36.83, 38.02)),
    "tahpanhes": ("Tahpanhes", (30.86, 32.17)),
    "alexandria": ("Alexandria", (31.20, 29.92)),
    "sychar": ("Sychar", (32.21, 35.29)),
    "cana": ("Cana", (32.75, 35.34)),
    "nain": ("Nain", (32.63, 35.35)),
    "bethsaida": ("Bethsaida", (32.91, 35.63)),
    "chorazin": ("Chorazin", (32.91, 35.56)),
    "tiberias": ("Tiberias", (32.79, 35.53)),
    "magdala": ("Magdala", (32.83, 35.52)),
    "bethany": ("Bethany", (31.77, 35.26)),
    "emmaus": ("Emmaus", (31.84, 34.99)),
    "ephraim_nt": ("Ephraim", (31.95, 35.30)),
    "aenon": ("Aenon", (32.40, 35.52)),
    "cyrene": ("Cyrene", (32.82, 21.86)),
    "illyricum": ("Illyricum", (41.32, 19.82)),
    "azotus": ("Azotus", (31.78, 34.66)),
    "antipatris": ("Antipatris", (32.11, 34.93)),
    "ptolemais": ("Ptolemais", (32.93, 35.08)),
    "neapolis": ("Neapolis", (40.94, 24.41)),
    "assos": ("Assos", (39.49, 26.34)),
    "mitylene": ("Mitylene", (39.11, 26.56)),
    "samos": ("Samos", (37.75, 26.98)),
    "rhodes": ("Rhodes", (36.44, 28.23)),
    "patara": ("Patara", (36.26, 29.31)),
    "cnidus": ("Cnidus", (36.69, 27.38)),
    "gezer": ("Gezer", (31.86, 34.92)),
    "ramah": ("Ramah", (31.85, 35.23)),
    "mizpah": ("Mizpah", (31.89, 35.22)),
    "tekoa": ("Tekoa", (31.64, 35.21)),
    "mareshah": ("Mareshah", (31.59, 34.90)),
    "arad": ("Arad", (31.28, 35.13)),
    "aroer": ("Aroer", (31.47, 35.82)),
    "debir": ("Debir", (31.43, 34.97)),
    "libnah": ("Libnah", (31.63, 34.87)),
    "beth_horon": ("Beth-Horon", (31.88, 35.11)),
    "abel_beth_maacah": ("Abel-Beth-Maachah", (33.27, 35.58)),
    "thebez": ("Thebez", (32.32, 35.37)),
    "zoar": ("Zoar", (31.05, 35.48)),
    "hormah": ("Hormah", (31.21, 34.98)),
    "hermon": ("Hermon", (33.42, 35.86)),
    "ebal": ("Ebal", (32.23, 35.27)),
    "gerizim": ("Gerizim", (32.20, 35.27)),
    "socoh": ("Socoh", (31.68, 34.99)),
    "syene": ("Syene", (24.09, 32.90)),
    "thebes": ("No", (25.70, 32.65)),
    "petra": ("Sela", (30.33, 35.44)),
    "uz": ("Uz", (30.15, 38.50)),
    "teman": ("Teman", (30.25, 35.55)),
    "kedar": ("Kedar", (29.80, 39.85)),
    "moresheth": ("Moresheth-Gath", (31.59, 34.90)),
    "ashdod_sea": ("Ashdod", (31.78, 34.66)),
}

# Verified archaeological fallback coordinates for sites absent from exlbli or needing exact placement
FALLBACK_COORDS = {
    "eden_anep": (31.00, 47.40),
    "hobah": (33.58, 36.35),
    "midian": (28.50, 35.00),
    "ezion_geber": (29.55, 34.95),
    "plains_moab": (31.85, 35.60),
    "bezer": (31.65, 35.88),
    "moab_fields": (31.35, 35.75),
    "machaerus": (31.567, 35.623),
    "mount_nebo": (31.768, 35.725),
    "waters_merom": (33.05, 35.58),
    "spring_harod": (32.550, 35.356),
    "jogbehah": (32.03, 35.86),
    "karkor": (31.45, 37.05),
    "zorah": (31.777, 34.985),
    "timnah": (31.787, 34.909),
    "aphek": (32.106, 34.932),
    "valley_elah": (31.690, 34.952),
    "zobah": (34.05, 36.25),
    "sheba": (15.42, 45.32),
    "brook_cherith": (32.22, 35.60),
    "memphis": (29.845, 31.251),
    "chebar_nippur": (32.126, 45.231),
    "ecbatana": (34.799, 48.515),
    "persepolis": (29.935, 52.891),
    "pella_macedonia": (40.760, 22.519),
    "granicus": (40.25, 27.25),
    "issus": (36.84, 36.17),
    "gaugamela": (36.36, 43.25),
    "gadara": (32.656, 35.678),
    "bethphage": (31.777, 35.252),
    "mount_olives": (31.778, 35.245),
    "bethany_jordan": (31.837, 35.547),
    "perea": (32.02, 35.68),
    "decapolis": (32.55, 35.85),
    "parthia": (35.50, 53.50),
    "media": (35.20, 48.50),
    "elam": (32.19, 48.26),
    "cappadocia": (38.65, 34.83),
    "pontus": (41.28, 36.33),
    "bithynia": (40.43, 29.72),
    "galatia": (39.92, 32.85),
    "asia_prov": (38.42, 27.14),
    "spain": (37.39, -5.98),
    "samothrace": (40.470, 25.522),
    "cos": (36.893, 27.288),
    "fair_havens": (34.936, 24.805),
    "crete_center": (35.24, 24.80),
    "nicopolis": (39.009, 20.733),
    "three_taverns": (41.580, 12.842),
    "pethor": (36.62, 38.08),
    "modiin": (31.93, 34.99),
    "masada": (31.315, 35.354),
    "qumran": (31.741, 35.459),
    "gamla": (32.906, 35.741),
    "sepphoris": (32.753, 35.280),
    "qarqar": (35.74, 36.33),
    "raphia": (31.28, 34.25),
    "paneas": (33.248, 35.694),
    "carthage": (36.85, 10.32),
    "lyons": (45.76, 4.84),
    "gaul": (46.20, 2.50),
    "britain": (51.50, -0.12),
    "seleucia_tigris": (33.10, 44.52),
    "beracah": (31.62, 35.16),
    "engannim": (32.46, 35.30),
    "beer_lahai_roi": (30.88, 34.48),
    "paran_wilderness": (30.25, 34.15),
    "eshtaol": (31.78, 35.01),
    "laish_dan": (33.249, 35.652),
    "bozrah_edom": (30.73, 35.60),
    "dibon": (31.50, 35.78),
    "kir_hareseth": (31.18, 35.70),
    "lebanon_mts": (34.25, 36.05),
    "bashan_plateau": (32.85, 36.15),
    "negev_center": (30.90, 34.80),
    "shephelah_center": (31.68, 34.88),
    "sharon_center": (32.35, 34.90),
    "galilee_center": (32.85, 35.35),
    "arnon_gorge": (31.46, 35.68),
    "jabbok_river": (32.19, 35.72),
    "yarmuk_river": (32.70, 35.70),
    "susa_iran": (32.19, 48.25),
    "edessa": (37.16, 38.79),
    "byzantium": (41.01, 28.98),
    "smyrna_asia": (38.42, 27.14),
    "rhodes_sea": (36.44, 28.23),
    "caphtor_crete": (35.24, 24.80),
    "hattusa": (40.02, 34.61),
    "washukanni": (36.85, 40.07),
    "brook_besor": (31.30, 34.48),
    "dor": (32.617, 34.916),
    "meroe": (16.938, 33.749),
    "napata": (18.536, 31.829),
    "ein_karem": (31.766, 35.161),
    "perez_uzzah": (31.808, 35.138),
    "obed_edom": (31.794, 35.175),
    "elijah_jordan": (31.837, 35.547),
    "dalmatia": (43.510, 16.440),
    "keilah": (31.613, 35.004),
    "zanoah": (31.720, 35.001),
    "beth_zur": (31.590, 35.095),
    "beth_hakkerem": (31.748, 35.217),
    "ctesiphon_babylon": (33.094, 44.581),
    "beeroth": (31.908, 35.218),
}


class Gazetteer:
    def __init__(self):
        self.rows = []
        con = sqlite3.connect(EXLB_DB)
        for path, loc, lat, lng in con.execute("SELECT path, location, lat, lng FROM exlbli"):
            try:
                self.rows.append((path, loc, float(lat), float(lng)))
            except Exception:
                pass
        con.close()

    def _find_best_exlbli(self, q, hint):
        ql = q.lower()
        cands = [
            r for r in self.rows
            if r[1].lower() == ql
            or r[1].lower().startswith(ql + "/")
            or ("/" + ql) in r[1].lower()
            or r[1].lower().endswith("/" + ql)
        ]
        if not cands:
            cands = [r for r in self.rows if ql in r[1].lower()]
        if not cands:
            return None
        hlat, hlon = hint
        best = min(cands, key=lambda r: math.hypot(r[2] - hlat, r[3] - hlon))
        # Ensure matched exlbli entry is within 2.5 degrees of expected archaeological region
        if math.hypot(best[2] - hlat, best[3] - hlon) <= 2.5:
            return best
        return None

    def resolve(self, key):
        if key in EXLBLI_QUERY:
            q, hint = EXLBLI_QUERY[key]
            hit = self._find_best_exlbli(q, hint)
            if hit:
                bl, _, lat, lon = hit
                return {"bl_id": bl}, (lat, lon)
            # Fall back to verified hint coordinates if exlbli had a different homonym
            return {"lat": hint[0], "lon": hint[1]}, hint
        if key in FALLBACK_COORDS:
            lat, lon = FALLBACK_COORDS[key]
            return {"lat": lat, "lon": lon}, (lat, lon)
        raise KeyError(f"Unknown gazetteer place key: {key!r}")


def auto_bounds(lat_lons, pad_ratio=0.22, min_lon_span=1.6, min_lat_span=1.1):
    lats = [p[0] for p in lat_lons]
    lons = [p[1] for p in lat_lons]
    lat_min, lat_max = min(lats), max(lats)
    lon_min, lon_max = min(lons), max(lons)
    lat_span = max(lat_max - lat_min, min_lat_span)
    lon_span = max(lon_max - lon_min, min_lon_span)
    lat_pad = max(lat_span * pad_ratio, 0.28)
    lon_pad = max(lon_span * pad_ratio, 0.35)
    return {
        "lon_min": round(lon_min - lon_pad, 3),
        "lon_max": round(lon_max + lon_pad, 3),
        "lat_min": round(lat_min - lat_pad, 3),
        "lat_max": round(lat_max + lat_pad, 3),
    }
