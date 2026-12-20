import json
from flowlib import payload

FLOW = {
    "version": 3,
    "startNodeId": "t13-puzzle",
    "foundation": {
        "title": "A method that can call itself",
        "explanation": "Recursion solves a problem by reducing it to a smaller copy of itself. Each call gets its own activation record, so its parameters and local variables do not overwrite another call's.",
        "sections": [
            {
                "kind": "formal",
                "title": "The two promises",
                "content": "A recursive method needs a **base case** that stops the chain and a **recursive step** whose argument is measurably closer to that base.",
            },
        ],
        "keywords": ["recursion", "base case", "activation record", "call stack"],
    },
    "nodes": [
        {
            "id": "t13-puzzle",
            "conceptId": "recursion-anatomy",
            "title": "Before writing the code: what has to stop?",
            "explanation": "A call to itself is not enough. Without a stopping condition the calls continue until the JVM runs out of stack; without progress the base case is never reached.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two parts, both required",
                    "content": "The base case answers “when do I stop?” The recursive step answers “what smaller problem do I solve next?”",
                },
            ],
            "example": r"`factorial(0) = 1` is the base; `factorial(n - 1)` is the step.",
            "question": {
                "prompt": "Which pair is required for a correct recursive method?",
                "choices": [
                    {"id": "base-step", "text": "A base case and a step that moves toward it"},
                    {"id": "loop", "text": "A loop and a counter variable"},
                    {"id": "self", "text": "Only a call to the same method"},
                ],
            },
            "outcomes": {
                "base-step": {
                    "feedback": "Right: stopping and progress are both necessary.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t13-unwind",
                },
                "loop": {
                    "feedback": "Not quite: recursion replaces the loop with calls.",
                    "remediation": "Name the stopping case and the smaller argument instead of a loop counter.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "recursion-needs-loop",
                    "nextNodeId": "t13-puzzle",
                    "reexplainNodeId": "t13-puzzle-focus",
                },
                "self": {
                    "feedback": "Not quite: a self-call with no stop never returns.",
                    "remediation": "Every chain needs a base case and a step that approaches it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "recursion-no-base",
                    "nextNodeId": "t13-puzzle",
                    "reexplainNodeId": "t13-puzzle-focus",
                },
            },
            "keywords": ["base case", "recursive step", "termination"],
            "choiceExplanations": {
                "base-step": "Correct: both parts are required.",
                "loop": "Not quite: a loop is a different technique.",
                "self": "Not quite: a self-call alone never stops.",
            },
        },
        {
            "id": "t13-puzzle-focus",
            "kind": "reexplain",
            "conceptId": "recursion-anatomy",
            "title": "Every call must get closer to the stop",
            "explanation": "Compare the argument with the base case. If the base is 0 and the argument is 3, subtracting one reaches it; adding one does not.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Check one step",
                    "content": r"`n = 3`: `n - 1` gives 2, then 1, then 0. `n + 1` gives 4, 5, … and never stops.",
                },
            ],
            "example": r"For a base at `n == 0`, a negative `n` must be increased, not decreased.",
            "question": {
                "prompt": "Base case n == 0, starting at n = 3. Which recursive step reaches it?",
                "choices": [
                    {"id": "down", "text": "factorial(n - 1)"},
                    {"id": "up", "text": "factorial(n + 1)"},
                ],
            },
            "outcomes": {
                "down": {
                    "feedback": "Right: each call reduces n by one.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t13-unwind",
                },
                "up": {
                    "feedback": "Careful: that moves away from 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "recursion-wrong-direction",
                    "nextNodeId": "t13-unwind",
                },
            },
            "keywords": ["recursive step"],
            "choiceExplanations": {
                "down": "Correct: 3 → 2 → 1 → 0.",
                "up": "Not quite: 3 → 4 → 5 never reaches 0.",
            },
        },
        {
            "id": "t13-unwind",
            "conceptId": "unwinding",
            "title": "factorial does its work on the way back",
            "explanation": "The calls descend to the base case without multiplying. Each returning frame then multiplies its own n by the value handed back.",
            "sections": [
                {
                    "kind": "media",
                    "title": "The descent and the return",
                    "content": """```mermaid
graph TD
    F4["factorial(4)"] --> F3["factorial(3)"]
    F3 --> F2["factorial(2)"]
    F2 --> F1["factorial(1)"]
    F1 --> F0["factorial(0) = 1"]
    F0 -->|"1 × 1 = 1"| R1["returns 1"]
    R1 -->|"2 × 1 = 2"| R2["returns 2"]
    R2 -->|"3 × 2 = 6"| R3["returns 6"]
    R3 -->|"4 × 6 = 24"| R4["returns 24"]
```""",
                },
            ],
            "example": r"`factorial(4)` returns 24 because `4 × 3 × 2 × 1` is performed after the base case returns 1.",
            "question": {
                "prompt": "What does factorial(4) return?",
                "choices": [
                    {"id": "twentyfour", "text": "24"},
                    {"id": "sixteen", "text": "16"},
                    {"id": "four", "text": "4"},
                ],
            },
            "outcomes": {
                "twentyfour": {
                    "feedback": "Right: the returned values multiply back up to 24.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t13-order",
                },
                "sixteen": {
                    "feedback": "Not quite: 16 would be 4 × 4, but each call uses n - 1.",
                    "remediation": "Follow the call tree: 4 × 3 × 2 × 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "factorial-multiplies-wrong-chain",
                    "nextNodeId": "t13-unwind",
                    "reexplainNodeId": "t13-unwind-focus",
                },
                "four": {
                    "feedback": "Not quite: 4 is only the outermost argument.",
                    "remediation": "Read the return path, not just the first call.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "factorial-multiplies-wrong-chain",
                    "nextNodeId": "t13-unwind",
                    "reexplainNodeId": "t13-unwind-focus",
                },
            },
            "keywords": ["call stack", "unwinding", "factorial"],
            "choiceExplanations": {
                "twentyfour": "Correct: 4! = 24.",
                "sixteen": "Not quite: the chain is 4 × 3 × 2 × 1.",
                "four": "Not quite: 4 is the argument, not the result.",
            },
        },
        {
            "id": "t13-unwind-focus",
            "kind": "reexplain",
            "conceptId": "unwinding",
            "title": "The returns climb back up the stack",
            "explanation": "The deepest frame returns first. Each caller then combines that result with its own value before returning in turn.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One smaller case",
                    "content": r"`factorial(0)` returns 1; `factorial(1)` returns `1 × 1 = 1`; `factorial(2)` returns `2 × 1 = 2`; `factorial(3)` returns `3 × 2 = 6`.",
                },
            ],
            "example": r"The base case supplies the first 1; every frame above multiplies by its own n.",
            "question": {
                "prompt": "What does factorial(3) return?",
                "choices": [
                    {"id": "six", "text": "6"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "six": {
                    "feedback": "Right: 3 × 2 × 1 = 6.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t13-order",
                },
                "three": {
                    "feedback": "Careful: 3 is the argument; the result includes the whole return chain.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "factorial-multiplies-wrong-chain",
                    "nextNodeId": "t13-order",
                },
            },
            "keywords": ["unwinding"],
            "choiceExplanations": {
                "six": "Correct: 3! = 6.",
                "three": "Not quite: 3 is the input.",
            },
        },
        {
            "id": "t13-order",
            "conceptId": "action-order",
            "title": "Recurse first, print later",
            "explanation": "A method can act before or after its recursive call. Printing after the call reverses the string because the deepest frame prints first on the way back.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Where the print sits matters",
                    "content": "Put a statement before the recursive call and it runs going down; put it after and it runs coming back up.",
                },
            ],
            "example": r"With `\"abc\"` and `i = 0`, the calls descend past the end, then print `c`, `b`, `a`.",
            "question": {
                "prompt": "The recursive call comes before `System.out.print(str.charAt(i))`. What prints for \"abc\"?",
                "choices": [
                    {"id": "cba", "text": "cba"},
                    {"id": "abc", "text": "abc"},
                    {"id": "bca", "text": "bca"},
                ],
            },
            "outcomes": {
                "cba": {
                    "feedback": "Right: printing happens during unwinding, so the order reverses.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t13-cost",
                },
                "abc": {
                    "feedback": "Not quite: that would happen if the print came before the recursive call.",
                    "remediation": "The deepest frame prints first when the call returns.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "recursion-action-order",
                    "nextNodeId": "t13-order",
                },
                "bca": {
                    "feedback": "Not quite: the middle character is printed neither first nor third.",
                    "remediation": "Trace the indices from the deepest frame upward: 2, 1, 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "recursion-action-order",
                    "nextNodeId": "t13-order",
                },
            },
            "keywords": ["recursive call", "order of actions"],
            "choiceExplanations": {
                "cba": "Correct: reverse order.",
                "abc": "Not quite: that is print-before-recurse.",
                "bca": "Not quite: trace indices 2, 1, 0.",
            },
        },
        {
            "id": "t13-cost",
            "conceptId": "repeated-subproblems",
            "title": "Naive Fibonacci solves the same problem again and again",
            "explanation": r"`fib(n-1) + fib(n-2)` creates two overlapping trees of calls. `fib(2)` is recomputed many times, so the work grows exponentially.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Fixing the waste",
                    "content": "Memoisation stores each result the first time; an iterative version keeps only the last two values.",
                },
            ],
            "example": r"A call tree for `fibonacci(4)` reaches `fibonacci(2)` more than once.",
            "question": {
                "prompt": "What is the main inefficiency of naive recursive Fibonacci?",
                "choices": [
                    {"id": "repeat", "text": "It recomputes the same subproblems many times"},
                    {"id": "array", "text": "It stores every result in an array"},
                    {"id": "base", "text": "It cannot handle n < 2"},
                ],
            },
            "outcomes": {
                "repeat": {
                    "feedback": "Right: overlapping subproblems are solved repeatedly.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t13-limit",
                },
                "array": {
                    "feedback": "Not quite: the naive version stores nothing; that is why it repeats work.",
                    "remediation": "Memoisation would add storage; the naive version lacks it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "memoisation-confusion",
                    "nextNodeId": "t13-cost",
                },
                "base": {
                    "feedback": "Not quite: `n < 2` is handled by the base case.",
                    "remediation": "The inefficiency is in the branching recursive step.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "memoisation-confusion",
                    "nextNodeId": "t13-cost",
                },
            },
            "keywords": ["Fibonacci", "memoisation", "overlapping subproblems"],
            "choiceExplanations": {
                "repeat": "Correct: repeated subproblems.",
                "array": "Not quite: no array is used.",
                "base": "Not quite: the base case is fine.",
            },
        },
        {
            "id": "t13-limit",
            "conceptId": "stack-overflow",
            "title": "When the call chain never reaches an end",
            "explanation": "Each call consumes a stack frame. If the base case is missing or the step moves away from it, frames accumulate until the JVM throws StackOverflowError.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "A compile-time clean method can still fail",
                    "content": "The code can be syntactically perfect and still recurse forever; termination is a behaviour, not a syntax property.",
                },
            ],
            "example": r"`factorial(-1)` with a `n - 1` step goes −2, −3, … and never reaches `n == 0`.",
            "question": {
                "prompt": "What most directly causes a stack overflow in a recursive method?",
                "choices": [
                    {"id": "no-stop", "text": "A missing or unreachable base case"},
                    {"id": "locals", "text": "Declaring too many local variables"},
                    {"id": "long", "text": "Using long instead of int for the result"},
                ],
            },
            "outcomes": {
                "no-stop": {
                    "feedback": "Right: calls keep piling up when nothing stops them.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "locals": {
                    "feedback": "Not quite: locals matter for frame size, but the runaway chain is the cause.",
                    "remediation": "Check whether every chain of calls can reach a base case.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "stack-overflow-cause",
                    "nextNodeId": None,
                },
                "long": {
                    "feedback": "Not quite: the result type affects range, not termination.",
                    "remediation": "Termination depends on the base case and the direction of the recursive step.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "stack-overflow-cause",
                    "nextNodeId": None,
                },
            },
            "keywords": ["stack overflow", "termination", "base case"],
            "choiceExplanations": {
                "no-stop": "Correct: no reachable stop means unbounded calls.",
                "locals": "Not quite: that affects frame size, not the cause here.",
                "long": "Not quite: the result type does not control termination.",
            },
        },
    ],
}

if __name__ == "__main__":
    out = payload("cos201-java-t13", FLOW, "assets/cos201-java-t13.notes.md")
    with open("cos201-java-t13.payload.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print("cos201-java-t13 OK:", out["total"], "chars |", len(out["notes"]), "notes |", len(FLOW["nodes"]), "nodes")
