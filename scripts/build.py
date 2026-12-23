#!/usr/bin/env python3
"""Build the Afghanistan cities and villages dataset from GeoNames (CC BY 4.0).

Downloads the GeoNames dump for Afghanistan, keeps populated places (cities, provincial and district
centres, villages), adds the province and district, and writes api/places, the manifest and pages.
Run: python3 scripts/build.py && python3 scripts/validate.py
"""
import csv
import io
import json
import re
import urllib.request
import zipfile
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://download.geonames.org/export/dump/"
VERSION = "0.1.0"
PAGE_SIZE = 500
ARABIC = re.compile(r"[\u0600-\u06FF]")
FEATURES = {  # GeoNames feature code -> (kind, Dari label)
    "PPLC": ("city", "پایتخت"),
    "PPLA": ("city", "مرکز ولایت"),
    "PPLA2": ("city", "مرکز ولسوالی"),
    "PPL": ("village", "قریه"),
    "PPLL": ("village", "قریه"),
}
KIND_FA = {"city": "شهر", "village": "قریه"}
csv.field_size_limit(10_000_000)


def fix(text):
    """Arabic kaf and yeh to the Persian letters used in Dari and Pashto."""
    return text.replace("ك", "ک").replace("ي", "ی").replace("ى", "ی").strip()


def fetch(name):
    with urllib.request.urlopen(BASE + name, timeout=120) as r:
        return r.read()


def rows(text):
    return csv.reader(io.StringIO(text), delimiter="\t", quoting=csv.QUOTE_NONE)


def unzip(name, member):
    return zipfile.ZipFile(io.BytesIO(fetch(name))).read(member).decode("utf-8")


def main():
    main_txt = unzip("AF.zip", "AF.txt")
    alt_txt = unzip("alternatenames/AF.zip", "AF.txt")
    admin1 = {r[0]: (r[1], r[3]) for r in rows(fetch("admin1CodesASCII.txt").decode("utf-8")) if r and r[0].startswith("AF.")}
    admin2 = {r[0]: (r[1], r[3]) for r in rows(fetch("admin2Codes.txt").decode("utf-8")) if r and r[0].startswith("AF.")}
    admin_ids = {gid for _, gid in list(admin1.values()) + list(admin2.values())}

    places = {}
    for r in rows(main_txt):
        if len(r) > 18 and r[6] == "P" and r[7] in FEATURES:
            places[r[0]] = r
    wanted = set(places) | admin_ids
    names = defaultdict(dict)  # geonameid -> {lang: name}
    for r in rows(alt_txt):
        if len(r) < 4 or r[1] not in wanted or r[2] not in ("fa", "prs", "ps") or not ARABIC.search(r[3]):
            continue
        lang = "fa" if r[2] == "prs" else r[2]
        historic = len(r) > 7 and r[7] == "1"
        if historic:
            continue
        if lang not in names[r[1]] or (len(r) > 4 and r[4] == "1"):
            names[r[1]][lang] = fix(r[3])

    def admin_name(table, code):
        if code not in table:
            return "", ""
        latin, gid = table[code]
        n = names.get(gid, {})
        local = n.get("fa") or n.get("ps") or ""
        return latin, re.sub(r"^(ولایت|ولسوالی|ولسوالۍ)\s+", "", local)

    records = []
    for gid, r in places.items():
        n = names.get(gid, {})
        unlabelled = fix(next((a for a in r[3].split(",") if ARABIC.search(a)), ""))
        local, lang = (n["fa"], "fa") if "fa" in n else (n["ps"], "ps") if "ps" in n else (unlabelled, "")
        kind, feature_fa = FEATURES[r[7]]
        p_lat, p_fa = admin_name(admin1, f"AF.{r[10]}")
        d_lat, d_fa = admin_name(admin2, f"AF.{r[10]}.{r[11]}") if r[11] else ("", "")
        pop = int(r[14] or 0)
        elev = r[15] or r[16]
        records.append({
            "id": f"gn-{gid}",
            "geonameId": int(gid),
            "name": r[2],
            "local": local,
            "localLang": lang,
            "dari": n.get("fa", ""),
            "pashto": n.get("ps", ""),
            "kind": kind,
            "kindFa": KIND_FA[kind],
            "feature": r[7],
            "featureFa": feature_fa,
            "province": p_fa,
            "provinceLatin": p_lat,
            "district": d_fa,
            "districtLatin": d_lat,
            "lat": round(float(r[4]), 5),
            "lon": round(float(r[5]), 5),
            "elevation": int(elev) if elev and elev.lstrip("-").isdigit() and int(elev) > -1000 else None,
            "population": pop or None,
        })
    order = {"PPLC": 0, "PPLA": 1, "PPLA2": 2, "PPL": 3, "PPLL": 3}
    records.sort(key=lambda x: (order[x["feature"]], -(x["population"] or 0), x["provinceLatin"], x["name"]))

    today = date.today().isoformat()
    note = ("Cities and villages of Afghanistan from GeoNames (geonames.org, CC BY 4.0), downloaded " + today +
            ". Kept: capital, provincial and district centres (kind=city) and populated places (kind=village). "
            "Left out: abandoned, destroyed or historical places and city sections. `dari` and `pashto` are names "
            "GeoNames tags with a language; `local` falls back to an untagged Arabic-script name (localLang empty). "
            "Coordinates and populations are as GeoNames has them and are not checked on the ground.")
    api = {"version": VERSION, "updatedAt": today, "license": "CC BY 4.0", "attribution": "GeoNames, geonames.org",
           "sourceNote": note, "count": len(records), "places": records}
    (ROOT / "api" / "places").write_text(json.dumps(api, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    d = ROOT / "api" / "data"
    d.mkdir(parents=True, exist_ok=True)
    for old in d.glob("page-*.json"):
        old.unlink()
    pages = []
    for i, s in enumerate(range(0, len(records), PAGE_SIZE), 1):
        chunk = records[s:s + PAGE_SIZE]
        name = f"page-{i:03d}.json"
        (d / name).write_text(json.dumps(chunk, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        pages.append({"url": f"./api/data/{name}", "count": len(chunk)})
    manifest = {"id": "afghanistan-cities-villages", "title": "شهرها و قریه‌های افغانستان",
                "description": "شهرها و قریه‌های افغانستان با مختصات، ولایت و ولسوالی", "updatedAt": today,
                "sourceNote": note, "count": len(records), "recordsKey": "places", "pageSize": PAGE_SIZE, "pages": pages}
    (ROOT / "api" / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    cities = sum(1 for x in records if x["kind"] == "city")
    print(f"{len(records)} places ({cities} cities), {len(pages)} pages;",
          "dari", sum(1 for x in records if x["dari"]), "pashto", sum(1 for x in records if x["pashto"]),
          "local", sum(1 for x in records if x["local"]), "province", sum(1 for x in records if x["province"]),
          "district", sum(1 for x in records if x["district"]))


if __name__ == "__main__":
    main()
