#!/usr/bin/env python3
"""Build GapRoute's single-file index.html.

The page ships two NYC Open Data datasets as inline JSON so it works with no
network, then re-fetches live data in the browser when it can.

  geo.json  -> 2020 Neighborhood Tabulation Areas (9nt8-h7nd), simplified
  data.json -> Emergency Food Supply Gap (4kc9-zrs2), 2025 rows + 4-year trend

Run:  python3 build.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def build():
    template = open(os.path.join(HERE, "template.html")).read()
    geo = open(os.path.join(HERE, "geo.json")).read()
    data = open(os.path.join(HERE, "data.json")).read()

    for placeholder in ("__GEO_JSON__", "__DATA_JSON__"):
        if placeholder not in template:
            raise SystemExit("template is missing %s" % placeholder)

    out = template.replace("__GEO_JSON__", geo).replace("__DATA_JSON__", data)
    if "__GEO_JSON__" in out or "__DATA_JSON__" in out:
        raise SystemExit("placeholder substitution failed")

    # sanity: the embedded JSON must still parse and the two key sets must line up
    g = json.loads(geo)
    d = json.loads(data)
    shapes = set(g["g"])
    rows = {n["n"] for n in d["ntas"]}
    missing = rows - shapes
    if missing:
        raise SystemExit("gap rows without a shape: %s" % sorted(missing))

    path = os.path.join(HERE, "index.html")
    open(path, "w").write(out)
    print("built %s (%d bytes, %d neighborhoods, %d shapes)" % (
        path, len(out), len(rows), len(shapes)))


if __name__ == "__main__":
    build()
