import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t4-no-memory",
    "foundation": {
        "title": "Foundation: combinational means no memory",
        "explanation": "A combinational circuit's output depends only on the inputs present right now. It has no stored state, so the same inputs always give the same outputs. This is the opposite of a sequential circuit, whose output can also depend on what happened earlier.",
        "sections": [
            {
                "kind": "formal",
                "title": "The defining property",
                "content": r"For a combinational function, $F(x_1,\ldots,x_n)$ is determined entirely by the current inputs. A half adder, a multiplexer and a decoder are all combinational; a flip-flop or counter is not.",
            },
            {
                "kind": "why",
                "title": "Deciding which one you need is the first design choice",
                "content": "If the answer depends on history (“remember that the button was pressed”), you need state. If it depends only on the current values, combinational logic is enough.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Two kinds of digital circuit",
            "items": [
                {"label": "Combinational", "content": "Output = function of current inputs only"},
                {"label": "Sequential", "content": "Output = function of inputs and stored state"},
            ],
        },
        "keywords": ["combinational logic", "sequential logic", "memory", "state"],
    },
    "nodes": [
        {
            "id": "t4-no-memory",
            "conceptId": "combinational-vs-sequential",
            "title": "The output depends on what is happening now",
            "explanation": "A light controlled by a switch is the simplest picture: the output follows the switch position. No history is stored. A circuit with feedback and stored bits breaks this pattern.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Test whether memory is involved",
                    "content": "Ask whether two different past histories could leave the circuit in different states with the same present inputs. If yes, it is sequential.",
                },
            ],
            "example": "A 2-to-1 multiplexer always outputs the selected input; a traffic-light controller must remember which phase it is in.",
            "question": {
                "prompt": "Which of these is a sequential circuit?",
                "choices": [
                    {"id": "counter", "text": "A counter that remembers its count"},
                    {"id": "mux", "text": "A 2-to-1 multiplexer"},
                    {"id": "adder", "text": "A full adder"},
                ],
            },
            "outcomes": {
                "counter": {
                    "feedback": "Right: the count is stored state, so the output depends on history.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-design",
                },
                "mux": {
                    "feedback": "Not quite: a multiplexer's output is just the selected data input at this moment.",
                    "remediation": "Look for storage. A MUX has no stored value; a counter keeps its count between clock edges.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-mux-with-memory",
                    "nextNodeId": "t4-no-memory",
                    "reexplainNodeId": "t4-no-memory-reexplain",
                },
                "adder": {
                    "feedback": "Not quite: a full adder computes its sum and carry from the current inputs alone.",
                    "remediation": "Adders are pure functions of their inputs. Sequential circuits keep state, usually with flip-flops.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-adder-with-memory",
                    "nextNodeId": "t4-no-memory",
                    "reexplainNodeId": "t4-no-memory-reexplain",
                },
            },
            "keywords": ["combinational", "sequential", "state", "memory"],
            "choiceExplanations": {
                "counter": "Correct: it stores a count, so its behaviour depends on the past.",
                "mux": "Not quite: a MUX is a pure selector with no stored state.",
                "adder": "Not quite: an adder's output is determined by its current inputs.",
            },
        },
        {
            "id": "t4-no-memory-reexplain",
            "kind": "reexplain",
            "conceptId": "combinational-vs-sequential",
            "title": "Breaking it down: memory means the past can change the answer",
            "explanation": "Imagine resetting the circuit and feeding the same inputs twice, once after a long history and once after a short one. If the output can differ, something was remembered.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Where memory hides",
                    "content": "Feedback (outputs wired back to inputs) and flip-flops are the usual signs. Without them, a gate network cannot remember.",
                },
            ],
            "example": "A counter at 5 and a counter at 0 both receive “no input”, but they output different values: memory. A MUX receiving the same data and select lines always outputs the same thing.",
            "question": {
                "prompt": "A circuit's output changes only when its inputs change, and returning the inputs to an earlier state returns the same output. What is it?",
                "choices": [
                    {"id": "combinational", "text": "Combinational"},
                    {"id": "sequential", "text": "Sequential"},
                ],
            },
            "outcomes": {
                "combinational": {
                    "feedback": "Right: no dependence on history.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-design",
                },
                "sequential": {
                    "feedback": "Careful: sequential circuits can remember, so the same inputs need not give the same output.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-mux-with-memory",
                    "nextNodeId": "t4-design",
                },
            },
            "keywords": ["combinational", "sequential"],
            "choiceExplanations": {
                "combinational": "Correct: output depends only on current inputs.",
                "sequential": "Not quite: sequential circuits can remember earlier inputs.",
            },
        },
        {
            "id": "t4-design",
            "conceptId": "combinational-design",
            "title": "Translate a specification into logic",
            "explanation": "Start from the words, name the signals, enumerate every case in a truth table, derive and simplify expressions, then draw and verify the gates.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The design procedure",
                    "content": "1. Name inputs and outputs. 2. Write a truth table for every input combination. 3. Derive a Boolean expression for each output. 4. Simplify. 5. Draw the gates and check the circuit against the table.",
                },
                {
                    "kind": "why",
                    "title": "Why a truth table first?",
                    "content": r"With $n$ inputs there are exactly $2^n$ cases, so the table is complete and checkable. It catches specifications that the words leave ambiguous.",
                },
            ],
            "example": "“The alarm sounds if the door opens and the system is armed, or if the panic button is pressed”: with $D$, $A$ and $P$, the table has 8 rows and gives $F=DA+P$.",
            "question": {
                "prompt": "What is the best first step when turning a word description into a combinational circuit?",
                "choices": [
                    {"id": "name-table", "text": "Name the inputs and outputs and write a truth table."},
                    {"id": "draw", "text": "Draw gates immediately and adjust them until it seems right."},
                    {"id": "simplify", "text": "Simplify an expression before knowing the full function."},
                ],
            },
            "outcomes": {
                "name-table": {
                    "feedback": "Right: the table is the complete specification and makes the expression checkable.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-adders",
                },
                "draw": {
                    "feedback": "Not quite: drawing before enumerating cases invites missed rows and untested conditions.",
                    "remediation": "List every input combination first; then each gate you draw has a row to answer to.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "designs-by-guessing-gates",
                    "nextNodeId": "t4-design",
                    "reexplainNodeId": "t4-design-reexplain",
                },
                "simplify": {
                    "feedback": "Not quite: you cannot simplify a function you have not fully specified.",
                    "remediation": "Write the truth table (or the full minterm list) first, then simplify.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "simplifies-too-early",
                    "nextNodeId": "t4-design",
                    "reexplainNodeId": "t4-design-reexplain",
                },
            },
            "keywords": ["design procedure", "truth table", "specification"],
            "choiceExplanations": {
                "name-table": "Correct: a complete truth table is the specification.",
                "draw": "Not quite: without the full table you cannot know what the circuit must do in every case.",
                "simplify": "Not quite: simplification needs the full expression first.",
            },
        },
        {
            "id": "t4-design-reexplain",
            "kind": "reexplain",
            "conceptId": "combinational-design",
            "title": "Breaking it down: words -> table -> expression -> gates",
            "explanation": "Each stage answers a different question: what are the signals, what must happen in every case, how do I write that compactly, and how do I build it.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Keep the table as your test",
                    "content": "After simplifying, re-evaluate your expression on every row of the table. A mismatch means the simplification or the translation is wrong.",
                },
            ],
            "example": "For the alarm, the table row D=1, A=0, P=0 must give 0, and $DA+P$ does.",
            "question": {
                "prompt": "After simplifying an expression, what is the best check?",
                "choices": [
                    {"id": "table", "text": "Evaluate it on every row of the original truth table."},
                    {"id": "one-row", "text": "Test the one row where the output is 1."},
                ],
            },
            "outcomes": {
                "table": {
                    "feedback": "Right: the table is the complete specification.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-adders",
                },
                "one-row": {
                    "feedback": "Careful: a single row cannot catch a wrong simplification in the other rows.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "tests-one-case",
                    "nextNodeId": "t4-adders",
                },
            },
            "keywords": ["verification", "truth table"],
            "choiceExplanations": {
                "table": "Correct: check all rows.",
                "one-row": "Not quite: check every row.",
            },
        },
        {
            "id": "t4-adders",
            "conceptId": "adders",
            "title": "Adders combine binary digits",
            "explanation": "A half adder adds two bits; a full adder also accepts a carry from the previous column. Chaining full adders adds multi-bit numbers.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The equations",
                    "content": r"Half adder: $S=A\oplus B$, $C=AB$. Full adder: $S=A\oplus B\oplus C_{in}$, $C_{out}=AB+AC_{in}+BC_{in}$.",
                },
                {
                    "kind": "why",
                    "title": "Why “half”?",
                    "content": "The half adder has no carry input, so it can only handle the first (least significant) column or a pair of bits with no incoming carry.",
                },
            ],
            "example": r"$1+1$ with $C_{in}=1$ gives $S=1$ and $C_{out}=1$: $3$ in two output bits.",
            "question": {
                "prompt": "A full adder receives $A=1$, $B=1$, $C_{in}=1$. What are $S$ and $C_{out}$?",
                "choices": [
                    {"id": "s1c1", "text": r"$S=1$, $C_{out}=1$"},
                    {"id": "s0c0", "text": r"$S=0$, $C_{out}=0$"},
                    {"id": "s1c0", "text": r"$S=1$, $C_{out}=0$"},
                ],
            },
            "outcomes": {
                "s1c1": {
                    "feedback": r"Correct: $1\oplus1\oplus1=1$ and at least two inputs are 1, so $C_{out}=1$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-mux",
                },
                "s0c0": {
                    "feedback": r"Not quite: three 1s give an odd sum ($S=1$) and a carry ($C_{out}=1$).",
                    "remediation": r"Count the 1s: odd count means $S=1$; two or more means $C_{out}=1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adder-xor-confusion",
                    "nextNodeId": "t4-adders",
                    "reexplainNodeId": "t4-adders-reexplain",
                },
                "s1c0": {
                    "feedback": r"Not quite: the sum is right, but 1+1 already produces a carry.",
                    "remediation": r"$C_{out}=AB+AC_{in}+BC_{in}$: any pair of 1s makes it 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adder-carry-missed",
                    "nextNodeId": "t4-adders",
                    "reexplainNodeId": "t4-adders-reexplain",
                },
            },
            "keywords": ["half adder", "full adder", "carry", "sum"],
            "choiceExplanations": {
                "s1c1": r"Correct: $S=1$, $C_{out}=1$.",
                "s0c0": r"Not quite: the 1s do not cancel; the sum is odd and a carry occurs.",
                "s1c0": r"Not quite: the sum is correct but the carry is not.",
            },
        },
        {
            "id": "t4-adders-reexplain",
            "kind": "reexplain",
            "conceptId": "adders",
            "title": "Breaking it down: sum is the odd bit, carry is the majority",
            "explanation": r"The sum is the XOR of the inputs: 1 when an odd number of inputs are 1. The carry is 1 when at least two inputs are 1.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count, don't guess",
                    "content": r"For $A=1,B=1,C_{in}=1$: three 1s is odd, so $S=1$; at least two, so $C_{out}=1$.",
                },
            ],
            "example": r"$A=1,B=0,C_{in}=1$: two 1s is even, so $S=0$; a pair exists, so $C_{out}=1$.",
            "question": {
                "prompt": r"$A=1$, $B=0$, $C_{in}=1$: what is $S$?",
                "choices": [
                    {"id": "zero", "text": r"$S=0$"},
                    {"id": "one", "text": r"$S=1$"},
                ],
            },
            "outcomes": {
                "zero": {
                    "feedback": r"Right: two 1s is an even count.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-mux",
                },
                "one": {
                    "feedback": r"Careful: $1\oplus0\oplus1=0$; count the 1s instead of reading them left to right.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adder-xor-confusion",
                    "nextNodeId": "t4-mux",
                },
            },
            "keywords": ["full adder", "sum"],
            "choiceExplanations": {
                "zero": r"Correct: $S=0$.",
                "one": r"Not quite: two inputs are 1, an even count.",
            },
        },
        {
            "id": "t4-mux",
            "conceptId": "mux-decoder",
            "title": "Select or decode information",
            "explanation": "A multiplexer chooses one of several data inputs; a decoder activates one of several output lines from a code. Both are common combinational blocks.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The key formulas",
                    "content": r"A 2-to-1 MUX with select $S$: $Y=S'D_0+SD_1$. With $n$ select bits a MUX chooses among $2^n$ inputs. An $n$-to-$2^n$ decoder activates exactly one output line for each input code.",
                },
                {
                    "kind": "why",
                    "title": "Where they are used",
                    "content": "Multiplexers route data and implement Boolean functions directly; decoders select memory addresses and instructions.",
                },
            ],
            "example": r"With $S=1$ the MUX output is $D_1$: $Y=0\cdot D_0+1\cdot D_1=D_1$.",
            "question": {
                "prompt": "A 4-to-1 multiplexer needs how many select lines?",
                "choices": [
                    {"id": "two", "text": "2"},
                    {"id": "four", "text": "4"},
                    {"id": "one", "text": "1"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": r"Right: $2^2=4$ data inputs, so 2 select lines.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "four": {
                    "feedback": "Not quite: four is the number of data inputs, not of select lines.",
                    "remediation": r"$n$ select lines choose among $2^n$ inputs. For 4 inputs, solve $2^n=4$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "select-lines-equal-inputs",
                    "nextNodeId": "t4-mux",
                    "reexplainNodeId": "t4-mux-reexplain",
                },
                "one": {
                    "feedback": "Not quite: one select line can only choose between two inputs.",
                    "remediation": r"Each select line doubles the number of choices: 1 line → 2 inputs, 2 lines → 4.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "select-lines-equal-inputs",
                    "nextNodeId": "t4-mux",
                    "reexplainNodeId": "t4-mux-reexplain",
                },
            },
            "keywords": ["multiplexer", "decoder", "select line"],
            "choiceExplanations": {
                "two": r"Correct: $2^2=4$.",
                "four": "Not quite: 4 is the number of data inputs.",
                "one": "Not quite: that would choose between only two inputs.",
            },
        },
        {
            "id": "t4-mux-reexplain",
            "kind": "reexplain",
            "conceptId": "mux-decoder",
            "title": "Breaking it down: select lines are binary choice bits",
            "explanation": r"With $n$ select bits there are $2^n$ distinct codes, and each code must pick one data input. That is why the count doubles with every select line.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count the codes",
                    "content": "1 select bit: codes 0,1 → 2 inputs. 2 bits: 00,01,10,11 → 4 inputs. 3 bits → 8 inputs.",
                },
            ],
            "example": "An 8-to-1 MUX has 3 select lines.",
            "question": {
                "prompt": "An 8-to-1 multiplexer needs how many select lines?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "eight", "text": "8"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": r"Right: $2^3=8$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "eight": {
                    "feedback": "Careful: 8 is the number of data inputs; each select line doubles the choices.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "select-lines-equal-inputs",
                    "nextNodeId": None,
                },
            },
            "keywords": ["multiplexer", "select line"],
            "choiceExplanations": {
                "three": r"Correct: $2^3=8$.",
                "eight": "Not quite: that is the number of inputs.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t4.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t4", **enc}, f, ensure_ascii=False)
    print("csc215-t4 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
