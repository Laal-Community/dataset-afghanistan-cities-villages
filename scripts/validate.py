#!/usr/bin/env python3
"""Validate the cities and villages dataset: the API file, the manifest and the pages.

Usage: python3 scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = ROOT / "api" / "places"
MANIFEST = ROOT / "api" / "manifest.json"
KINDS = {"city": "شهر", "village": "قریه"}
FEATURES = {"PPLC", "PPLA", "PPLA2", "PPL", "PPLL"}
REQUIRED = ["id", "geonameId", "name", "local", "localLang", "dari", "pashto", "kind", "kindFa", "feature",
            "featureFa", "province", "provinceLatin", "district", "districtLatin", "lat", "lon", "elevation", "population"]
ARABIC = re.compile(r"[\u0600-\u06FF]")
# Afghanistan bounding box, with a small margin
LAT, LON = (29.3, 38.6), (60.4, 75.0)


def main():
    errors = []
    data = json.loads(API.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    places = data.get("places", [])
    if data.get("count") != len(places):
        errors.append("count does not match places")
    ids, provinces = set(), set()
    for p in places:
        pid = p.get("id", "?")
        missing = [k for k in REQUIRED if k not in p]
        if missing:
            errors.append(f"{pid}: missing {missing}")
            continue
        if pid != f"gn-{p['geonameId']}" or pid in ids:
            errors.append(f"{pid}: bad or duplicate id")
        ids.add(pid)
        if KINDS.get(p["kind"]) != p["kindFa"] or p["feature"] not in FEATURES:
            errors.append(f"{pid}: bad kind or feature")
        if not p["name"].strip():
            errors.append(f"{pid}: no Latin name")
        for k in ("local", "dari", "pashto", "province"):
            if p[k] and not ARABIC.search(p[k]):
                errors.append(f"{pid}: {k} is not in Arabic script")
            if any(ch in p[k] for ch in "كي"):
                errors.append(f"{pid}: {k} has Arabic kaf or yeh")
        if p["localLang"] not in ("fa", "ps", ""):
            errors.append(f"{pid}: bad localLang")
        if not (LAT[0] <= p["lat"] <= LAT[1] and LON[0] <= p["lon"] <= LON[1]):
            errors.append(f"{pid}: coordinates {p['lat']},{p['lon']} outside Afghanistan")
        if p["population"] is not None and (not isinstance(p["population"], int) or p["population"] <= 0):
            errors.append(f"{pid}: bad population")
        provinces.add(p["provinceLatin"])
    if len(provinces - {""}) != 34:
        errors.append(f"expected 34 provinces, found {len(provinces - {''})}")
    if sum(p["feature"] == "PPLC" for p in places) != 1:
        errors.append("expected exactly one capital")
    chunked = []
    for page in manifest.get("pages", []):
        chunk = json.loads((ROOT / page["url"]).read_text(encoding="utf-8"))
        if len(chunk) != page["count"]:
            errors.append(f"{page['url']}: count mismatch")
        chunked.extend(chunk)
    if manifest.get("count") != len(places) or manifest.get("recordsKey") != "places":
        errors.append("manifest does not match the API file")
    if chunked != places:
        errors.append("paged chunks do not match the API file")
    if errors:
        print("\n".join(errors[:200]))
        print(f"\n{len(errors)} error(s)")
        sys.exit(1)
    print(f"OK: {len(places)} places, {len(provinces)} provinces, {len(manifest['pages'])} pages")


if __name__ == "__main__":
    main()
