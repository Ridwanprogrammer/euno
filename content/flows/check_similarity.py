"""Check new learning flows against MTH201 and each other.

Run:  python check_similarity.py

Fails when a new flow reuses an MTH201 title/prompt, contains a template
phrase we deliberately retired, or is too close to another authored flow.
"""
import glob
import json
import re
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFERENCE = HERE / "reference" / "mth201_flows.json"

BANNED = [
    r"^Foundation:",
    r"^Breaking it down:",
    r"Think of a function as a dependable machine",
]

THRESHOLD = 0.72


def norm(text):
    text = re.sub(r"\$[^$]*\$", " ", str(text))
    return re.sub(r"[^a-z0-9 ]+", " ", str(text).lower()).strip()


def strings_from(flow):
    out = []
    out.append(flow.get("foundation", {}).get("title", ""))
    for node in flow["nodes"]:
        out.append(node.get("title", ""))
        q = node.get("question") or {}
        if isinstance(q, dict):
            out.append(q.get("prompt", ""))
        for section in node.get("sections", []):
            out.append(section.get("content", "").split(".")[0])
    return [norm(s) for s in out if len(norm(s)) > 12]


def load_flows(paths):
    flows = {}
    for p in paths:
        data = json.loads(Path(p).read_text(encoding="utf-8"))
        raw = data["learningGuide"] + data["learningGuide2"]
        flows[Path(p).name] = json.loads(raw)["sessionFlow"]
    return flows


def main():
    import sys

    reference = json.loads(REFERENCE.read_text(encoding="utf-8"))
    ref_strings = []
    for item in reference:
        ref_strings.extend(strings_from(item["flow"]))

    names = sys.argv[1:] or [
        "csc215-t2.payload.json",
        "cos201-se-t3.payload.json",
        "cos201-java-t13.payload.json",
    ]
    new = load_flows([HERE / n for n in names])
    problems = []
    compared = []

    for name, flow in new.items():
        texts = strings_from(flow)
        for text in texts:
            for banned in BANNED:
                if re.search(banned, text, re.I):
                    problems.append(f"{name}: template phrase {banned!r} in {text[:70]!r}")
            for ref in ref_strings:
                if text == ref:
                    problems.append(f"{name}: exact MTH201 string {text[:70]!r}")
        compared.append((name, texts))

    for i, (name_a, texts_a) in enumerate(compared):
        for name_b, texts_b in compared[i + 1:]:
            best = max(
                (SequenceMatcher(None, a, b).ratio(), a, b)
                for a in texts_a
                for b in texts_b
            )
            if best[0] >= THRESHOLD:
                problems.append(
                    f"{name_a} vs {name_b}: {best[0]:.2f} on {best[1][:60]!r} / {best[2][:60]!r}"
                )

    if problems:
        print("SIMILARITY GATE FAILED")
        for p in problems[:40]:
            print("  -", p)
        raise SystemExit(1)
    print(f"SIMILARITY GATE PASSED: {len(new)} flows, {len(ref_strings)} MTH201 strings checked")


if __name__ == "__main__":
    main()
