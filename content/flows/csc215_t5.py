import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t5-latch-vs-ff",
    "foundation": {
        "title": "Foundation: some circuits must remember",
        "explanation": "A combinational circuit reacts only to its current inputs. A sequential circuit also keeps a stored state, so its output can depend on what happened earlier. The memory element is a latch or a flip-flop, and a clock coordinates when state changes.",
        "sections": [
            {
                "kind": "formal",
                "title": "State and transitions",
                "content": "The stored bits are the **state**. Moving from one state to the next on a clock event is a **state transition**. A synchronous circuit changes state only at clock edges.",
            },
            {
                "kind": "notation",
                "title": "Q and Q'",
                "content": r"A one-bit memory element exposes $Q$ and its complement $Q'$ (also written $\overline Q$). $Q_{next}$ is the value after the next active clock event.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Level versus edge",
            "items": [
                {"label": "Latch", "content": "Transparent while enable is at a level"},
                {"label": "Flip-flop", "content": "Samples only at a clock edge"},
            ],
        },
        "keywords": ["sequential circuit", "state", "latch", "flip-flop", "clock"],
    },
    "nodes": [
        {
            "id": "t5-latch-vs-ff",
            "conceptId": "latch-vs-flipflop",
            "title": "Latches are level-sensitive; flip-flops are edge-triggered",
            "explanation": "Both store a bit, but their timing differs. A latch can change whenever its enable is active; a flip-flop captures only at a clock transition, which makes large synchronous systems easier to coordinate.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The distinction",
                    "content": "A **latch** is transparent during an active level. A **flip-flop** is edge-triggered: it samples its input at a rising or falling clock edge and holds between edges.",
                },
                {
                    "kind": "why",
                    "title": "Why edges help",
                    "content": "If every state element updates on the same edge, the next state is decided from stable values, avoiding races through chains of transparent latches.",
                },
            ],
            "example": "A positive-edge D flip-flop with D changing many times between edges still updates Q only at each rising edge.",
            "question": {
                "prompt": "Which memory element is edge-triggered?",
                "choices": [
                    {"id": "dff", "text": "A D flip-flop"},
                    {"id": "dlatch", "text": "A gated D latch"},
                    {"id": "srlatch", "text": "An SR latch"},
                ],
            },
            "outcomes": {
                "dff": {
                    "feedback": "Right: the flip-flop samples at a clock edge; the latches are level-sensitive.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-sr",
                },
                "dlatch": {
                    "feedback": "Not quite: a gated D latch is transparent while its enable is high.",
                    "remediation": "The word to watch is *edge*. A latch follows a level; a flip-flop captures a transition.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "latch-is-edge-triggered",
                    "nextNodeId": "t5-latch-vs-ff",
                    "reexplainNodeId": "t5-latch-vs-ff-reexplain",
                },
                "srlatch": {
                    "feedback": "Not quite: an SR latch responds to input levels, not clock edges.",
                    "remediation": "Latches are level-sensitive; only flip-flops are edge-triggered.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "latch-is-edge-triggered",
                    "nextNodeId": "t5-latch-vs-ff",
                    "reexplainNodeId": "t5-latch-vs-ff-reexplain",
                },
            },
            "keywords": ["latch", "flip-flop", "edge-triggered", "level-sensitive"],
            "choiceExplanations": {
                "dff": "Correct: a D flip-flop samples on a clock edge.",
                "dlatch": "Not quite: a D latch is level-sensitive.",
                "srlatch": "Not quite: an SR latch responds to levels.",
            },
        },
        {
            "id": "t5-latch-vs-ff-reexplain",
            "kind": "reexplain",
            "conceptId": "latch-vs-flipflop",
            "title": "Breaking it down: a level is a window, an edge is an instant",
            "explanation": "While the enable is high, a latch is like an open window: the value can blow in. A flip-flop is a camera that takes one picture at the clock edge and then ignores changes.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Timing words",
                    "content": "Level-sensitive = responds while a signal is high or low. Edge-triggered = responds at the 0→1 or 1→0 transition only.",
                },
            ],
            "example": "If D changes from 1 to 0 while a latch's enable is high, Q follows to 0. A D flip-flop would keep the old value until the next edge.",
            "question": {
                "prompt": "While the clock is high (not at an edge), a positive-edge D flip-flop with D changing will…",
                "choices": [
                    {"id": "hold", "text": "hold Q until the next rising edge"},
                    {"id": "follow", "text": "follow D immediately"},
                ],
            },
            "outcomes": {
                "hold": {
                    "feedback": "Right: only the edge matters.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-sr",
                },
                "follow": {
                    "feedback": "Careful: that is latch behaviour; a flip-flop waits for the edge.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "latch-is-edge-triggered",
                    "nextNodeId": "t5-sr",
                },
            },
            "keywords": ["latch", "flip-flop"],
            "choiceExplanations": {
                "hold": "Correct: edge-triggered means it samples only at the edge.",
                "follow": "Not quite: following a level is what a latch does.",
            },
        },
        {
            "id": "t5-sr",
            "conceptId": "sr-latch",
            "title": "The SR latch: set, reset, hold, forbidden",
            "explanation": "An SR latch stores one bit. In the NOR-based active-high version, S=1 sets, R=1 resets, S=R=0 holds, and S=R=1 is forbidden because both outputs go low and the next state is unpredictable when the inputs return to 0.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The truth table",
                    "content": r"$S=1,R=0$: $Q=1$. $S=0,R=1$: $Q=0$. $S=0,R=0$: hold. $S=1,R=1$: invalid.",
                },
                {
                    "kind": "why",
                    "title": "Active-low variants",
                    "content": r"A NAND-based SR latch uses $\overline S$ and $\overline R$: its inactive value is 1, not 0. Always check the bubbles on the symbol.",
                },
            ],
            "example": r"After $S=1,R=0$ then $S=0,R=0$, the latch keeps $Q=1$: that is the memory behaviour.",
            "question": {
                "prompt": "For a NOR-based SR latch, what is wrong with S=1 and R=1?",
                "choices": [
                    {"id": "unpredictable", "text": "Both outputs are forced low, and the next state is unpredictable when the inputs return to 0."},
                    {"id": "toggle", "text": "It reliably toggles Q, which is always desired."},
                    {"id": "hold", "text": "Nothing: it is the hold state."},
                ],
            },
            "outcomes": {
                "unpredictable": {
                    "feedback": "Right: the forbidden combination must be avoided.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-dff",
                },
                "toggle": {
                    "feedback": "Not quite: a NOR SR latch does not reliably toggle; it forces both outputs low.",
                    "remediation": "Race conditions decide what happens after S=R=1 is released, so designers treat it as forbidden.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sr-forbidden-is-toggle",
                    "nextNodeId": "t5-sr",
                    "reexplainNodeId": "t5-sr-reexplain",
                },
                "hold": {
                    "feedback": "Not quite: the hold state is S=0, R=0.",
                    "remediation": "Hold means both commands inactive; with both active the outputs cannot keep opposite values.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sr-forbidden-is-hold",
                    "nextNodeId": "t5-sr",
                    "reexplainNodeId": "t5-sr-reexplain",
                },
            },
            "keywords": ["SR latch", "set", "reset", "hold", "forbidden state"],
            "choiceExplanations": {
                "unpredictable": "Correct: the next state depends on which input is released first.",
                "toggle": "Not quite: toggling is JK behaviour, not the basic SR latch.",
                "hold": "Not quite: hold is S=0, R=0.",
            },
        },
        {
            "id": "t5-sr-reexplain",
            "kind": "reexplain",
            "conceptId": "sr-latch",
            "title": "Breaking it down: both commands at once is ambiguous",
            "explanation": "Set and reset ask for opposite values of Q. With both active, the NOR latch drives both outputs to 0, which violates Q and Q' being opposites. When the inputs are released, the feedback loop resolves unpredictably.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The four rows",
                    "content": r"$00$ hold, $01$ reset, $10$ set, $11$ forbidden (for an active-high NOR latch).",
                },
            ],
            "example": "After S=R=1, releasing both may leave Q=1 or Q=0 depending on delays.",
            "question": {
                "prompt": r"For a NOR SR latch with $S=0$, $R=1$, what is $Q$?",
                "choices": [
                    {"id": "zero", "text": r"$Q=0$"},
                    {"id": "one", "text": r"$Q=1$"},
                ],
            },
            "outcomes": {
                "zero": {
                    "feedback": r"Right: $R=1$ resets.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-dff",
                },
                "one": {
                    "feedback": r"Careful: $R=1$ resets to 0; $S=1$ would set.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sr-forbidden-is-hold",
                    "nextNodeId": "t5-dff",
                },
            },
            "keywords": ["SR latch"],
            "choiceExplanations": {
                "zero": r"Correct: reset gives $Q=0$.",
                "one": r"Not quite: that would be set ($S=1$).",
            },
        },
        {
            "id": "t5-dff",
            "conceptId": "d-flipflop",
            "title": "The D flip-flop samples data at an edge",
            "explanation": r"The D flip-flop is the workhorse memory element: at the active edge $Q_{next}=D$, and between edges Q holds. Setup and hold times say how long D must be stable around the edge.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Characteristic equation",
                    "content": r"$Q_{next}=D$ at the active clock edge. Setup time: D stable before the edge. Hold time: D stable after the edge.",
                },
                {
                    "kind": "why",
                    "title": "Two useful views",
                    "content": "It captures D on command of the clock, and it blocks glitches between edges until the next active edge.",
                },
            ],
            "example": "If D is 1 before a rising edge and 0 afterwards, Q stays 1 until the next rising edge, then becomes 0.",
            "question": {
                "prompt": "A positive-edge D flip-flop has D=1 before a rising edge and D=0 after it. What is Q between that edge and the next rising edge?",
                "choices": [
                    {"id": "one", "text": r"$Q=1$"},
                    {"id": "zero", "text": r"$Q=0$"},
                    {"id": "follows", "text": "It follows D, so it becomes 0 immediately"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": "Right: the edge captured 1 and Q holds it until the next edge.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-jk-t",
                },
                "zero": {
                    "feedback": "Not quite: the value captured at the edge was 1; the later change to D is ignored.",
                    "remediation": "Q changes only at the active edge, using the value D had at that instant.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dff-follows-between-edges",
                    "nextNodeId": "t5-dff",
                    "reexplainNodeId": "t5-dff-reexplain",
                },
                "follows": {
                    "feedback": "Not quite: that describes a transparent latch, not an edge-triggered flip-flop.",
                    "remediation": "Edge-triggered means the input is sampled only at the edge; between edges the output is frozen.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dff-follows-between-edges",
                    "nextNodeId": "t5-dff",
                    "reexplainNodeId": "t5-dff-reexplain",
                },
            },
            "keywords": ["D flip-flop", "setup time", "hold time", "metastability"],
            "choiceExplanations": {
                "one": "Correct: Q keeps the captured value until the next edge.",
                "zero": "Not quite: D changed after the edge, so it does not affect Q yet.",
                "follows": "Not quite: following D continuously is latch behaviour.",
            },
        },
        {
            "id": "t5-dff-reexplain",
            "kind": "reexplain",
            "conceptId": "d-flipflop",
            "title": "Breaking it down: the edge takes a snapshot",
            "explanation": "Think of a camera: the scene (D) can change, but the photo (Q) only changes when the shutter (the clock edge) fires. After the photo, changes in the scene do not alter the picture until the next shot.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Setup and hold",
                    "content": "The data must be steady just before and just after the edge; otherwise the flip-flop may go metastable and take an unpredictable time to settle.",
                },
            ],
            "example": "D: 1 1 0 0 1, edges at times 2 and 4. Q captures D at each edge: 1, then 0.",
            "question": {
                "prompt": "At a rising edge D is 0. What does Q become?",
                "choices": [
                    {"id": "zero", "text": r"$Q=0$"},
                    {"id": "previous", "text": "It keeps its previous value"},
                ],
            },
            "outcomes": {
                "zero": {
                    "feedback": "Right: the edge samples D=0.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-jk-t",
                },
                "previous": {
                    "feedback": "Careful: the edge always samples D; holding happens only between edges.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dff-follows-between-edges",
                    "nextNodeId": "t5-jk-t",
                },
            },
            "keywords": ["D flip-flop"],
            "choiceExplanations": {
                "zero": "Correct: Q takes the sampled value.",
                "previous": "Not quite: at an edge, Q updates to D.",
            },
        },
        {
            "id": "t5-jk-t",
            "conceptId": "jk-t-flipflops",
            "title": "JK and T flip-flops add a toggle behaviour",
            "explanation": "JK improves on SR: J=K=1 toggles instead of being forbidden. T toggles when T=1 and holds when T=0, which is exactly what counters need.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Next-state rules",
                    "content": r"JK: $00$ hold, $01$ reset, $10$ set, $11$ toggle. T: $Q_{next}=T\oplus Q$.",
                },
            ],
            "example": r"With $T=1$ the output flips on every active edge, halving the clock frequency.",
            "question": {
                "prompt": "A JK flip-flop has J=1 and K=1. What happens at the active edge?",
                "choices": [
                    {"id": "toggle", "text": "Q toggles"},
                    {"id": "set", "text": "Q is set to 1"},
                    {"id": "reset", "text": "Q is reset to 0"},
                ],
            },
            "outcomes": {
                "toggle": {
                    "feedback": "Right: both 1 is the toggle case.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-state-design",
                },
                "set": {
                    "feedback": "Not quite: J=1, K=0 sets; K=1 changes the behaviour.",
                    "remediation": "Read the JK table row by row: 11 is the exceptional toggle row that SR lacked.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "jk-both-one-is-set",
                    "nextNodeId": "t5-jk-t",
                    "reexplainNodeId": "t5-jk-t-reexplain",
                },
                "reset": {
                    "feedback": "Not quite: J=0, K=1 resets; with both 1 the output toggles.",
                    "remediation": "The row J=K=1 is defined as toggle precisely to avoid the SR forbidden state.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "jk-both-one-is-set",
                    "nextNodeId": "t5-jk-t",
                    "reexplainNodeId": "t5-jk-t-reexplain",
                },
            },
            "keywords": ["JK flip-flop", "T flip-flop", "toggle"],
            "choiceExplanations": {
                "toggle": "Correct: J=K=1 toggles.",
                "set": "Not quite: set is J=1, K=0.",
                "reset": "Not quite: reset is J=0, K=1.",
            },
        },
        {
            "id": "t5-jk-t-reexplain",
            "kind": "reexplain",
            "conceptId": "jk-t-flipflops",
            "title": "Breaking it down: JK is SR with the forbidden row repaired",
            "explanation": "The forbidden SR row (both 1) is redefined in JK as toggle, which is useful and well-defined. T is the toggle-only version.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Compare the tables",
                    "content": r"SR: $11$ invalid. JK: $11$ toggles. T: 1 toggles, 0 holds.",
                },
            ],
            "example": r"A T flip-flop fed by a clock produces a square wave at half the frequency.",
            "question": {
                "prompt": "A T flip-flop has T=0. What happens at the edge?",
                "choices": [
                    {"id": "hold", "text": "It holds"},
                    {"id": "toggle", "text": "It toggles"},
                ],
            },
            "outcomes": {
                "hold": {
                    "feedback": "Right: T=0 holds.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-state-design",
                },
                "toggle": {
                    "feedback": "Careful: toggling happens only when T=1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "t-toggle-always",
                    "nextNodeId": "t5-state-design",
                },
            },
            "keywords": ["T flip-flop"],
            "choiceExplanations": {
                "hold": "Correct: T=0 means no change.",
                "toggle": "Not quite: T must be 1 to toggle.",
            },
        },
        {
            "id": "t5-state-design",
            "conceptId": "state-design",
            "title": "Design a synchronous sequence from a state table",
            "explanation": "Identify the states the system must remember, assign binary codes, derive next-state logic from the current state and inputs, and verify every transition.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The procedure",
                    "content": "1. List states and transitions. 2. Encode states in bits. 3. Build the state table (present state, input, next state, output). 4. Derive and simplify the next-state expressions. 5. Implement with flip-flops and combinational logic. 6. Verify each row.",
                },
                {
                    "kind": "why",
                    "title": "How many bits?",
                    "content": r"The smallest $n$ with $2^n\\ge$ number of states. Five states need three bits ($2^2<5\\le2^3$), and the unused codes need a defined behaviour.",
                },
            ],
            "example": "A two-state controller: idle (0) and busy (1). start moves 0→1; done moves 1→0. The state bit is the memory and the next-state logic is combinational.",
            "question": {
                "prompt": "A controller needs 5 states. What is the smallest number of state bits?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "five", "text": "5"},
                    {"id": "two", "text": "2"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": r"Right: $2^3=8\ge5$, while $2^2=4<5$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "five": {
                    "feedback": "Not quite: one bit per state is wasteful; binary codes pack states into fewer bits.",
                    "remediation": r"Solve $2^n\ge5$: the smallest solution is $n=3$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-bit-per-state",
                    "nextNodeId": "t5-state-design",
                    "reexplainNodeId": "t5-state-design-reexplain",
                },
                "two": {
                    "feedback": r"Not quite: two bits give only $2^2=4$ codes for 5 states.",
                    "remediation": r"Each extra bit doubles the number of codes: 2 bits → 4, 3 bits → 8.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-bit-per-state",
                    "nextNodeId": "t5-state-design",
                    "reexplainNodeId": "t5-state-design-reexplain",
                },
            },
            "keywords": ["state table", "state assignment", "synchronous design"],
            "choiceExplanations": {
                "three": r"Correct: $2^3=8$ covers 5 states.",
                "five": "Not quite: that is one bit per state.",
                "two": r"Not quite: $2^2=4$ is too few.",
            },
        },
        {
            "id": "t5-state-design-reexplain",
            "kind": "reexplain",
            "conceptId": "state-design",
            "title": "Breaking it down: count the codes a bit width offers",
            "explanation": r"$n$ state bits produce $2^n$ distinct code words. You need at least as many codes as states, so find the smallest $n$ with $2^n\ge N$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Doubling",
                    "content": "1 bit: 2 codes. 2 bits: 4. 3 bits: 8. 4 bits: 16.",
                },
            ],
            "example": "9 states need 4 bits, since 8 < 9 ≤ 16.",
            "question": {
                "prompt": "How many bits for 9 states?",
                "choices": [
                    {"id": "four", "text": "4"},
                    {"id": "nine", "text": "9"},
                ],
            },
            "outcomes": {
                "four": {
                    "feedback": r"Right: $2^4=16\ge9$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "nine": {
                    "feedback": "Not quite: codes are binary, so the count doubles per bit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-bit-per-state",
                    "nextNodeId": None,
                },
            },
            "keywords": ["state assignment"],
            "choiceExplanations": {
                "four": r"Correct: $16\ge9$.",
                "nine": "Not quite: one bit per state is not required.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t5.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t5", **enc}, f, ensure_ascii=False)
    print("csc215-t5 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
