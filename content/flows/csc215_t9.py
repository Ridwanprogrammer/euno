import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t9-simplify",
    "foundation": {
        "title": "Foundation: exam problems are translation problems",
        "explanation": "Most digital-logic exam questions move between representations: words become a truth table, a table becomes an expression, an expression becomes a circuit, and a number changes base or encoding. The reliable strategy is to state the convention, do the steps, and verify by converting back.",
        "sections": [
            {
                "kind": "formal",
                "title": "The universal routine",
                "content": "1. Write down the base, bit width and signed/unsigned convention. 2. Translate the words into the exact mathematical object. 3. Compute step by step. 4. Verify with an independent check (convert back, evaluate place values, test a row).",
            },
        ],
        "keywords": ["exam", "conversion", "simplification", "verification"],
    },
    "nodes": [
        {
            "id": "t9-simplify",
            "conceptId": "expression-simplification",
            "title": "Simplify before you draw",
            "explanation": "A Boolean expression should be reduced before a circuit is drawn. Combining terms that differ in one literal removes gates and reduces the chance of wiring mistakes.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Absorption in action",
                    "content": r"$A'C+A'B'C=A'C(1+B')=A'C$: the term $A'B'C$ is already covered when $A'C=1$.",
                },
            ],
            "example": r"$X=A'C+BC+A'B'C$ simplifies to $A'C+BC$.",
            "question": {
                "prompt": r"Simplify $X=A'C+BC+A'B'C$.",
                "choices": [
                    {"id": "two-terms", "text": r"$A'C+BC$"},
                    {"id": "b-prime", "text": r"$A'C+B'C$"},
                    {"id": "unchanged", "text": r"$A'C+BC+A'B'C$"},
                ],
            },
            "outcomes": {
                "two-terms": {
                    "feedback": r"Right: $A'B'C$ is absorbed by $A'C$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-convert",
                },
                "b-prime": {
                    "feedback": r"Not quite: $B$ is not negated in the second term; check which literal the absorbed term shares.",
                    "remediation": r"$A'B'C$ shares $A'$ and $C$ with $A'C$, so factor $A'C(1+B')$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "absorbs-wrong-term",
                    "nextNodeId": "t9-simplify",
                    "reexplainNodeId": "t9-simplify-reexplain",
                },
                "unchanged": {
                    "feedback": "Not quite: the third term is redundant, so the expression can be shorter.",
                    "remediation": r"Whenever one term's literals are a subset of another's, the larger term is absorbed: $A'C+A'B'C=A'C$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "misses-absorption",
                    "nextNodeId": "t9-simplify",
                    "reexplainNodeId": "t9-simplify-reexplain",
                },
            },
            "keywords": ["simplification", "absorption"],
            "choiceExplanations": {
                "two-terms": r"Correct: the third term is absorbed.",
                "b-prime": r"Not quite: no term has $B'$ with $C$.",
                "unchanged": "Not quite: the third term is redundant.",
            },
        },
        {
            "id": "t9-simplify-reexplain",
            "kind": "reexplain",
            "conceptId": "expression-simplification",
            "title": "Breaking it down: a term covered by a smaller one is redundant",
            "explanation": r"If every literal of term $T_1$ also appears in $T_2$, then whenever $T_1=1$ we already have $T_2=1$, so $T_1+T_2=T_2$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Compare literal sets",
                    "content": r"$A'B'C$ has literals $\{A',B',C\}$; $A'C$ has $\{A',C\}$. The second is contained in the first, so $A'C$ covers $A'B'C$.",
                },
            ],
            "example": r"$AB+ABC=AB$; $A'B'+A'B'C'=A'B'$.",
            "question": {
                "prompt": r"Simplify $AB+ABC$.",
                "choices": [
                    {"id": "ab", "text": r"$AB$"},
                    {"id": "abc", "text": r"$ABC$"},
                ],
            },
            "outcomes": {
                "ab": {
                    "feedback": r"Right: $AB(1+C)=AB$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-convert",
                },
                "abc": {
                    "feedback": "Careful: the longer term is covered by the shorter one, not the reverse.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "misses-absorption",
                    "nextNodeId": "t9-convert",
                },
            },
            "keywords": ["absorption"],
            "choiceExplanations": {
                "ab": r"Correct: $AB$.",
                "abc": "Not quite: $ABC$ is redundant.",
            },
        },
        {
            "id": "t9-convert",
            "conceptId": "base-conversion",
            "title": "Convert bases and read the remainders correctly",
            "explanation": "Repeated division gives digits from least to most significant, so the remainders are read upward. For binary to octal or hex, regroup in threes or fours.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Verify by converting back",
                    "content": r"$151_{10}$: $151/8=18$ r7, $18/8=2$ r2, $2/8=0$ r2, so $151_{10}=227_8$. Check: $2\cdot64+2\cdot8+7=151$.",
                },
            ],
            "example": r"$101100110_2$ groups as $101\ 100\ 110$ = $546_8$.",
            "question": {
                "prompt": r"Convert $151_{10}$ to octal.",
                "choices": [
                    {"id": "227", "text": r"$227_8$"},
                    {"id": "722", "text": r"$722_8$"},
                    {"id": "231", "text": r"$231_8$"},
                ],
            },
            "outcomes": {
                "227": {
                    "feedback": r"Right: $2\cdot64+2\cdot8+7=151$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-signed",
                },
                "722": {
                    "feedback": "Not quite: those are the correct digits in the wrong order. Remainders are read from the bottom of the division upward.",
                    "remediation": "Write the division ladder and read it upward, then check by evaluating place values.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "remainders-read-wrong-direction",
                    "nextNodeId": "t9-convert",
                    "reexplainNodeId": "t9-convert-reexplain",
                },
                "231": {
                    "feedback": r"Not quite: $2\cdot64+3\cdot8+1=153$. One division step was misrecorded.",
                    "remediation": r"Redo $151/8=18$ r7: the first remainder is 7, and it is the last octal digit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "division-arithmetic-slip",
                    "nextNodeId": "t9-convert",
                    "reexplainNodeId": "t9-convert-reexplain",
                },
            },
            "keywords": ["octal", "conversion", "remainder"],
            "choiceExplanations": {
                "227": r"Correct: $128+16+7=151$.",
                "722": "Not quite: the digits are reversed.",
                "231": r"Not quite: that equals 153.",
            },
        },
        {
            "id": "t9-convert-reexplain",
            "kind": "reexplain",
            "conceptId": "base-conversion",
            "title": "Breaking it down: the first remainder is the last digit",
            "explanation": "Division by the base removes the least significant digit first, so the first remainder is the units digit. Reading upward recovers the digits in their correct order.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "A small ladder",
                    "content": r"$13_{10}$: $13/2=6$ r1, $6/2=3$ r0, $3/2=1$ r1, $1/2=0$ r1. Upward: $1101_2=13$.",
                },
            ],
            "example": r"$100_{10}$: $100/8=12$ r4, $12/8=1$ r4, $1/8=0$ r1 → $144_8$ ($64+32+4=100$).",
            "question": {
                "prompt": r"Convert $13_{10}$ to binary.",
                "choices": [
                    {"id": "1101", "text": r"$1101_2$"},
                    {"id": "1011", "text": r"$1011_2$"},
                ],
            },
            "outcomes": {
                "1101": {
                    "feedback": "Right: read the remainders upward.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-signed",
                },
                "1011": {
                    "feedback": r"Not quite: that is $11$. The remainders were read in the wrong direction.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "remainders-read-wrong-direction",
                    "nextNodeId": "t9-signed",
                },
            },
            "keywords": ["binary", "remainder"],
            "choiceExplanations": {
                "1101": r"Correct: $8+4+1=13$.",
                "1011": r"Not quite: $8+2+1=11$.",
            },
        },
        {
            "id": "t9-signed",
            "conceptId": "signed-interpretation",
            "title": "State the signed convention before interpreting bits",
            "explanation": r"In $n$-bit two's complement the leading bit has weight $-2^{n-1}$. The same pattern means a different number as unsigned or as sign-magnitude.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Read a 7-bit pattern",
                    "content": r"`1001010`: two's complement $=-64+8+2=-54$; unsigned $=64+8+2=74$; sign-magnitude $=-(8+2)=-10$.",
                },
            ],
            "example": r"To negate in two's complement: invert all bits and add 1, keeping the width.",
            "question": {
                "prompt": "What is `1001010` as a 7-bit two's-complement number?",
                "choices": [
                    {"id": "minus54", "text": r"$-54$"},
                    {"id": "seventy-four", "text": r"$74$"},
                    {"id": "minus10", "text": r"$-10$"},
                ],
            },
            "outcomes": {
                "minus54": {
                    "feedback": r"Right: $-64+8+2=-54$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-bcd",
                },
                "seventy-four": {
                    "feedback": "Not quite: that is the unsigned reading; the leading 1 must count as $-64$.",
                    "remediation": r"Give the most significant bit the negative weight $-2^{n-1}$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-sign-bit",
                    "nextNodeId": "t9-signed",
                    "reexplainNodeId": "t9-signed-reexplain",
                },
                "minus10": {
                    "feedback": "Not quite: that is the sign-magnitude reading (sign 1, magnitude 10).",
                    "remediation": r"Two's complement does not split sign and magnitude: $-64+8+2=-54$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "uses-sign-magnitude",
                    "nextNodeId": "t9-signed",
                    "reexplainNodeId": "t9-signed-reexplain",
                },
            },
            "keywords": ["two's complement", "unsigned", "sign-magnitude"],
            "choiceExplanations": {
                "minus54": r"Correct: $-64+8+2=-54$.",
                "seventy-four": "Not quite: that ignores the sign weight.",
                "minus10": "Not quite: that is sign-magnitude.",
            },
        },
        {
            "id": "t9-signed-reexplain",
            "kind": "reexplain",
            "conceptId": "signed-interpretation",
            "title": "Breaking it down: the leading bit can be negative",
            "explanation": r"Write the weights for 7 bits: $-64,32,16,8,4,2,1$. Add only the weights under a 1.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One row",
                    "content": r"`1001010` → $-64+0+0+8+0+2+0=-54$.",
                },
            ],
            "example": r"`1111111` $=-64+63=-1$, the largest negative value in magnitude.",
            "question": {
                "prompt": r"What is `1000` as 4-bit two's complement?",
                "choices": [
                    {"id": "minus8", "text": r"$-8$"},
                    {"id": "eight", "text": r"$8$"},
                ],
            },
            "outcomes": {
                "minus8": {
                    "feedback": r"Right: $-8+0=-8$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-bcd",
                },
                "eight": {
                    "feedback": r"Careful: the leading 1 has weight $-8$, not $+8$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-sign-bit",
                    "nextNodeId": "t9-bcd",
                },
            },
            "keywords": ["two's complement"],
            "choiceExplanations": {
                "minus8": r"Correct: $-8$.",
                "eight": "Not quite: the sign bit is negative.",
            },
        },
        {
            "id": "t9-bcd",
            "conceptId": "bcd-arithmetic",
            "title": "Correct BCD sums group by group",
            "explanation": "In BCD each decimal digit occupies four bits. Add each group as binary; if the group exceeds 9, add 6 (0110) to skip the six invalid patterns and carry into the next group.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Work 45 + 38",
                    "content": "Units: `0101` + `1000` = `1101` (13). Add `0110`: `1101`+`0110` = `1 0011`: digit 3, carry 1. Tens: `0100`+`0011`+1 = `1000` (8). Result: `1000 0011` = 83.",
                },
            ],
            "example": "59 in BCD is `0101 1001`, while ordinary binary 59 is `111011`.",
            "question": {
                "prompt": "What is the BCD result of 45 + 38?",
                "choices": [
                    {"id": "correct", "text": "`1000 0011` (83)"},
                    {"id": "no-correction", "text": "`1000 1101`"},
                    {"id": "wrong-direction", "text": "`0111 0011`"},
                ],
            },
            "outcomes": {
                "correct": {
                    "feedback": "Right: the units group was corrected by adding 6 and carrying.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "no-correction": {
                    "feedback": "Not quite: `1101` is not a valid BCD digit; add 6 to correct it.",
                    "remediation": "Whenever a BCD group is greater than 9, add `0110` and carry.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bcd-no-correction",
                    "nextNodeId": "t9-bcd",
                    "reexplainNodeId": "t9-bcd-reexplain",
                },
                "wrong-direction": {
                    "feedback": "Not quite: subtracting 6 gives the wrong digit; the correction for an over-9 group is adding 6.",
                    "remediation": "The six invalid codes are 10–15, which sit 6 above the correct digits 0–5 in the next decade, so add 6.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bcd-wrong-correction",
                    "nextNodeId": "t9-bcd",
                    "reexplainNodeId": "t9-bcd-reexplain",
                },
            },
            "keywords": ["BCD", "correction", "carry"],
            "choiceExplanations": {
                "correct": "Correct: 83 in BCD.",
                "no-correction": "Not quite: the units digit is invalid without correction.",
                "wrong-direction": "Not quite: the correction is +6, not -6.",
            },
        },
        {
            "id": "t9-bcd-reexplain",
            "kind": "reexplain",
            "conceptId": "bcd-arithmetic",
            "title": "Breaking it down: skip the six invalid codes",
            "explanation": "After 9, the BCD patterns `1010`–`1111` are unused. Adding 6 jumps over exactly those six patterns and produces the correct decimal digit plus a carry.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Why 6?",
                    "content": "From 10 to 15 there are six codes; adding 6 moves 10→16, which is `1 0000`: digit 0 and carry 1.",
                },
            ],
            "example": "`1001` + `0001` = `1010` (invalid) → add `0110` gives `1 0000`: digit 0, carry 1, i.e. 9 + 1 = 10.",
            "question": {
                "prompt": "A BCD group sums to `1111`. What do you do?",
                "choices": [
                    {"id": "add6", "text": "Add 6 and carry."},
                    {"id": "keep", "text": "Keep `1111` as the digit."},
                ],
            },
            "outcomes": {
                "add6": {
                    "feedback": "Right: `1111`+`0110` = `1 0101`: digit 5, carry 1.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "keep": {
                    "feedback": "Careful: `1111` is not a valid BCD digit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bcd-no-correction",
                    "nextNodeId": None,
                },
            },
            "keywords": ["BCD"],
            "choiceExplanations": {
                "add6": "Correct: correct and carry.",
                "keep": "Not quite: 15 is not a decimal digit.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t9.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t9", **enc}, f, ensure_ascii=False)
    print("csc215-t9 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
