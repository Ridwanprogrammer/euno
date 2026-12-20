import json
from flowlib import payload

FLOW = {
    "version": 3,
    "startNodeId": "t2-pair",
    "foundation": {
        "title": "Before the symbols: what a gate promises",
        "explanation": "A gate is a tiny decision made from two voltage states. The rule is fixed: give it the same inputs and it always gives the same output. We name those rules with Boolean expressions and recognise them by their symbols.",
        "sections": [
            {
                "kind": "formal",
                "title": "Two states, one rule each",
                "content": r"Read 0 as low or false and 1 as high or true. A **truth table** lists every input combination and the output the gate promises for it.",
            },
            {
                "kind": "notation",
                "title": "The marks on the diagram",
                "content": r"A dot means AND, a plus means OR, and a bar or prime means NOT. A small circle at an output also means inversion.",
            },
        ],
        "keywords": ["logic gate", "truth table", "Boolean expression", "inversion"],
    },
    "nodes": [
        {
            "id": "t2-pair",
            "conceptId": "and-or-contrast",
            "title": "AND and OR disagree on the mixed rows",
            "explanation": r"Try $A=0$, $B=1$. AND asks “are **both** inputs 1?” and answers 0. OR asks “is **at least one** input 1?” and answers 1. One mixed row tells the two gates apart.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two rules in one table",
                    "content": r"""| $A$ | $B$ | $A\cdot B$ (AND) | $A+B$ (OR) |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |""",
                },
                {
                    "kind": "media",
                    "title": "Recognise the shapes",
                    "content": r'![Six logic gate symbols labelled AND, OR, NOT, NAND, NOR and XOR.](/media/csc215-gate-symbols.svg "The bubble on a NAND or NOR output means inversion.")',
                },
            ],
            "example": r"An alarm with a sensor $S$ and an armed switch $E$ uses AND: $\text{Alarm}=S\cdot E$. With OR, either condition alone would trigger it.",
            "question": {
                "prompt": "On which input pair do AND and OR give different outputs?",
                "choices": [
                    {"id": "mixed", "text": "A = 0, B = 1 (or A = 1, B = 0)"},
                    {"id": "both-one", "text": "A = 1, B = 1"},
                    {"id": "both-zero", "text": "A = 0, B = 0"},
                ],
            },
            "outcomes": {
                "mixed": {
                    "feedback": "Exactly: mixed inputs are the rows where the two rules disagree.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-bubble",
                },
                "both-one": {
                    "feedback": r"Not quite: with both inputs 1, AND and OR both output 1.",
                    "remediation": r"Check $1\cdot1$ and $1+1$: both are 1 in Boolean algebra.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "and-or-both-high",
                    "nextNodeId": "t2-pair",
                    "reexplainNodeId": "t2-pair-focus",
                },
                "both-zero": {
                    "feedback": "Not quite: with both inputs 0, both gates output 0.",
                    "remediation": "Both rules require at least one high input to differ, so look at a mixed pair.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "and-or-both-low",
                    "nextNodeId": "t2-pair",
                    "reexplainNodeId": "t2-pair-focus",
                },
            },
            "keywords": ["AND", "OR", "truth table", "contrast"],
            "choiceExplanations": {
                "mixed": "Correct: AND gives 0, OR gives 1 on a mixed row.",
                "both-one": r"Not quite: $1\cdot1=1$ and $1+1=1$.",
                "both-zero": r"Not quite: $0\cdot0=0$ and $0+0=0$.",
            },
        },
        {
            "id": "t2-pair-focus",
            "kind": "reexplain",
            "conceptId": "and-or-contrast",
            "title": "Why the mixed row decides it",
            "explanation": "Ask each gate its own question. AND wants every input high; OR wants any input high. Only a mixture of high and low answers those questions differently.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One row, two answers",
                    "content": r"For $A=0$, $B=1$: $A\cdot B=0\cdot1=0$, while $A+B=0+1=1$.",
                },
            ],
            "example": r"For $A=1$, $B=0$: AND is still 0 and OR is still 1.",
            "question": {
                "prompt": "With A = 0 and B = 1, what do AND and OR output?",
                "choices": [
                    {"id": "zero-one", "text": "AND = 0, OR = 1"},
                    {"id": "one-zero", "text": "AND = 1, OR = 0"},
                    {"id": "both-zero", "text": "Both output 0"},
                ],
            },
            "outcomes": {
                "zero-one": {
                    "feedback": "Right: one high input is enough for OR but not for AND.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-bubble",
                },
                "one-zero": {
                    "feedback": "Careful: AND needs both inputs high, so it cannot be 1 here.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "and-or-both-high",
                    "nextNodeId": "t2-bubble",
                },
                "both-zero": {
                    "feedback": "Careful: OR gives 1 whenever any input is high.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "and-or-both-low",
                    "nextNodeId": "t2-bubble",
                },
            },
            "keywords": ["AND", "OR"],
            "choiceExplanations": {
                "zero-one": "Correct: AND = 0, OR = 1.",
                "one-zero": "Not quite: AND requires both inputs high.",
                "both-zero": "Not quite: OR needs only one high input.",
            },
        },
        {
            "id": "t2-bubble",
            "conceptId": "inverted-outputs",
            "title": "A bubble turns AND into NAND and OR into NOR",
            "explanation": r"Add an inverter to an AND gate and you get NAND, $(A\cdot B)'$. Add it to an OR gate and you get NOR, $(A+B)'$. The small circle drawn at the output is that inversion.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Where the output flips",
                    "content": r"NAND is 0 only when both inputs are 1. NOR is 1 only when both inputs are 0. Every other row is the opposite of its base gate.",
                },
                {
                    "kind": "why",
                    "title": "You can hold one in your hand",
                    "content": r'![A 74LS00 integrated circuit: a quad two-input NAND gate chip.](/media/csc215-74ls00-nand.jpg "A real 74LS00 chip: four two-input NAND gates in one package.")',
                },
            ],
            "example": r"A 7400-series chip contains four two-input NAND gates. Inverting the NAND output gives back an AND function.",
            "question": {
                "prompt": "A NAND gate outputs 0 exactly when…",
                "choices": [
                    {"id": "both-one", "text": "both inputs are 1"},
                    {"id": "any-zero", "text": "any input is 0"},
                    {"id": "both-zero", "text": "both inputs are 0"},
                ],
            },
            "outcomes": {
                "both-one": {
                    "feedback": "Right: AND would be 1 there, and the bubble flips it to 0.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-difference",
                },
                "any-zero": {
                    "feedback": r"Not quite: if any input is 0, AND is 0 and NAND is 1.",
                    "remediation": "Take the AND output and invert it; only the all-ones row flips from 1 to 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nand-row-confusion",
                    "nextNodeId": "t2-bubble",
                    "reexplainNodeId": "t2-bubble-focus",
                },
                "both-zero": {
                    "feedback": "Not quite: that row makes NAND output 1.",
                    "remediation": "NAND is the complement of AND, so it is 0 on AND's only 1-row.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nand-row-confusion",
                    "nextNodeId": "t2-bubble",
                    "reexplainNodeId": "t2-bubble-focus",
                },
            },
            "keywords": ["NAND", "NOR", "bubble", "inversion"],
            "choiceExplanations": {
                "both-one": "Correct: NAND = NOT(AND), so 1 becomes 0.",
                "any-zero": "Not quite: that row gives NAND = 1.",
                "both-zero": "Not quite: that row also gives NAND = 1.",
            },
        },
        {
            "id": "t2-bubble-focus",
            "kind": "reexplain",
            "conceptId": "inverted-outputs",
            "title": "Read the bubble as “then invert”",
            "explanation": "Work out the base gate's answer first, then flip it. The bubble does not change the inputs; it changes the output.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "NOR in one row",
                    "content": r"OR is 0 only when $A=B=0$, so NOR is 1 only on that row.",
                },
            ],
            "example": r"With $A=1$, $B=1$: OR = 1, so NOR = 0.",
            "question": {
                "prompt": "A NOR gate outputs 1 only when…",
                "choices": [
                    {"id": "both-zero", "text": "both inputs are 0"},
                    {"id": "both-one", "text": "both inputs are 1"},
                ],
            },
            "outcomes": {
                "both-zero": {
                    "feedback": "Right: OR's only 0-row becomes NOR's only 1-row.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-difference",
                },
                "both-one": {
                    "feedback": "Careful: OR is 1 there, so NOR is 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nand-row-confusion",
                    "nextNodeId": "t2-difference",
                },
            },
            "keywords": ["NOR"],
            "choiceExplanations": {
                "both-zero": "Correct: NOR inverts the all-zero row of OR.",
                "both-one": "Not quite: NOR is 0 on that row.",
            },
        },
        {
            "id": "t2-difference",
            "conceptId": "exclusive-gates",
            "title": "XOR asks whether the inputs differ",
            "explanation": r"XOR, $A\oplus B=A'B+AB'$, is 1 on the mixed rows and 0 when the inputs agree. XNOR flips that: it is a coincidence detector.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two ways to use it",
                    "content": "As a comparator, XOR outputs 0 when two bits are equal. As a selectable inverter, XOR with B = 0 passes A unchanged and with B = 1 flips it.",
                },
            ],
            "example": r"A one-bit equality detector is $(A\oplus B)'$, which is XNOR.",
            "question": {
                "prompt": "On which input rows does XNOR output 1?",
                "choices": [
                    {"id": "equal", "text": "00 and 11"},
                    {"id": "mixed", "text": "01 and 10"},
                    {"id": "only-one", "text": "only 11"},
                ],
            },
            "outcomes": {
                "equal": {
                    "feedback": "Right: XNOR is 1 when the inputs agree.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-reusable",
                },
                "mixed": {
                    "feedback": "Not quite: those are the rows where XOR, not XNOR, is 1.",
                    "remediation": "XNOR is the inverse of XOR; equality means both bits 0 or both 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "xor-xnor-swapped",
                    "nextNodeId": "t2-reusable",
                },
                "only-one": {
                    "feedback": "Not quite: 00 also makes the inputs agree.",
                    "remediation": "Agreement includes both 0 and both 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "xor-xnor-swapped",
                    "nextNodeId": "t2-reusable",
                },
            },
            "keywords": ["XOR", "XNOR", "comparator"],
            "choiceExplanations": {
                "equal": "Correct: XNOR detects agreement.",
                "mixed": "Not quite: that is XOR.",
                "only-one": "Not quite: 00 agrees too.",
            },
        },
        {
            "id": "t2-reusable",
            "conceptId": "universal-gates",
            "title": "One gate type can build all the others",
            "explanation": r"Tie the two inputs of a NAND together to get NOT. Put a NOT after a NAND to get AND. De Morgan's law turns inverted inputs into an OR. So NAND alone can build any Boolean function; NOR can too.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Three constructions",
                    "content": r"NOT: $(AA)'=A'$. AND: invert a NAND output. OR: $(A'B')'=A+B$ using NAND gates.",
                },
            ],
            "example": r"Given enough NAND gates you could build a processor: every Boolean expression reduces to these three operations.",
            "question": {
                "prompt": "Which single gate type can implement NOT, AND and OR on its own?",
                "choices": [
                    {"id": "nand", "text": "NAND"},
                    {"id": "and", "text": "AND"},
                    {"id": "xor", "text": "XOR"},
                ],
            },
            "outcomes": {
                "nand": {
                    "feedback": "Right: NAND is universal, and so is NOR.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "and": {
                    "feedback": "Not quite: AND alone cannot invert a signal.",
                    "remediation": "Universality requires NOT; NAND produces it by tying its inputs together.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "universality-confusion",
                    "nextNodeId": None,
                },
                "xor": {
                    "feedback": "Not quite: XOR alone cannot produce a plain AND or a constant 1.",
                    "remediation": "Check whether the gate can build NOT, AND and OR; NAND and NOR can.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "universality-confusion",
                    "nextNodeId": None,
                },
            },
            "keywords": ["NAND", "universality", "De Morgan"],
            "choiceExplanations": {
                "nand": "Correct: NAND can make NOT, AND and OR.",
                "and": "Not quite: AND cannot invert.",
                "xor": "Not quite: XOR is not universal.",
            },
        },
    ],
}

if __name__ == "__main__":
    out = payload("csc215-t2", FLOW, "assets/csc215-t2.notes.md")
    with open("csc215-t2.payload.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print("csc215-t2 OK:", out["total"], "chars |", len(out["notes"]), "notes |", len(FLOW["nodes"]), "nodes")
