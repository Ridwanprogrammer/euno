import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t6-register-types",
    "foundation": {
        "title": "Foundation: a register is a row of flip-flops",
        "explanation": "One flip-flop stores one bit. A group of them sharing a clock and control signals is a register, which stores a multi-bit value. A counter is a register whose next value is computed by logic, so it walks through a prescribed sequence.",
        "sections": [
            {
                "kind": "formal",
                "title": "Registers store, counters count",
                "content": "A register holds or moves a word. A counter updates its value at each clock event according to a next-state rule. Both are small state-holding blocks inside processors, timers and interfaces.",
            },
            {
                "kind": "notation",
                "title": "Serial and parallel",
                "content": "Serial means one bit at a time; parallel means several bits at once. The four register types are named by how data enters and leaves: SISO, SIPO, PISO and PIPO.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "The four register types",
            "items": [
                {"label": "SISO", "content": "Serial in, serial out"},
                {"label": "SIPO", "content": "Serial in, parallel out"},
                {"label": "PISO", "content": "Parallel in, serial out"},
                {"label": "PIPO", "content": "Parallel in, parallel out"},
            ],
        },
        "keywords": ["register", "counter", "flip-flop", "serial", "parallel"],
    },
    "nodes": [
        {
            "id": "t6-register-types",
            "conceptId": "register-types",
            "title": "Register types describe how data moves",
            "explanation": "A register is characterised by its input and output modes. The same storage cells serve very different jobs depending on how the bits enter and leave.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "What each type is for",
                    "content": "SISO delays a bit stream; SIPO turns a stream into a word; PISO sends a word over one line; PIPO holds or transfers a word in parallel.",
                },
            ],
            "example": "A 4-bit PIPO register loads four inputs together and exposes four outputs on the same clock edge.",
            "question": {
                "prompt": "A chip receives a word in parallel but must send it over a single wire. Which register type does the job?",
                "choices": [
                    {"id": "piso", "text": "PISO"},
                    {"id": "sipo", "text": "SIPO"},
                    {"id": "pipo", "text": "PIPO"},
                ],
            },
            "outcomes": {
                "piso": {
                    "feedback": "Right: parallel in, serial out.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-shift",
                },
                "sipo": {
                    "feedback": "Not quite: SIPO is the opposite direction (serial in, parallel out).",
                    "remediation": "Read the letters as the path: first the input mode, then the output mode. Parallel in, serial out is PISO.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "register-direction-confusion",
                    "nextNodeId": "t6-register-types",
                    "reexplainNodeId": "t6-register-types-reexplain",
                },
                "pipo": {
                    "feedback": "Not quite: PIPO keeps the data in parallel at both ends; it cannot serialize it.",
                    "remediation": "To leave over one wire the output must be serial, so the type ends in O (out serial): PISO.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "register-direction-confusion",
                    "nextNodeId": "t6-register-types",
                    "reexplainNodeId": "t6-register-types-reexplain",
                },
            },
            "keywords": ["SISO", "SIPO", "PISO", "PIPO"],
            "choiceExplanations": {
                "piso": "Correct: parallel in, serial out.",
                "sipo": "Not quite: that converts serial to parallel.",
                "pipo": "Not quite: both ends stay parallel.",
            },
        },
        {
            "id": "t6-register-types-reexplain",
            "kind": "reexplain",
            "conceptId": "register-types",
            "title": "Breaking it down: read the name as input-then-output",
            "explanation": "The four letters are two pairs. The first letter is how data enters, the second how it leaves. P = parallel (many bits at once), S = serial (one bit at a time).",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Decode the name",
                    "content": "PISO = Parallel In, Serial Out. SIPO = Serial In, Parallel Out. SISO = serial both ways. PIPO = parallel both ways.",
                },
            ],
            "example": "Sending a byte over a single wire: load it in parallel, shift it out serially → PISO.",
            "question": {
                "prompt": "Which type converts a serial line into a parallel word?",
                "choices": [
                    {"id": "sipo", "text": "SIPO"},
                    {"id": "piso", "text": "PISO"},
                ],
            },
            "outcomes": {
                "sipo": {
                    "feedback": "Right: serial in, parallel out.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-shift",
                },
                "piso": {
                    "feedback": "Careful: PISO goes the other way (parallel in, serial out).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "register-direction-confusion",
                    "nextNodeId": "t6-shift",
                },
            },
            "keywords": ["SIPO", "PISO"],
            "choiceExplanations": {
                "sipo": "Correct: serial in, parallel out.",
                "piso": "Not quite: that is parallel in, serial out.",
            },
        },
        {
            "id": "t6-shift",
            "conceptId": "shift-register",
            "title": "A shift register moves every bit one place per edge",
            "explanation": r"On each active edge the stored bits move one position and the serial input fills the vacated end. For a right shift with serial input $d$: $Q_3^+=d$, $Q_2^+=Q_3$, $Q_1^+=Q_2$, $Q_0^+=Q_1$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Predict the next state",
                    "content": "Write the next value of each position from its left neighbour. The superscript plus means next state, not arithmetic addition.",
                },
            ],
            "example": "Holding `1011` and shifting right with input 0 gives `0101`.",
            "question": {
                "prompt": "A 4-bit right-shift register holds `1011` and the serial input is 0. What does it hold after one shift?",
                "choices": [
                    {"id": "0101", "text": "`0101`"},
                    {"id": "1011", "text": "`1011`"},
                    {"id": "1101", "text": "`1101`"},
                ],
            },
            "outcomes": {
                "0101": {
                    "feedback": "Right: each bit moves right and 0 enters at the left.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-counter-sequence",
                },
                "1011": {
                    "feedback": "Not quite: the register updates on every active edge; the old value is not kept.",
                    "remediation": "Write the new positions left to right: input, old Q3, old Q2, old Q1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "shift-does-nothing",
                    "nextNodeId": "t6-shift",
                    "reexplainNodeId": "t6-shift-reexplain",
                },
                "1101": {
                    "feedback": "Not quite: that is a left shift (the bits moved the other way).",
                    "remediation": "For a right shift each bit moves toward the least significant end, and the serial input enters at the most significant end.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "shift-direction",
                    "nextNodeId": "t6-shift",
                    "reexplainNodeId": "t6-shift-reexplain",
                },
            },
            "keywords": ["shift register", "serial input", "next state"],
            "choiceExplanations": {
                "0101": "Correct: `0` + old `101` = `0101`.",
                "1011": "Not quite: the state changes at every edge.",
                "1101": "Not quite: that is a left shift.",
            },
        },
        {
            "id": "t6-shift-reexplain",
            "kind": "reexplain",
            "conceptId": "shift-register",
            "title": "Breaking it down: write each next position from its neighbour",
            "explanation": "For a right shift, position 3 takes the input, position 2 takes old position 3, position 1 takes old position 2, and position 0 takes old position 1.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One row of the table",
                    "content": "Old: `1 0 1 1` (Q3 Q2 Q1 Q0), input 0. New: `0 1 0 1`.",
                },
            ],
            "example": "Another shift with input 1: `0 1 0 1` becomes `1 0 1 0`.",
            "question": {
                "prompt": "A right-shift register holds `1100` with serial input 1. Next state?",
                "choices": [
                    {"id": "1110", "text": "`1110`"},
                    {"id": "0110", "text": "`0110`"},
                ],
            },
            "outcomes": {
                "1110": {
                    "feedback": "Right: input 1 enters at the left; the rest move right.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-counter-sequence",
                },
                "0110": {
                    "feedback": "Careful: 0 entering would be a serial input of 0; here it is 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "shift-direction",
                    "nextNodeId": "t6-counter-sequence",
                },
            },
            "keywords": ["shift register"],
            "choiceExplanations": {
                "1110": "Correct: input, then old Q3 Q2 Q1.",
                "0110": "Not quite: the serial input is 1, not 0.",
            },
        },
        {
            "id": "t6-counter-sequence",
            "conceptId": "counter-sequence",
            "title": "Counters follow a state sequence",
            "explanation": r"An $n$-bit binary up-counter cycles through $2^n$ states, from 0 to $2^n-1$, then returns to 0. Each active edge adds 1. A down-counter subtracts 1.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The 3-bit sequence",
                    "content": r"$000\to001\to010\to011\to100\to101\to110\to111\to000$.",
                },
            ],
            "example": "After `101` (5) the next up-count is `110` (6).",
            "question": {
                "prompt": "A 3-bit binary up-counter shows `101`. What is the next state?",
                "choices": [
                    {"id": "110", "text": "`110`"},
                    {"id": "100", "text": "`100`"},
                    {"id": "111", "text": "`111`"},
                ],
            },
            "outcomes": {
                "110": {
                    "feedback": "Right: 101 + 1 = 110.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-ripple-sync",
                },
                "100": {
                    "feedback": "Not quite: that subtracts 1 instead of adding.",
                    "remediation": "An up-counter adds 1 to the binary value: 5 becomes 6, `101` becomes `110`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "counts-down",
                    "nextNodeId": "t6-counter-sequence",
                    "reexplainNodeId": "t6-counter-sequence-reexplain",
                },
                "111": {
                    "feedback": "Not quite: that skips a state; adding 1 to `101` gives `110`.",
                    "remediation": "Add 1 with binary carries from the least significant bit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "counter-skips-state",
                    "nextNodeId": "t6-counter-sequence",
                    "reexplainNodeId": "t6-counter-sequence-reexplain",
                },
            },
            "keywords": ["counter", "binary sequence", "up-counter"],
            "choiceExplanations": {
                "110": "Correct: 5 + 1 = 6.",
                "100": "Not quite: that is 5 - 1.",
                "111": "Not quite: that jumps two steps.",
            },
        },
        {
            "id": "t6-counter-sequence-reexplain",
            "kind": "reexplain",
            "conceptId": "counter-sequence",
            "title": "Breaking it down: add one with carries",
            "explanation": "Binary counting is ordinary addition of 1: flip the least significant bit; if it was 1, carry into the next bit and repeat.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Work an example",
                    "content": "`101` + 1: last bit 1→0 with carry; middle 0→1; result `110`.",
                },
            ],
            "example": "`011` + 1: last bit 1→0, carry; middle 1→0, carry; first 0→1: `100`.",
            "question": {
                "prompt": "A 3-bit up-counter shows `011`. Next state?",
                "choices": [
                    {"id": "100", "text": "`100`"},
                    {"id": "010", "text": "`010`"},
                ],
            },
            "outcomes": {
                "100": {
                    "feedback": "Right: the carry propagates through both 1s.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-ripple-sync",
                },
                "010": {
                    "feedback": "Careful: that subtracts; an up-counter adds.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "counts-down",
                    "nextNodeId": "t6-ripple-sync",
                },
            },
            "keywords": ["counter", "carry"],
            "choiceExplanations": {
                "100": "Correct: 3 + 1 = 4.",
                "010": "Not quite: 3 - 1 = 2.",
            },
        },
        {
            "id": "t6-ripple-sync",
            "conceptId": "counter-timing",
            "title": "Ripple counters are simple; synchronous counters are faster",
            "explanation": "A ripple (asynchronous) counter lets one flip-flop's output clock the next, so delay accumulates stage by stage. A synchronous counter clocks every flip-flop together and uses logic to decide which bits toggle.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Trade-off",
                    "content": "Ripple: fewer gates, but the worst-case delay passes through many stages. Synchronous: more next-state logic, but all outputs settle within one clock period.",
                },
            ],
            "example": "In an 8-bit ripple counter the last stage may change long after the first; a synchronous version updates all eight together.",
            "question": {
                "prompt": "Why can a wide ripple counter be slow?",
                "choices": [
                    {"id": "chain", "text": "Each stage waits for the previous stage's output."},
                    {"id": "more-ff", "text": "It needs more flip-flops than a synchronous counter."},
                    {"id": "no-down", "text": "It cannot count down."},
                ],
            },
            "outcomes": {
                "chain": {
                    "feedback": "Right: the delay accumulates along the chain.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-modulo",
                },
                "more-ff": {
                    "feedback": "Not quite: both use the same number of flip-flops for the same width; the difference is the clocking.",
                    "remediation": "Ripple counters clock each stage from the previous stage, so the total delay is the sum along the chain.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ripple-slower-because-more-ff",
                    "nextNodeId": "t6-ripple-sync",
                    "reexplainNodeId": "t6-ripple-sync-reexplain",
                },
                "no-down": {
                    "feedback": "Not quite: direction is a design choice, not the reason for the delay.",
                    "remediation": "The speed issue is propagation delay through the chain of stages.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ripple-slower-because-more-ff",
                    "nextNodeId": "t6-ripple-sync",
                    "reexplainNodeId": "t6-ripple-sync-reexplain",
                },
            },
            "keywords": ["ripple counter", "synchronous counter", "propagation delay"],
            "choiceExplanations": {
                "chain": "Correct: the delay accumulates stage by stage.",
                "more-ff": "Not quite: the flip-flop count is the same for the same width.",
                "no-down": "Not quite: counting direction is unrelated to the delay.",
            },
        },
        {
            "id": "t6-ripple-sync-reexplain",
            "kind": "reexplain",
            "conceptId": "counter-timing",
            "title": "Breaking it down: the clock ripples through the chain",
            "explanation": "In a ripple counter only the first stage sees the main clock; each later stage is clocked by the previous output. The last stage therefore changes after all earlier ones have settled.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "A chain of causes",
                    "content": "Stage 1 changes, which clocks stage 2, which clocks stage 3… Total delay ≈ sum of stage delays.",
                },
            ],
            "example": "If each stage takes 10 ns, an 8-bit ripple counter can take ~70 ns for the last bit, while a synchronous one settles in one clock period plus logic delay.",
            "question": {
                "prompt": "Which counter has all flip-flops driven by the same clock?",
                "choices": [
                    {"id": "sync", "text": "Synchronous"},
                    {"id": "ripple", "text": "Ripple"},
                ],
            },
            "outcomes": {
                "sync": {
                    "feedback": "Right: that is the definition of synchronous.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-modulo",
                },
                "ripple": {
                    "feedback": "Careful: in a ripple counter each stage is clocked by the previous one.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ripple-slower-because-more-ff",
                    "nextNodeId": "t6-modulo",
                },
            },
            "keywords": ["synchronous", "ripple"],
            "choiceExplanations": {
                "sync": "Correct: one shared clock.",
                "ripple": "Not quite: ripple stages are chained.",
            },
        },
        {
            "id": "t6-modulo",
            "conceptId": "modulo-counter",
            "title": "Modulo-N counters recycle after N states",
            "explanation": "A modulo-N counter has N states before repeating. The smallest number of flip-flops is the smallest n with 2^n ≥ N. Unused codes need defined recovery behaviour if the design must be robust.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Bits versus states",
                    "content": r"$n$ flip-flops give $2^n$ codes but a modulo-$N$ counter uses only $N$ of them, resetting (or steering) after the $N$th state.",
                },
            ],
            "example": "A modulo-10 (decade) counter needs 4 flip-flops, since 2^3 < 10 ≤ 2^4, and six codes are unused.",
            "question": {
                "prompt": "How many flip-flops does a modulo-10 counter need at minimum?",
                "choices": [
                    {"id": "four", "text": "4"},
                    {"id": "ten", "text": "10"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "four": {
                    "feedback": r"Right: $2^4=16\ge10$ while $2^3=8<10$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "ten": {
                    "feedback": "Not quite: 10 is the number of states, not of bits; binary codes pack states.",
                    "remediation": r"Find the smallest $n$ with $2^n\ge10$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-ff-per-state",
                    "nextNodeId": "t6-modulo",
                    "reexplainNodeId": "t6-modulo-reexplain",
                },
                "three": {
                    "feedback": r"Not quite: 3 flip-flops give only 8 codes, fewer than 10 states.",
                    "remediation": r"$2^3=8<10$, so add one more bit: $2^4=16$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-ff-per-state",
                    "nextNodeId": "t6-modulo",
                    "reexplainNodeId": "t6-modulo-reexplain",
                },
            },
            "keywords": ["modulo-N counter", "flip-flop count", "unused states"],
            "choiceExplanations": {
                "four": r"Correct: $16\ge10$.",
                "ten": "Not quite: states are encoded in binary.",
                "three": r"Not quite: 8 codes are too few.",
            },
        },
        {
            "id": "t6-modulo-reexplain",
            "kind": "reexplain",
            "conceptId": "modulo-counter",
            "title": "Breaking it down: bits double the available codes",
            "explanation": r"Each flip-flop doubles the number of codes: $1,2,4,8,16,\ldots$ Find the first value at least $N$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Just enough bits",
                    "content": r"For $N=10$: $8<10\le16$, so 4 bits.",
                },
            ],
            "example": "Modulo-6 needs 3 bits (8 ≥ 6), with 2 unused codes.",
            "question": {
                "prompt": "Minimum bits for a modulo-6 counter?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "six", "text": "6"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": r"Right: $8\ge6$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "six": {
                    "feedback": "Not quite: codes are binary, so 3 bits already give 8 codes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-ff-per-state",
                    "nextNodeId": None,
                },
            },
            "keywords": ["modulo counter"],
            "choiceExplanations": {
                "three": r"Correct: $2^3=8\ge6$.",
                "six": "Not quite: one flip-flop per state is not needed.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t6.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t6", **enc}, f, ensure_ascii=False)
    print("csc215-t6 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
