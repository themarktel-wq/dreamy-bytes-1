"""Assemble the 25 Flowcrate workflows into build/workflows/NN-slug.json (+ test fixtures)."""
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wf_core
import wf_more
from catalog import PRODUCTS

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "build", "workflows")


def wf_dict(w):
    return {"name": w.name, "nodes": w.nodes, "connections": w.conn, "active": False, "settings": {"executionOrder": "v1"},
            "pinData": {}, "meta": {"templateCredsSetupCompleted": False}, "tags": []}


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    wf_core.build()
    more = wf_more.build_more()
    tests = {}
    for p in PRODUCTS:
        kind, key = p["src"].split(":", 1)
        if kind == "core":
            wf = json.load(open(os.path.join(wf_core.OUT, key), encoding="utf-8"))
        else:
            wf = wf_dict(more[key])
            tests[f"{p['id']:02d}-{p['slug']}.json"] = wf_more.TESTS[key]
        wf["name"] = f"Flowcrate {p['id']:02d} · {p['name']}"
        for n in wf["nodes"]:  # first sticky note title keeps the product name; renumber old references
            if n["type"].endswith("stickyNote"):
                n["parameters"]["content"] = n["parameters"]["content"].replace("Skillstack", "Flowcrate")
        fname = f"{p['id']:02d}-{p['slug']}.json"
        p["file"] = fname
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            json.dump(wf, f, indent=2, ensure_ascii=False)
        if kind == "core":
            tests[fname] = {"legacy": key[:2]}
    with open(os.path.join(ROOT, "build", "tests.json"), "w") as f:
        json.dump(tests, f, indent=1, ensure_ascii=False)
    print("workflows:", len(os.listdir(OUT)))


if __name__ == "__main__":
    main()
