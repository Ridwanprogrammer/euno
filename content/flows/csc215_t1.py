import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t1-place-value",
    "foundation": {
        "title": "Foundation: every digit has a place value",
        "explanation": "A number is not its digits; the base gives each position its weight. Once you can read a number by its place values, every conversion becomes bookkeeping rather than guesswork.",
        "sections": [
            {
                "kind": "formal",
                "title": "Read a number from its positions",
                "content": r"In base $b$, $(d_nd_{n-1}\ldots d_0)_b=d_nb^n+d_{n-1}b^{n-1}+\cdots+d_0b^0$. The subscript names the base: binary is base 2, octal base 8, decimal base 10, hexadecimal base 16.",
            },
            {
                "kind": "notation",
                "title": "The names you will reuse",
                "content": r"A binary digit is a **bit**; a group of eight bits is a **byte**. Hexadecimal needs sixteen symbols, so it uses $0$–$9$ and $A$–$F$ for ten through fifteen.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "One value, four spellings",
            "items": [
                {"label": "Decimal", "content": r"$13_{10}$"},
                {"label": "Binary", "content": r"$1101_2$"},
                {"label": "Octal", "content": r"$15_8$"},
                {"label": "Hexadecimal", "content": r"$D_{16}$"},
            ],
        },
        "keywords": ["number system", "base", "radix", "bit", "byte", "place value"],
    },
    "nodes": [
        {
            "id": "t1-place-value",
            "conceptId": "place-value",
            "title": "The same value, written in different bases",
            "explanation": "The base tells you what each position is worth. In binary each place is a power of 2, so a bit pattern is a sum of powers of two.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Add the place values",
                    "content": r"For $(d_nd_{n-1}\ldots d_0)_b$ the value is $\sum d_ib^i$. For $1101_2$: $1\cdot8+1\cdot4+0\cdot2+1\cdot1=13$.",
                },
                {
                    "kind": "why",
                    "title": "Why binary at all?",
                    "content": "A digital circuit has two stable states, so 0 and 1 are a natural representation. Other bases are shorthand for the same bits: one hexadecimal digit is exactly four bits.",
                },
            ],
            "example": r"$2B6_{16}=2\cdot256+11\cdot16+6=694_{10}$. In bits: $0010\ 1011\ 0110$.",
            "question": {
                "prompt": r"What is $1101_2$ in decimal?",
                "choices": [
                    {"id": "thirteen", "text": r"$13$"},
                    {"id": "eleven", "text": r"$11$"},
                    {"id": "fourteen", "text": r"$14$"},
                ],
            },
            "outcomes": {
                "thirteen": {
                    "feedback": r"Exactly: $8+4+0+1=13$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-decimal-to-binary",
                },
                "eleven": {
                    "feedback": r"Not quite: that is $8+2+1$, which reads the digits as $1011$. The third digit here is 0, so the 2's place contributes nothing.",
                    "remediation": "Write the weights 8, 4, 2, 1 above the digits 1, 1, 0, 1, then add only the weights under a 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-place-weights",
                    "nextNodeId": "t1-place-value",
                    "reexplainNodeId": "t1-place-value-reexplain",
                },
                "fourteen": {
                    "feedback": r"Not quite: $8+4+2=14$ would be $1110_2$. The last digit is 1 and the third is 0.",
                    "remediation": "Line each digit up with its weight, 8 4 2 1, and multiply before adding.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adds-wrong-weight",
                    "nextNodeId": "t1-place-value",
                    "reexplainNodeId": "t1-place-value-reexplain",
                },
            },
            "keywords": ["binary", "base", "place value", "bit"],
            "choiceExplanations": {
                "thirteen": r"Correct: $1101_2=1\cdot8+1\cdot4+0\cdot2+1\cdot1=13$.",
                "eleven": r"Not quite. $11_{10}$ is $1011_2$; with digits $1101$ the 2's place is 0, giving $8+4+1=13$.",
                "fourteen": r"Not quite. $14_{10}$ is $1110_2$; here the last bit is 1 and the third bit is 0, so $8+4+1=13$.",
            },
        },
        {
            "id": "t1-place-value-reexplain",
            "kind": "reexplain",
            "conceptId": "place-value",
            "title": "Breaking it down: each position has its own weight",
            "explanation": "Write the weights above the digits before doing anything else: 8, 4, 2, 1. Then multiply each digit by the weight below it and add only the products that are non-zero.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Weights from the right",
                    "content": r"The rightmost weight is always $2^0=1$; moving left doubles it. For four bits the weights are $8,4,2,1$.",
                },
            ],
            "example": r"$1101_2$: $(1\times8)+(1\times4)+(0\times2)+(1\times1)=8+4+0+1=13$.",
            "question": {
                "prompt": r"What is $1010_2$ in decimal?",
                "choices": [
                    {"id": "ten", "text": r"$10$"},
                    {"id": "eight", "text": r"$8$"},
                    {"id": "five", "text": r"$5$"},
                ],
            },
            "outcomes": {
                "ten": {
                    "feedback": r"Right: $8+2=10$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-decimal-to-binary",
                },
                "eight": {
                    "feedback": r"Careful: $8$ is only the leftmost weight. The second 1 sits in the 2's place, so add it too.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-place-weights",
                    "nextNodeId": "t1-decimal-to-binary",
                },
                "five": {
                    "feedback": r"Careful: weights are powers of 2, not the digit values. $1010_2=8+0+2+0=10$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adds-wrong-weight",
                    "nextNodeId": "t1-decimal-to-binary",
                },
            },
            "keywords": ["binary", "place value"],
            "choiceExplanations": {
                "ten": r"Correct: $1\cdot8+0\cdot4+1\cdot2+0\cdot1=10$.",
                "eight": r"Not quite: you counted only the 8's place and ignored the 2's place.",
                "five": r"Not quite: the weights are 8, 4, 2, 1, not the digits themselves.",
            },
        },
        {
            "id": "t1-decimal-to-binary",
            "conceptId": "base-conversion",
            "title": "Convert by dividing whole numbers and multiplying fractions",
            "explanation": "Repeated division peels off the least significant bit first; repeated multiplication peels off fractional bits starting just after the point.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Whole numbers: divide and read upward",
                    "content": r"Divide by 2, record the remainder, and continue with the quotient. The remainders read bottom to top are the bits.",
                },
                {
                    "kind": "formal",
                    "title": "Fractions: multiply and read downward",
                    "content": "Multiply the fraction by 2; the whole part is the next bit. Repeat with the remaining fraction until it is 0 or you have enough precision.",
                },
            ],
            "example": r"$73_{10}$: $73\to36$ r1, $36\to18$ r0, $18\to9$ r0, $9\to4$ r1, $4\to2$ r0, $2\to1$ r0, $1\to0$ r1, giving $1001001_2$. Check: $64+8+1=73$.",
            "question": {
                "prompt": r"Which is $41_{10}$ in binary?",
                "choices": [
                    {"id": "101001", "text": r"$101001_2$"},
                    {"id": "100101", "text": r"$100101_2$"},
                    {"id": "101000", "text": r"$101000_2$"},
                ],
            },
            "outcomes": {
                "101001": {
                    "feedback": r"Correct: $41=32+8+1$, and the division remainders read upward give $101001$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-grouping",
                },
                "100101": {
                    "feedback": r"Not quite: that is $37$. It is the remainder sequence read in the wrong direction.",
                    "remediation": "The first remainder is the least significant bit. Read the column from the bottom of the division to the top.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "remainders-read-wrong-direction",
                    "nextNodeId": "t1-decimal-to-binary",
                    "reexplainNodeId": "t1-conversion-reexplain",
                },
                "101000": {
                    "feedback": r"Not quite: that is $40$. One bit was lost; continue dividing until the quotient reaches 0.",
                    "remediation": r"$41\to20$ r1, $20\to10$ r0, $10\to5$ r0, $5\to2$ r1, $2\to1$ r0, $1\to0$ r1. Every remainder, including the last, is a bit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "last-remainder-dropped",
                    "nextNodeId": "t1-decimal-to-binary",
                    "reexplainNodeId": "t1-conversion-reexplain",
                },
            },
            "keywords": ["conversion", "remainder", "binary", "fraction"],
            "choiceExplanations": {
                "101001": r"Correct: $32+8+1=41$.",
                "100101": r"Not quite: $32+4+1=37$. The remainders were read in the wrong direction.",
                "101000": r"Not quite: $32+8=40$. A remainder was dropped before the quotient reached 0.",
            },
        },
        {
            "id": "t1-conversion-reexplain",
            "kind": "reexplain",
            "conceptId": "base-conversion",
            "title": "Breaking it down: the first remainder is the last bit",
            "explanation": r"Division by 2 always produces the least significant bit first, because it records whether the number is odd. The final quotient is 0, and the last remainder is the most significant bit.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Read the ladder upward",
                    "content": r"$41/2=20$ r1 (bit 0), $20/2=10$ r0, $10/2=5$ r0, $5/2=2$ r1, $2/2=1$ r0, $1/2=0$ r1. Upward: $101001$.",
                },
            ],
            "example": r"$6_{10}$: $6/2=3$ r0, $3/2=1$ r1, $1/2=0$ r1. Upward: $110$.",
            "question": {
                "prompt": r"Converting $6_{10}$ by division gives remainders 0, then 1, then 1. What is $6$ in binary?",
                "choices": [
                    {"id": "110", "text": r"$110_2$"},
                    {"id": "011", "text": r"$011_2$"},
                ],
            },
            "outcomes": {
                "110": {
                    "feedback": r"Right: read the ladder upward, $110_2=4+2=6$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-grouping",
                },
                "011": {
                    "feedback": r"Careful: $011$ reads the remainders in the order they were produced. The first remainder is the least significant bit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "remainders-read-wrong-direction",
                    "nextNodeId": "t1-grouping",
                },
            },
            "keywords": ["conversion", "remainder"],
            "choiceExplanations": {
                "110": r"Correct: reading 0, 1, 1 bottom-to-top gives $110_2=6$.",
                "011": r"Not quite: $011_2=3$. The first remainder is the 1's bit, so read from the bottom.",
            },
        },
        {
            "id": "t1-grouping",
            "conceptId": "binary-grouping",
            "title": "Group bits to switch bases quickly",
            "explanation": r"Because $8=2^3$ and $16=2^4$, three bits convert directly to one octal digit and four bits to one hexadecimal digit.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Group from the binary point",
                    "content": "Starting at the binary point, group in threes for octal and fours for hex, moving left for the whole part and right for the fraction. Pad the outermost group with zeros.",
                },
            ],
            "example": r"$1010100101_2$: $001\ 010\ 100\ 101$ gives $1245_8$; $0010\ 1010\ 0101$ gives $2A5_{16}$.",
            "question": {
                "prompt": r"What is $11010101_2$ in hexadecimal?",
                "choices": [
                    {"id": "d5", "text": r"$D5_{16}$"},
                    {"id": "b5", "text": r"$B5_{16}$"},
                    {"id": "octal", "text": r"$325_{16}$ (the octal digits written in hex)"},
                ],
            },
            "outcomes": {
                "d5": {
                    "feedback": r"Correct: $1101\ 0101$ is $D5_{16}$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-signed",
                },
                "b5": {
                    "feedback": r"Not quite: you grouped from the left as $1011\ 0101$. Grouping must start at the right.",
                    "remediation": r"Pad on the left, never on the right: $11010101$ becomes $1101\ 0101$, not $1011\ 0101$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "groups-from-wrong-side",
                    "nextNodeId": "t1-grouping",
                    "reexplainNodeId": "t1-grouping-reexplain",
                },
                "octal": {
                    "feedback": r"Not quite: $325$ is the octal reading ($011\ 010\ 101$). Hex needs groups of four.",
                    "remediation": r"Octal groups are three bits; hexadecimal groups are four. Regroup as $1101\ 0101$ before converting.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-octal-hex",
                    "nextNodeId": "t1-grouping",
                    "reexplainNodeId": "t1-grouping-reexplain",
                },
            },
            "keywords": ["octal", "hexadecimal", "grouping"],
            "choiceExplanations": {
                "d5": r"Correct: $1101_2=D_{16}$ and $0101_2=5_{16}$.",
                "b5": r"Not quite: $B5_{16}=1011\ 0101_2$, which regroups the bits from the wrong end.",
                "octal": r"Not quite: $325$ comes from grouping in threes ($011\ 010\ 101$), which is octal, not hexadecimal.",
            },
        },
        {
            "id": "t1-grouping-reexplain",
            "kind": "reexplain",
            "conceptId": "binary-grouping",
            "title": "Breaking it down: start grouping at the right end",
            "explanation": "The rightmost bit is the 1's place, and each hex digit covers exactly four places. So the groups of four must be counted from the right; any leftover bits at the left are padded with zeros.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Pad on the left",
                    "content": r"$101101_2$: from the right, $10\ 1101$. Pad the left group: $0010\ 1101=2D_{16}$.",
                },
            ],
            "example": r"$11010101_2$: $1101\ 0101=D5_{16}$. Check: $D=13$, $5=5$, and $13\cdot16+5=213$, which equals $128+64+16+4+1$.",
            "question": {
                "prompt": r"Group $101101_2$ into fours for hexadecimal. Which grouping is right?",
                "choices": [
                    {"id": "right", "text": r"$0010\ 1101$"},
                    {"id": "left", "text": r"$1011\ 01$"},
                ],
            },
            "outcomes": {
                "right": {
                    "feedback": r"Right: $2D_{16}$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-signed",
                },
                "left": {
                    "feedback": "Careful: that grouping starts at the left. Start at the rightmost bit and pad the leftover on the left.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "groups-from-wrong-side",
                    "nextNodeId": "t1-signed",
                },
            },
            "keywords": ["hexadecimal", "grouping"],
            "choiceExplanations": {
                "right": r"Correct: $0010_2=2$ and $1101_2=D$, so $2D_{16}$.",
                "left": r"Not quite: $1011\ 01$ is not a valid grouping; the rightmost group must have four bits.",
            },
        },
        {
            "id": "t1-signed",
            "conceptId": "signed-representation",
            "title": "A bit pattern alone does not say whether it is negative",
            "explanation": "The same bits can mean different numbers depending on the representation and the width. Two's complement gives the leftmost bit a negative weight.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two's complement",
                    "content": r"For $n$ bits the value is $-2^{n-1}d_{n-1}+\sum_{i<n-1}d_i2^i$. To negate a pattern, invert every bit and add 1, keeping the same width.",
                },
                {
                    "kind": "why",
                    "title": "Width matters",
                    "content": r"A 5-bit signed value ranges from $-16$ to $15$; $+26$ does not fit. Always pad to the chosen width before taking a complement.",
                },
            ],
            "example": r"`11010` is 26 read as unsigned, but $-6$ in 5-bit two's complement: $-16+8+2=-6$.",
            "question": {
                "prompt": r"In 4-bit two's complement, what does `1011` represent?",
                "choices": [
                    {"id": "minus5", "text": r"$-5$"},
                    {"id": "eleven", "text": r"$11$"},
                    {"id": "minus3", "text": r"$-3$"},
                ],
            },
            "outcomes": {
                "minus5": {
                    "feedback": r"Correct: $-8+2+1=-5$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-bcd",
                },
                "eleven": {
                    "feedback": r"Not quite: that is the unsigned reading, $8+2+1=11$. In two's complement the leading 1 has weight $-8$.",
                    "remediation": "Give the leftmost bit weight $-2^{n-1}$ instead of $+2^{n-1}$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-sign-bit",
                    "nextNodeId": "t1-signed",
                    "reexplainNodeId": "t1-signed-reexplain",
                },
                "minus3": {
                    "feedback": r"Not quite: $-3$ treats the pattern as sign-magnitude (sign 1, magnitude 3). Two's complement does not separate sign and magnitude.",
                    "remediation": r"In two's complement, read `1011` as $-8+2+1=-5$; the remaining bits are added to the negative weight, not interpreted as a magnitude.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "uses-sign-magnitude",
                    "nextNodeId": "t1-signed",
                    "reexplainNodeId": "t1-signed-reexplain",
                },
            },
            "keywords": ["two's complement", "signed", "sign-magnitude", "most significant bit"],
            "choiceExplanations": {
                "minus5": r"Correct: the leading bit is $-8$, then $+2+1$: $-5$.",
                "eleven": r"Not quite: $11$ is the unsigned reading; the leading bit is negative in two's complement.",
                "minus3": r"Not quite: $-3$ is the sign-magnitude reading (sign 1, magnitude 3); two's complement gives $-5$.",
            },
        },
        {
            "id": "t1-signed-reexplain",
            "kind": "reexplain",
            "conceptId": "signed-representation",
            "title": "Breaking it down: the leading bit counts as negative",
            "explanation": r"Instead of a separate sign bit, two's complement gives the leftmost bit a negative weight. For four bits the weights are $-8,4,2,1$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Weights for four signed bits",
                    "content": r"$-8+4+2+1$. So `1011` is $-8+0+2+1=-5$, while `0111` is $0+4+2+1=7$.",
                },
            ],
            "example": r"Negate $-5$: invert `1011` to `0100`, add 1 to get `0101` $=+5$.",
            "question": {
                "prompt": r"What is `1110` in 4-bit two's complement?",
                "choices": [
                    {"id": "minus2", "text": r"$-2$"},
                    {"id": "fourteen", "text": r"$14$"},
                    {"id": "minus6", "text": r"$-6$"},
                ],
            },
            "outcomes": {
                "minus2": {
                    "feedback": r"Right: $-8+4+2=-2$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-bcd",
                },
                "fourteen": {
                    "feedback": r"Careful: that is the unsigned value. The leading 1 means $-8$, not $+8$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-sign-bit",
                    "nextNodeId": "t1-bcd",
                },
                "minus6": {
                    "feedback": r"Careful: $-6$ is the sign-magnitude reading. Use the weights $-8,4,2,1$: $-8+4+2=-2$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "uses-sign-magnitude",
                    "nextNodeId": "t1-bcd",
                },
            },
            "keywords": ["two's complement", "signed"],
            "choiceExplanations": {
                "minus2": r"Correct: $-8+4+2=-2$.",
                "fourteen": r"Not quite: $14$ ignores the negative weight of the leading bit.",
                "minus6": r"Not quite: that is sign-magnitude; two's complement gives $-2$.",
            },
        },
        {
            "id": "t1-bcd",
            "conceptId": "bcd",
            "title": "BCD stores decimal digits, not the binary value",
            "explanation": "Binary-coded decimal encodes each decimal digit in its own four bits, so a two-digit number takes eight bits. It suits displays and exact decimal input, not compact arithmetic.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Digits and correction",
                    "content": "A BCD digit is `0000`–`1001`; patterns `1010`–`1111` are invalid. When adding digit groups, if a group exceeds 9, add `0110` (6) to correct it and carry to the next group.",
                },
            ],
            "example": r"$59$ is `0101 1001` in BCD but $111011_2$ in binary. For $45+38$: units $0101+1000=1101$ (13), add 6 to get `1 0011` (digit 3, carry 1); tens $0100+0011+1=1000$ (8), giving 83.",
            "question": {
                "prompt": "Which four-bit group is not a valid BCD digit?",
                "choices": [
                    {"id": "1010", "text": "`1010`"},
                    {"id": "1001", "text": "`1001`"},
                    {"id": "0111", "text": "`0111`"},
                ],
            },
            "outcomes": {
                "1010": {
                    "feedback": "Correct: `1010` is 10, which is not a decimal digit; valid BCD groups stop at `1001` (9).",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "1001": {
                    "feedback": "Careful: `1001` is 9, a valid decimal digit.",
                    "remediation": "Valid BCD groups are the binary forms of 0 through 9: `0000` to `1001`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bcd-invalid-range",
                    "nextNodeId": None,
                },
                "0111": {
                    "feedback": "Careful: `0111` is 7, a valid decimal digit.",
                    "remediation": "Valid BCD groups are the binary forms of 0 through 9: `0000` to `1001`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bcd-invalid-range",
                    "nextNodeId": None,
                },
            },
            "keywords": ["BCD", "decimal", "nibble"],
            "choiceExplanations": {
                "1010": "Correct: `1010` equals 10, outside 0–9, so it is not a BCD digit.",
                "1001": "`1001` equals 9, a valid BCD digit.",
                "0111": "`0111` equals 7, a valid BCD digit.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t1.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t1", **enc}, f, ensure_ascii=False)
    print("csc215-t1 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
