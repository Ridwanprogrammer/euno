"""Validate and encode Euno learning flows (sessionFlow v3).

A flow is a dict:
{
  "version": 3,
  "startNodeId": "...",
  "nodes": [ ... ],
  "foundation": { ... },
}
Storage: {"sessionFlow": flow} compact JSON, split across learningGuide
(16000 chars) and learningGuide2 (the remainder; max 16384 each).
"""
import json

LIMIT = 16000


def validate(flow):
    errors = []
    ids = [n["id"] for n in flow["nodes"]]
    if len(ids) != len(set(ids)):
        errors.append("duplicate node ids")
    idset = set(ids)
    if flow.get("startNodeId") not in idset:
        errors.append("startNodeId is not a node")
    if not flow.get("foundation"):
        errors.append("missing foundation")
    for n in flow["nodes"]:
        nid = n["id"]
        for key in ("id", "title", "explanation", "question", "outcomes"):
            if key not in n:
                errors.append(f"{nid}: missing {key}")
        q = n.get("question") or {}
        if not isinstance(q, dict):
            errors.append(f"{nid}: question must be an object, not {type(q).__name__}")
            continue
        if q.get("answerType") == "numeric":
            if "numericAnswer" not in q:
                errors.append(f"{nid}: numeric question needs numericAnswer")
            if set(n["outcomes"]) != {"correct", "incorrect"}:
                errors.append(f"{nid}: numeric outcomes must be correct/incorrect")
        else:
            cids = {c["id"] for c in q.get("choices", [])}
            if cids != set(n["outcomes"]):
                errors.append(f"{nid}: choices {sorted(cids)} != outcomes {sorted(n['outcomes'])}")
            ce = set(n.get("choiceExplanations", {}))
            if cids != ce:
                errors.append(f"{nid}: choiceExplanations {sorted(ce)} != choices {sorted(cids)}")
        for cid, o in n["outcomes"].items():
            nxt = o.get("nextNodeId")
            if nxt is not None and nxt not in idset:
                errors.append(f"{nid}/{cid}: nextNodeId {nxt} missing")
            rex = o.get("reexplainNodeId")
            if rex and rex not in idset:
                errors.append(f"{nid}/{cid}: reexplainNodeId {rex} missing")
            if o.get("conceptStatus") not in ("understood", "needs_review"):
                errors.append(f"{nid}/{cid}: bad conceptStatus")
            if not o.get("feedback"):
                errors.append(f"{nid}/{cid}: missing feedback")
    if errors:
        raise SystemExit("FLOW INVALID:\n  " + "\n  ".join(errors))
    return True


def encode(flow):
    validate(flow)
    raw = json.dumps({"sessionFlow": flow}, ensure_ascii=False, separators=(",", ":"))
    lg1, lg2 = raw[:LIMIT], raw[LIMIT:]
    assert len(lg1) <= 16384 and len(lg2) <= 16384, (len(lg1), len(lg2))
    return {"learningGuide": lg1, "learningGuide2": lg2, "total": len(raw)}


def payload(topic_id, flow, notes_path):
    """Full Appwrite row payload: notes plus the two flow fields."""
    notes = open(notes_path, encoding="utf-8").read()
    assert len(notes) <= 16384, f"notes too long: {len(notes)}"
    return {"topicId": topic_id, "notes": notes, **encode(flow)}
