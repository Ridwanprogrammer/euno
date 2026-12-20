import json, sys, glob

for p in sorted(glob.glob("csc203-t*.payload.json"))[-3:]:
    data = json.load(open(p, encoding="utf-8"))
    flow = json.loads(data["learningGuide"] + data["learningGuide2"])["sessionFlow"]
    nodes = {n["id"]: n for n in flow["nodes"]}
    # reachability from start
    seen, stack = set(), [flow["startNodeId"]]
    while stack:
        nid = stack.pop()
        if nid in seen:
            continue
        seen.add(nid)
        for o in nodes[nid]["outcomes"].values():
            for k in ("nextNodeId", "reexplainNodeId"):
                if o.get(k):
                    stack.append(o[k])
    unreachable = sorted(set(nodes) - seen)
    print("=" * 80)
    print(p, "| nodes:", len(nodes), "| unreachable:", unreachable or "none")
    for n in flow["nodes"]:
        q = n["question"]
        correct = [c for c, o in n["outcomes"].items() if o["conceptStatus"] == "understood"]
        print(f"\n[{n['id']}] \"{n['title']}\"{' (REEXPLAIN)' if n.get('kind') == 'reexplain' else ''}")
        print("  Q:", q.get("prompt") or q)
        for ch in q.get("choices", []):
            mark = "*" if ch["id"] in correct else " "
            print(f"   {mark} {ch['id']}: {ch['text']}")
