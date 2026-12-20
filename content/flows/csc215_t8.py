import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t8-minterm-maxterm",
    "foundation": {
        "title": "Foundation: every function has two standard spellings",
        "explanation": "A Boolean function can be written as a sum of minterms or as a product of maxterms. These canonical forms are unique, which makes them useful for comparing functions, converting between forms, and feeding a K-map or a gate array.",
        "sections": [
            {
                "kind": "formal",
                "title": "Minterm, maxterm",
                "content": r"For $n$ variables, a **minterm** $m_i$ is an AND term containing every variable once, built from row $i$ (variable uncomplemented when its bit is 1). A **maxterm** $M_i$ is an OR term containing every variable once, with the opposite convention (variable complemented when its bit is 1).",
            },
            {
                "kind": "notation",
                "title": "Sigma and Pi",
                "content": r"$F=\Sigma m(\ldots)$ lists the rows where $F=1$; $F=\Pi M(\ldots)$ lists the rows where $F=0$.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Two canonical forms",
            "items": [
                {"label": "SOP", "content": "Sum of minterms: OR of AND terms"},
                {"label": "POS", "content": "Product of maxterms: AND of OR terms"},
            ],
        },
        "keywords": ["canonical form", "minterm", "maxterm", "sum of products", "product of sums"],
    },
    "nodes": [
        {
            "id": "t8-minterm-maxterm",
            "conceptId": "minterm-maxterm",
            "title": "A minterm pins one row; a maxterm excludes one row",
            "explanation": r"For row $i$, the minterm is 1 only on that row, while the maxterm is 0 only on that row. They are complements of each other: $M_i=(m_i)'$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The rule",
                    "content": r"Write row $i$ in binary. For $m_i$: bit 1 → variable, bit 0 → complement. For $M_i$: bit 1 → complement, bit 0 → variable.",
                },
            ],
            "example": r"For $A=1,B=0,C=1$ ($i=5$): $m_5=AB'C$ and $M_5=A'+B+C'$.",
            "question": {
                "prompt": r"For the row $A=1$, $B=0$ (two variables), which is the minterm?",
                "choices": [
                    {"id": "ab-prime", "text": r"$AB'$"},
                    {"id": "a-prime-b", "text": r"$A'B$"},
                    {"id": "or", "text": r"$A+B'$"},
                ],
            },
            "outcomes": {
                "ab-prime": {
                    "feedback": r"Right: 1 gives $A$, 0 gives $B'$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-canonical-sop",
                },
                "a-prime-b": {
                    "feedback": r"Not quite: that minterm is 1 when $A=0$, $B=1$, the opposite row.",
                    "remediation": r"A minterm matches the row: $A=1$ contributes $A$, not $A'$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "minterm-complement-reversed",
                    "nextNodeId": "t8-minterm-maxterm",
                    "reexplainNodeId": "t8-minterm-maxterm-reexplain",
                },
                "or": {
                    "feedback": r"Not quite: $A+B'$ is a maxterm-style OR, and it is 0 on that row rather than 1.",
                    "remediation": r"Minterms are AND terms that are 1 exactly on their row; maxterms are OR terms that are 0 exactly on their row.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "minterm-maxterm-swapped",
                    "nextNodeId": "t8-minterm-maxterm",
                    "reexplainNodeId": "t8-minterm-maxterm-reexplain",
                },
            },
            "keywords": ["minterm", "maxterm", "index"],
            "choiceExplanations": {
                "ab-prime": r"Correct: $A=1\to A$, $B=0\to B'$.",
                "a-prime-b": r"Not quite: that is the row $A=0,B=1$.",
                "or": r"Not quite: that is the maxterm shape, not the minterm.",
            },
        },
        {
            "id": "t8-minterm-maxterm-reexplain",
            "kind": "reexplain",
            "conceptId": "minterm-maxterm",
            "title": "Breaking it down: match the row for m, oppose it for M",
            "explanation": "A minterm must equal 1 on its row, so a variable that is 1 appears uncomplemented, and a variable that is 0 appears complemented. A maxterm must equal 0 on its row, so the pattern flips.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Check by substituting",
                    "content": r"Check by substituting the row: a minterm is 1 there, a maxterm is 0 there. For $A=1$, $B=0$: the minterm $AB'$ gives $1\cdot1=1$, and the maxterm $A'+B$ gives $0+0=0$.",
                },
            ],
            "example": r"Row $A=0,B=1$: $m=A'B$, $M=A+B'$.",
            "question": {
                "prompt": r"Row $A=1$, $B=1$: which is the minterm?",
                "choices": [
                    {"id": "ab", "text": r"$AB$"},
                    {"id": "a-prime-b-prime", "text": r"$A'B'$"},
                ],
            },
            "outcomes": {
                "ab": {
                    "feedback": r"Right: both variables are 1, so both appear plain.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-canonical-sop",
                },
                "a-prime-b-prime": {
                    "feedback": r"Careful: $A'B'$ is 1 only when both are 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "minterm-complement-reversed",
                    "nextNodeId": "t8-canonical-sop",
                },
            },
            "keywords": ["minterm"],
            "choiceExplanations": {
                "ab": r"Correct: $AB$.",
                "a-prime-b-prime": r"Not quite: that is row 00.",
            },
        },
        {
            "id": "t8-canonical-sop",
            "conceptId": "canonical-sop",
            "title": "Canonical SOP is the sum of the 1-rows",
            "explanation": r"Each row where $F=1$ contributes its minterm, and OR-ing them gives a function equal to $F$ everywhere: it is 1 on exactly those rows.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Build it",
                    "content": r"$F=\Sigma m(i_1,i_2,\ldots)$ means $F=m_{i_1}+m_{i_2}+\cdots$. A term may be missing variables before you expand it, but each minterm has them all.",
                },
            ],
            "example": r"$F=AB'$ on three variables is 1 on rows 100 and 101, so $F=\Sigma m(4,5)=AB'C'+AB'C$.",
            "question": {
                "prompt": r"$F=AB'$ for three variables $A,B,C$ is which sum of minterms?",
                "choices": [
                    {"id": "m45", "text": r"$\Sigma m(4,5)$"},
                    {"id": "m56", "text": r"$\Sigma m(5,6)$"},
                    {"id": "m01", "text": r"$\Sigma m(0,1)$"},
                ],
            },
            "outcomes": {
                "m45": {
                    "feedback": r"Right: rows 100 and 101 both have $A=1$, $B=0$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-pos-conversion",
                },
                "m56": {
                    "feedback": r"Not quite: row 110 has $B=1$, so $AB'$ is 0 there.",
                    "remediation": r"Find the rows where $A=1$ and $B=0$; $C$ is free, so there are two of them.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sop-row-selection",
                    "nextNodeId": "t8-canonical-sop",
                    "reexplainNodeId": "t8-canonical-sop-reexplain",
                },
                "m01": {
                    "feedback": r"Not quite: those rows have $A=0$, where $AB'$ is 0.",
                    "remediation": r"Each minterm index is the binary row where it is 1. For $AB'$, $A=1$ and $B=0$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sop-row-selection",
                    "nextNodeId": "t8-canonical-sop",
                    "reexplainNodeId": "t8-canonical-sop-reexplain",
                },
            },
            "keywords": ["canonical SOP", "sum of minterms", "expansion"],
            "choiceExplanations": {
                "m45": r"Correct: $100$ and $101$.",
                "m56": r"Not quite: $110$ has $B=1$.",
                "m01": r"Not quite: $A=0$ there.",
            },
        },
        {
            "id": "t8-canonical-sop-reexplain",
            "kind": "reexplain",
            "conceptId": "canonical-sop",
            "title": "Breaking it down: list the rows where the expression is 1",
            "explanation": r"For a term like $AB'$, fix the variables it contains and let the others vary. $A=1$, $B=0$, $C$ free gives rows 100 and 101.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Fix and free",
                    "content": r"$A'B$: $A=0$, $B=1$, $C$ free → $010,011$ → $\Sigma m(2,3)$.",
                },
            ],
            "example": r"$AC$: $A=1$, $C=1$, $B$ free → $101,111$ → $\Sigma m(5,7)$.",
            "question": {
                "prompt": r"Which minterms does $A'C$ cover (3 variables)?",
                "choices": [
                    {"id": "m13", "text": r"$\Sigma m(1,3)$"},
                    {"id": "m57", "text": r"$\Sigma m(5,7)$"},
                ],
            },
            "outcomes": {
                "m13": {
                    "feedback": r"Right: $A=0$, $C=1$, $B$ free.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-pos-conversion",
                },
                "m57": {
                    "feedback": r"Careful: $m_5=101$ and $m_7=111$ have $A=1$, so $A'C$ is 0 there.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sop-row-selection",
                    "nextNodeId": "t8-pos-conversion",
                },
            },
            "keywords": ["minterm expansion"],
            "choiceExplanations": {
                "m13": r"Correct: $001,011$.",
                "m57": r"Not quite: those rows have $A=1$.",
            },
        },
        {
            "id": "t8-pos-conversion",
            "conceptId": "canonical-pos-conversion",
            "title": "The POS form lists the 0-rows, and the two forms convert by complementing the index set",
            "explanation": r"$F=\Pi M(\ldots)$ is the AND of the maxterms for the rows where $F=0$. Because every row is either a 1-row or a 0-row, $\Sigma m(S)=\Pi M(\text{all rows}\setminus S)$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Conversion rule",
                    "content": r"With $n$ variables there are $2^n$ rows. $F=\Sigma m(S)$ is also $F=\Pi M(\overline S)$, where $\overline S$ is the complement of the index set.",
                },
            ],
            "example": r"$F=\Sigma m(1,3,5,6)$ over 3 variables equals $\Pi M(0,2,4,7)$.",
            "question": {
                "prompt": r"If $F=\Sigma m(1,3,5,6)$, what is the canonical POS form?",
                "choices": [
                    {"id": "missing", "text": r"$\Pi M(0,2,4,7)$"},
                    {"id": "same", "text": r"$\Pi M(1,3,5,6)$"},
                    {"id": "three", "text": r"$\Pi M(0,2,4)$"},
                ],
            },
            "outcomes": {
                "missing": {
                    "feedback": "Right: the POS lists exactly the rows missing from the SOP.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-standard-forms",
                },
                "same": {
                    "feedback": "Not quite: the same indices would describe $F'$, not $F$.",
                    "remediation": r"$F$ is 1 on the SOP indices and 0 elsewhere, so its maxterms are the complement.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pos-uses-same-indices",
                    "nextNodeId": "t8-pos-conversion",
                    "reexplainNodeId": "t8-pos-conversion-reexplain",
                },
                "three": {
                    "feedback": "Not quite: index 7 is missing too, and all 8 rows must be accounted for.",
                    "remediation": r"Take all rows $\{0,\ldots,7\}$ and remove $1,3,5,6$: you get $0,2,4,7$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pos-set-incomplete",
                    "nextNodeId": "t8-pos-conversion",
                    "reexplainNodeId": "t8-pos-conversion-reexplain",
                },
            },
            "keywords": ["canonical POS", "product of maxterms", "conversion"],
            "choiceExplanations": {
                "missing": "Correct: the complement of the 1-row set.",
                "same": "Not quite: that set describes the complement function.",
                "three": "Not quite: one index was left out.",
            },
        },
        {
            "id": "t8-pos-conversion-reexplain",
            "kind": "reexplain",
            "conceptId": "canonical-pos-conversion",
            "title": "Breaking it down: split the rows into 1-rows and 0-rows",
            "explanation": "A canonical form has to mention every row exactly once. The SOP collects the 1-rows; the POS must collect the rest, the 0-rows. Together the two lists are all 2^n indices.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Complement the list",
                    "content": r"For 2 variables, $S=\{0,1\}$ → $\overline S=\{2,3\}$, so $\Sigma m(0,1)=\Pi M(2,3)$.",
                },
            ],
            "example": r"$\Sigma m(2)=\Pi M(0,1,3)$ for two variables.",
            "question": {
                "prompt": r"For two variables, $\Sigma m(0,2)=\Pi M(?)$",
                "choices": [
                    {"id": "m13", "text": r"$\Pi M(1,3)$"},
                    {"id": "m02", "text": r"$\Pi M(0,2)$"},
                ],
            },
            "outcomes": {
                "m13": {
                    "feedback": "Right: complement {0,2} in {0,1,2,3}.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-standard-forms",
                },
                "m02": {
                    "feedback": "Careful: those are the 1-rows, not the 0-rows.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pos-uses-same-indices",
                    "nextNodeId": "t8-standard-forms",
                },
            },
            "keywords": ["maxterm index"],
            "choiceExplanations": {
                "m13": "Correct: the complement.",
                "m02": "Not quite: POS lists the 0-rows.",
            },
        },
        {
            "id": "t8-standard-forms",
            "conceptId": "standard-forms",
            "title": "Standard forms relax the all-variables rule",
            "explanation": "A standard SOP is any OR of product terms, each term possibly missing variables; a standard POS is any AND of sum terms. Canonical forms are special standard forms where every term has all variables.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "How to tell them apart",
                    "content": r"$A'B+BC+A'C'D$ is standard SOP but not canonical (terms miss variables). $A'BC'+ABC+A'B'C$ is canonical: every term has all three variables.",
                },
            ],
            "example": r"$A+B'C$ is standard SOP (the term $A$ misses $B,C$) and expands canonically to $\Sigma m(1,4,5,6,7)$.",
            "question": {
                "prompt": "Which expression is canonical SOP?",
                "choices": [
                    {"id": "canonical", "text": r"$A'BC'+ABC$"},
                    {"id": "standard", "text": r"$A'B+BC$"},
                    {"id": "pos", "text": r"$A(B+C)$"},
                ],
            },
            "outcomes": {
                "canonical": {
                    "feedback": "Right: every product term contains all three variables.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-nand-nand",
                },
                "standard": {
                    "feedback": "Not quite: it is standard SOP, but each term is missing a variable.",
                    "remediation": r"Canonical means each term has every variable exactly once.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "standard-confused-with-canonical",
                    "nextNodeId": "t8-standard-forms",
                    "reexplainNodeId": "t8-standard-forms-reexplain",
                },
                "pos": {
                    "feedback": "Not quite: that is a product of sums, not a sum of products.",
                    "remediation": "SOP is an OR of AND terms; POS is an AND of OR terms.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sop-pos-confusion",
                    "nextNodeId": "t8-standard-forms",
                    "reexplainNodeId": "t8-standard-forms-reexplain",
                },
            },
            "keywords": ["standard SOP", "standard POS", "canonical"],
            "choiceExplanations": {
                "canonical": "Correct: each term has all variables.",
                "standard": "Not quite: terms miss variables.",
                "pos": "Not quite: it is POS.",
            },
        },
        {
            "id": "t8-standard-forms-reexplain",
            "kind": "reexplain",
            "conceptId": "standard-forms",
            "title": "Breaking it down: canonical is the strict subset",
            "explanation": "Every canonical form is standard, but not every standard form is canonical. The test is whether each term contains every variable exactly once.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "A quick check",
                    "content": r"$AB$ (2 vars): standard and canonical for 2 variables, but only standard for 3. $AB+AC$: standard, not canonical for 3.",
                },
            ],
            "example": r"$A+B$ is standard POS; $(A+B+C)(A+B+C')$ is canonical POS for 3 variables.",
            "question": {
                "prompt": r"Is $AB+C$ canonical SOP for three variables $A,B,C$?",
                "choices": [
                    {"id": "no", "text": r"No: $AB$ and $C$ miss variables."},
                    {"id": "yes", "text": "Yes."},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: it is standard SOP only.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-nand-nand",
                },
                "yes": {
                    "feedback": "Careful: each term must contain all three variables to be canonical.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "standard-confused-with-canonical",
                    "nextNodeId": "t8-nand-nand",
                },
            },
            "keywords": ["canonical", "standard form"],
            "choiceExplanations": {
                "no": "Correct: terms are incomplete.",
                "yes": "Not quite: the terms lack variables.",
            },
        },
        {
            "id": "t8-nand-nand",
            "conceptId": "nand-nand",
            "title": "Any SOP becomes a NAND-NAND circuit",
            "explanation": r"Double-complementing an SOP gives $F=((F')')=(\text{AND of inverted products})'$, which is exactly a first layer of NAND gates feeding a final NAND.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The transformation",
                    "content": r"$F=AB+CD$ → $F=((AB)'(CD)')'$ → NAND(AB), NAND(CD), then NAND their outputs.",
                },
                {
                    "kind": "why",
                    "title": "Why it matters",
                    "content": "NAND is universal and often cheaper in CMOS, so converting to NAND-NAND can directly reduce the gate count.",
                },
            ],
            "example": r"$F=A'B+BC$ uses NAND(A', B), NAND(B, C), then a final NAND.",
            "question": {
                "prompt": r"Implementing $F=AB+CD$ in NAND-NAND needs which structure?",
                "choices": [
                    {"id": "three", "text": "NAND for $AB$, NAND for $CD$, then a NAND of those outputs"},
                    {"id": "and-or", "text": "Two AND gates and one OR gate"},
                    {"id": "two", "text": "Two NAND gates only"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": "Right: three NAND gates implement the double complement.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "and-or": {
                    "feedback": "Not quite: that implements the SOP directly with AND-OR, not NAND-NAND.",
                    "remediation": r"NAND-NAND comes from double complement: invert each product, then invert the OR of those.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nand-nand-is-and-or",
                    "nextNodeId": "t8-nand-nand",
                    "reexplainNodeId": "t8-nand-nand-reexplain",
                },
                "two": {
                    "feedback": "Not quite: one NAND per product is needed plus the final NAND.",
                    "remediation": r"Each product term gets a NAND, and their outputs feed one more NAND.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nand-gate-count",
                    "nextNodeId": "t8-nand-nand",
                    "reexplainNodeId": "t8-nand-nand-reexplain",
                },
            },
            "keywords": ["NAND-NAND", "SOP", "implementation"],
            "choiceExplanations": {
                "three": "Correct: one NAND per product plus the final NAND.",
                "and-or": "Not quite: that is the direct SOP form.",
                "two": "Not quite: the final combination also needs a NAND.",
            },
        },
        {
            "id": "t8-nand-nand-reexplain",
            "kind": "reexplain",
            "conceptId": "nand-nand",
            "title": "Breaking it down: invert twice",
            "explanation": r"$F=F''$. Write the inner complement as NANDs and the outer complement as the final NAND.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One term",
                    "content": r"$AB$: a NAND gives $(AB)'$; another NAND with both inputs tied gives $AB$ back.",
                },
            ],
            "example": r"$F=AB$ can be made from two NANDs: $(AB)'$ then invert.",
            "question": {
                "prompt": r"How many NAND gates for $F=AB$ using NAND-NAND?",
                "choices": [
                    {"id": "two", "text": "2"},
                    {"id": "one", "text": "1"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": r"Right: $(AB)'$ then invert it.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "one": {
                    "feedback": r"Careful: one NAND gives $(AB)'$, the complement, not $AB$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nand-gate-count",
                    "nextNodeId": None,
                },
            },
            "keywords": ["NAND"],
            "choiceExplanations": {
                "two": "Correct: invert twice.",
                "one": "Not quite: one NAND inverts once.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t8.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t8", **enc}, f, ensure_ascii=False)
    print("csc215-t8 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
