import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t3-neighbours",
    "foundation": {
        "title": "Foundation: simplification is a search for equivalent, cheaper expressions",
        "explanation": "Two Boolean expressions can agree on every input yet need different numbers of gates. A Karnaugh map is a picture of the truth table arranged so that a useful simplification is visible as a group of neighbouring cells.",
        "sections": [
            {
                "kind": "formal",
                "title": "What a K-map is",
                "content": r"A K-map is a grid with one cell per input row. Cells are ordered in **Gray code** so that neighbours differ in exactly one input bit. A group of $2^k$ adjacent 1-cells corresponds to a product term with $k$ variables removed.",
            },
            {
                "kind": "notation",
                "title": "Minterms",
                "content": r"A **minterm** is an AND term containing every input once, complemented or not. For inputs $A,B,C$, the row $A=0,B=1,C=0$ is the minterm $A'BC'$, numbered $m_2$ because $010_2=2$.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Same function, two descriptions",
            "items": [
                {"label": "Truth table", "content": "One row per input combination"},
                {"label": "K-map", "content": "The same rows rearranged so neighbours differ in one bit"},
                {"label": "Group", "content": "A product term with fewer variables"},
            ],
        },
        "keywords": ["Karnaugh map", "minterm", "Gray code", "simplification", "product term"],
    },
    "nodes": [
        {
            "id": "t3-neighbours",
            "conceptId": "kmap-adjacency",
            "title": "Why a K-map works: neighbours differ in one bit",
            "explanation": "If two cells differ in exactly one variable, that variable can be cancelled between them. The K-map arranges cells so this cancellation is always between neighbours, including across the edges.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Gray-code order",
                    "content": r"For three variables the columns are ordered $BC=00,01,11,10$, not $00,01,10,11$. Consecutive entries differ in one bit, and so do the last and first entries ($10$ and $00$).",
                },
                {
                    "kind": "why",
                    "title": "The map is a torus, not a page",
                    "content": "The left and right edges are adjacent, and so are the top and bottom edges. A group may wrap around an edge and still be a valid rectangle of neighbours.",
                },
            ],
            "example": r"$m_0=A'B'C'$ and $m_2=A'BC'$ differ only in $B$, so they are adjacent and combine to $A'C'$.",
            "question": {
                "prompt": "On a three-variable K-map, which pair of cells is adjacent?",
                "choices": [
                    {"id": "m0-m2", "text": r"$m_0$ and $m_2$"},
                    {"id": "m0-m3", "text": r"$m_0$ and $m_3$"},
                    {"id": "m0-m5", "text": r"$m_0$ and $m_5$"},
                ],
            },
            "outcomes": {
                "m0-m2": {
                    "feedback": r"Right: $000$ and $010$ differ only in $B$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-fill",
                },
                "m0-m3": {
                    "feedback": r"Not quite: $000$ and $011$ differ in two bits ($B$ and $C$).",
                    "remediation": "Write the two binary indices side by side and count the differing positions; adjacency needs exactly one.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adjacency-any-neighbour",
                    "nextNodeId": "t3-neighbours",
                    "reexplainNodeId": "t3-neighbours-reexplain",
                },
                "m0-m5": {
                    "feedback": r"Not quite: $000$ and $101$ differ in three bits.",
                    "remediation": "Only cells that differ in exactly one bit can be grouped; count the differences between the indices.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adjacency-any-neighbour",
                    "nextNodeId": "t3-neighbours",
                    "reexplainNodeId": "t3-neighbours-reexplain",
                },
            },
            "keywords": ["K-map", "adjacency", "Gray code"],
            "choiceExplanations": {
                "m0-m2": r"Correct: $000$ vs $010$ differs only in $B$.",
                "m0-m3": r"Not quite: $000$ vs $011$ differs in two positions.",
                "m0-m5": r"Not quite: $000$ vs $101$ differs in three positions.",
            },
        },
        {
            "id": "t3-neighbours-reexplain",
            "kind": "reexplain",
            "conceptId": "kmap-adjacency",
            "title": "Breaking it down: count the differing bits",
            "explanation": "Adjacency is a property of the binary indices, not of how close the cells look on the page. Write both indices and compare them position by position.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Exactly one difference",
                    "content": r"$m_1=001$ and $m_3=011$ differ only in $B$: adjacent. $m_1=001$ and $m_6=110$ differ in all three: not adjacent.",
                },
            ],
            "example": r"$m_4=100$ and $m_6=110$ differ only in $B$, so they combine.",
            "question": {
                "prompt": r"Are $m_3=011$ and $m_7=111$ adjacent?",
                "choices": [
                    {"id": "yes", "text": r"Yes: they differ only in $A$."},
                    {"id": "no", "text": "No: they are in different rows."},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": r"Right: $011$ and $111$ differ only in the first bit, so they give $BC$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-fill",
                },
                "no": {
                    "feedback": "Careful: adjacency depends on the index bits, not on the row. These differ in one bit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adjacency-any-neighbour",
                    "nextNodeId": "t3-fill",
                },
            },
            "keywords": ["K-map", "adjacency"],
            "choiceExplanations": {
                "yes": r"Correct: one differing bit means adjacent.",
                "no": r"Not quite: index comparison matters, not the drawing's rows.",
            },
        },
        {
            "id": "t3-fill",
            "conceptId": "kmap-filling",
            "title": "Fill the map from a truth table or minterm list",
            "explanation": r"Each 1 in the truth table goes into the cell with the matching index; zeros stay 0. A sum-of-minterms notation $\Sigma m(\ldots)$ lists exactly the indices that receive a 1.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "From notation to cells",
                    "content": r"$F(A,B,C)=\Sigma m(1,3,5,7)$ means $F=1$ on rows $001,011,101,111$: exactly the rows where $C=1$.",
                },
            ],
            "example": r"On the map, $m_1,m_3,m_5,m_7$ are the four cells with $C=1$, which already suggests the simplification $F=C$.",
            "question": {
                "prompt": r"$F(A,B,C)=\Sigma m(0,2,4,6)$ simplifies to which expression?",
                "choices": [
                    {"id": "c-prime", "text": r"$C'$"},
                    {"id": "c", "text": r"$C$"},
                    {"id": "a-prime", "text": r"$A'$"},
                ],
            },
            "outcomes": {
                "c-prime": {
                    "feedback": r"Correct: every listed minterm has $C=0$, so all four 1s form one group and $C'$ remains.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-grouping",
                },
                "c": {
                    "feedback": r"Not quite: those minterms are the even indices, which all have $C=0$.",
                    "remediation": "Write each index in binary and look for the bit that is the same in every cell of the group.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "wrong-variable-kept",
                    "nextNodeId": "t3-fill",
                    "reexplainNodeId": "t3-fill-reexplain",
                },
                "a-prime": {
                    "feedback": r"Not quite: $A$ changes across the group ($m_0,m_4$ have $A=0$ and $A=1$), so $A$ is eliminated.",
                    "remediation": "A variable that changes inside a group disappears; only constants remain.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "wrong-variable-kept",
                    "nextNodeId": "t3-fill",
                    "reexplainNodeId": "t3-fill-reexplain",
                },
            },
            "keywords": ["minterm", "truth table", "K-map"],
            "choiceExplanations": {
                "c-prime": r"Correct: all four cells have $C=0$, so the group is $C'$.",
                "c": r"Not quite: $C=1$ would be the odd indices.",
                "a-prime": r"Not quite: $A$ varies within the group, so it cannot appear in the term.",
            },
        },
        {
            "id": "t3-fill-reexplain",
            "kind": "reexplain",
            "conceptId": "kmap-filling",
            "title": "Breaking it down: keep what stays the same",
            "explanation": "For a group, write the coordinates of every cell in the group and cross out any column where the values differ. Whatever is left is the term.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Minterm 0 and 2",
                    "content": r"$000$ and $010$: $A=0$ and $C=0$ agree, $B$ differs. The group is $A'C'$.",
                },
            ],
            "example": r"$m_4=100$ and $m_6=110$ agree in $A=1$ and $C=0$: the term is $AC'$.",
            "question": {
                "prompt": r"A group contains only $m_5=101$ and $m_7=111$. Which term describes it?",
                "choices": [
                    {"id": "ac", "text": r"$AC$"},
                    {"id": "abc", "text": r"$ABC$"},
                ],
            },
            "outcomes": {
                "ac": {
                    "feedback": r"Right: $A$ and $C$ are constant at 1; $B$ changes and disappears.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-grouping",
                },
                "abc": {
                    "feedback": r"Careful: a group of two removes one variable, and $B$ is the one that changes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "wrong-variable-kept",
                    "nextNodeId": "t3-grouping",
                },
            },
            "keywords": ["grouping", "product term"],
            "choiceExplanations": {
                "ac": r"Correct: $AC$.",
                "abc": r"Not quite: $B$ differs between the cells, so it cannot stay.",
            },
        },
        {
            "id": "t3-grouping",
            "conceptId": "kmap-grouping",
            "title": "Group in powers of two, as large as possible",
            "explanation": "Groups must contain 1, 2, 4, 8, … cells and form a rectangle (with wrap-around). Bigger groups eliminate more variables, so cover every 1 with as few large groups as you can.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The grouping rules",
                    "content": "Groups contain a power of two of cells; may overlap; may wrap around edges; must cover every 1 at least once; and every cell in a group must be 1 (or a don't-care).",
                },
                {
                    "kind": "why",
                    "title": "Why powers of two?",
                    "content": r"Each doubling of a valid group removes one more variable, so only $2^k$ cells can cancel exactly $k$ variables.",
                },
            ],
            "example": r"Four 1s in a row (a $4$-cell group) remove two variables; a pair removes one.",
            "question": {
                "prompt": "A group of four cells on a 3-variable map eliminates how many variables?",
                "choices": [
                    {"id": "two", "text": "2"},
                    {"id": "one", "text": "1"},
                    {"id": "four", "text": "4"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": r"Right: $2^2=4$ cells remove two variables, leaving one.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-dont-care",
                },
                "one": {
                    "feedback": r"Not quite: a pair removes one variable; a group of four removes two.",
                    "remediation": r"Each time the group doubles, one more variable takes both values inside it and cancels.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "group-size-to-variables",
                    "nextNodeId": "t3-grouping",
                    "reexplainNodeId": "t3-grouping-reexplain",
                },
                "four": {
                    "feedback": "Not quite: the group has four cells but only some variables are eliminated.",
                    "remediation": r"For $k$ variables total, a group of $2^j$ cells leaves $k-j$ variables. Here $3-2=1$ remains.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "group-size-to-variables",
                    "nextNodeId": "t3-grouping",
                    "reexplainNodeId": "t3-grouping-reexplain",
                },
            },
            "keywords": ["grouping", "K-map", "power of two"],
            "choiceExplanations": {
                "two": r"Correct: a 4-cell group cancels 2 variables.",
                "one": r"Not quite: that is a 2-cell group.",
                "four": r"Not quite: 4 is the number of cells, not the number of eliminated variables.",
            },
        },
        {
            "id": "t3-grouping-reexplain",
            "kind": "reexplain",
            "conceptId": "kmap-grouping",
            "title": "Breaking it down: doubling a group cancels one more variable",
            "explanation": "In a valid group each variable is either constant throughout or takes both values. A variable that takes both values is cancelled; each doubling lets one more variable do that.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "From 2 to 4 cells",
                    "content": r"Two cells cancel one variable. Add two more neighbours and a second variable now takes both values, so it cancels too.",
                },
            ],
            "example": r"$m_0,m_1,m_2,m_3$: both $B$ and $C$ vary, only $A=0$ stays: the group is $A'$.",
            "question": {
                "prompt": "A group of eight cells on a 4-variable map leaves how many variables in the term?",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": r"Right: $4-3=1$ variable remains.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-dont-care",
                },
                "three": {
                    "feedback": r"Careful: 8 cells cancel 3 variables, leaving $4-3=1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "group-size-to-variables",
                    "nextNodeId": "t3-dont-care",
                },
            },
            "keywords": ["grouping"],
            "choiceExplanations": {
                "one": r"Correct: one variable remains.",
                "three": r"Not quite: 3 is the number cancelled, not the number left.",
            },
        },
        {
            "id": "t3-dont-care",
            "conceptId": "dont-cares",
            "title": "Don't-cares can enlarge a group",
            "explanation": "An input combination that cannot occur, or whose output is irrelevant, is marked X and may be treated as 0 or 1. Use an X only when it makes a group bigger; you never have to cover one.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The rule",
                    "content": r"With $F=\Sigma m(1,3)+d(0,2)$, treating $0$ and $2$ as 1 lets $m_0,m_1,m_2,m_3$ form one group, giving $A'$. Without using them, $m_1$ and $m_3$ give $A'C$.",
                },
            ],
            "example": r"The same function can have different minimal forms depending on how the Xs are used; all of them are correct implementations.",
            "question": {
                "prompt": "When may you treat a don't-care entry as 1?",
                "choices": [
                    {"id": "allowed", "text": "When the input cannot occur or its output does not matter."},
                    {"id": "always", "text": "Always: X means the output is 1."},
                    {"id": "never", "text": "Never: X must stay uncovered."},
                ],
            },
            "outcomes": {
                "allowed": {
                    "feedback": "Right: X means the value is free, so choose whichever helps the groups.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-read-term",
                },
                "always": {
                    "feedback": "Not quite: X is not a 1; it is unconstrained and may be either value.",
                    "remediation": "Treat X as a wildcard: set it to 1 only when it joins a larger group of real 1s.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dont-care-is-one",
                    "nextNodeId": "t3-dont-care",
                    "reexplainNodeId": "t3-dont-care-reexplain",
                },
                "never": {
                    "feedback": "Not quite: the whole point of a don't-care is that it may be used to enlarge a group.",
                    "remediation": "You are free to leave an X uncovered, but you may also use it if that gives a bigger group.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dont-care-unusable",
                    "nextNodeId": "t3-dont-care",
                    "reexplainNodeId": "t3-dont-care-reexplain",
                },
            },
            "keywords": ["don't-care", "grouping", "minimal form"],
            "choiceExplanations": {
                "allowed": "Correct: X is free precisely because the input cannot occur or the output is irrelevant.",
                "always": "Not quite: X may be 0 or 1, chosen for the best grouping.",
                "never": "Not quite: X may be used to enlarge a group, though it need not be covered.",
            },
        },
        {
            "id": "t3-dont-care-reexplain",
            "kind": "reexplain",
            "conceptId": "dont-cares",
            "title": "Breaking it down: X is a free choice, not a value",
            "explanation": "Think of X as a cell you may colour in if it helps the picture and ignore otherwise. Real 1s must be covered; Xs are optional.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Use it or leave it",
                    "content": r"For $F=\Sigma m(1,3)+d(0,2)$, using the Xs gives $A'$; ignoring them gives $A'C$. Both are correct, and $A'$ is cheaper.",
                },
            ],
            "example": r"Never include an X in two groups if that forces a worse cover of the real 1s; choose the combination that minimises the number of groups.",
            "question": {
                "prompt": "Must every X be covered by some group?",
                "choices": [
                    {"id": "no", "text": "No: Xs are optional."},
                    {"id": "yes", "text": "Yes: every cell must be covered."},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: only the real 1s must be covered.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-read-term",
                },
                "yes": {
                    "feedback": "Careful: Xs can be left out; they are not required outputs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dont-care-is-one",
                    "nextNodeId": "t3-read-term",
                },
            },
            "keywords": ["don't-care"],
            "choiceExplanations": {
                "no": "Correct: cover the 1s; use Xs only when helpful.",
                "yes": "Not quite: Xs are optional.",
            },
        },
        {
            "id": "t3-read-term",
            "conceptId": "kmap-to-expression",
            "title": "From groups to a sum-of-products expression",
            "explanation": "Each group becomes one product term: variables constant at 1 appear uncomplemented, variables constant at 0 appear complemented, and changing variables are omitted. OR the terms together.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Read one group",
                    "content": r"A group where $A=0$ and $B=1$ stay fixed while $C$ changes gives $A'B$. If the whole map is one group, the expression is 1; if no group covers a 1, the map is not finished.",
                },
            ],
            "example": r"Groups $A'B'$ and $BC$ give $F=A'B'+BC$.",
            "question": {
                "prompt": r"A group has $A=0$ and $B=1$ constant, with $C$ varying. Which term is it?",
                "choices": [
                    {"id": "a-prime-b", "text": r"$A'B$"},
                    {"id": "ab", "text": r"$AB$"},
                    {"id": "abc", "text": r"$A'BC$"},
                ],
            },
            "outcomes": {
                "a-prime-b": {
                    "feedback": r"Correct: $A=0$ gives $A'$, $B=1$ gives $B$, and $C$ is dropped.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "ab": {
                    "feedback": r"Not quite: $A$ is constant at 0, so it appears complemented as $A'$.",
                    "remediation": "A variable fixed at 0 contributes its complement; fixed at 1 contributes itself.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "complement-direction",
                    "nextNodeId": "t3-read-term",
                    "reexplainNodeId": "t3-read-term-reexplain",
                },
                "abc": {
                    "feedback": r"Not quite: $C$ changes inside the group, so it cannot appear in the term.",
                    "remediation": "Drop every variable that takes both values within the group.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "keeps-changing-variable",
                    "nextNodeId": "t3-read-term",
                    "reexplainNodeId": "t3-read-term-reexplain",
                },
            },
            "keywords": ["sum of products", "product term", "K-map"],
            "choiceExplanations": {
                "a-prime-b": r"Correct: $A'B$.",
                "ab": r"Not quite: $A=0$ must become $A'$.",
                "abc": r"Not quite: $C$ varies, so it is dropped.",
            },
        },
        {
            "id": "t3-read-term-reexplain",
            "kind": "reexplain",
            "conceptId": "kmap-to-expression",
            "title": "Breaking it down: constants keep, changers drop",
            "explanation": "List the coordinates of all cells in the group as a small table. For each variable, ask: does it stay the same in every row? If yes, keep it (with a complement when it is 0); if no, delete it.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "A one-column check",
                    "content": r"Group $m_4=100$, $m_5=101$: $A=1$ and $B=0$ stay, $C$ changes. Term: $AB'$.",
                },
            ],
            "example": r"Group $m_1=001$, $m_5=101$: $B=0$ and $C=1$ stay, $A$ changes. Term: $B'C$.",
            "question": {
                "prompt": r"Group $m_6=110$ and $m_7=111$: which term?",
                "choices": [
                    {"id": "ab", "text": r"$AB$"},
                    {"id": "abc", "text": r"$ABC$"},
                ],
            },
            "outcomes": {
                "ab": {
                    "feedback": r"Right: $A=1$, $B=1$ stay; $C$ changes and drops.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "abc": {
                    "feedback": r"Careful: $C$ takes both values in the group, so it cannot appear.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "keeps-changing-variable",
                    "nextNodeId": None,
                },
            },
            "keywords": ["product term"],
            "choiceExplanations": {
                "ab": r"Correct: $AB$.",
                "abc": r"Not quite: $C$ is not constant.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t3.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t3", **enc}, f, ensure_ascii=False)
    print("csc215-t3 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
