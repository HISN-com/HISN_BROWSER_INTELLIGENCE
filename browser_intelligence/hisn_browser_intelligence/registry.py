import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

def load(name):
    with (DATA / name).open(encoding="utf-8") as f:
        return json.load(f)

def browsers():
    return load("browsers.json")["browsers"]

def engines():
    return load("engines.json")["engines"]

def validate():
    records = browsers()
    engine_ids = {x["id"] for x in engines()}
    ids = [x["id"] for x in records]

    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate browser IDs")

    for item in records:
        if item["engine"] not in engine_ids:
            raise ValueError("Unknown engine: " + item["engine"])
        if not item["platforms"]:
            raise ValueError("Missing platforms")
        if item["evidence"] not in {
            "REPORTED", "UNKNOWN", "VERIFIED"
        }:
            raise ValueError("Invalid evidence state")

    return True

def search(query):
    q = query.strip().lower()
    if not q:
        return []
    return [
        x for x in browsers()
        if q in x["name"].lower()
        or q in x["id"].lower()
        or q in x["engine"].lower()
    ]

def by_engine(engine):
    q = engine.strip().lower()
    return [x for x in browsers() if x["engine"].lower() == q]

def by_platform(platform):
    q = platform.strip().lower()
    return [
        x for x in browsers()
        if q in [p.lower() for p in x["platforms"]]
    ]
