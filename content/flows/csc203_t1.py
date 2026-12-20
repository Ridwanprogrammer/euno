import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t1-membership",
    "foundation": {
        "title": "Foundation: a set is a collection where order and repetition do not matter",
        "explanation": "A set groups distinct objects: $\\{1,2,3\\}$ and $\\{3,2,1\\}$ are the same set, and writing 2 twice changes nothing. Sets are described either by listing elements or by a rule, and the symbols for membership and containment are the grammar you will reuse everywhere.",
        "sections": [
            {
                "kind": "formal",
                "title": "Element or subset?",
                "content": r"$x\in A$ says $x$ is an element of $A$. $X\subseteq A$ says every element of $X$ is also in $A$. They are different: $2\in\{1,2,3\}$ but $2\not\subseteq\{1,2,3\}$ (2 is not a set); $\{2\}\subseteq\{1,2,3\}$.",
            },
            {
                "kind": "notation",
                "title": "The symbols",
                "content": r"$\varnothing$ is the empty set, $|A|$ is the number of elements (cardinality), $A\cup B$ union, $A\cap B$ intersection, $A-B$ difference, $A^c$ complement relative to a universal set $U$, and $A\times B$ the set of ordered pairs.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Two notations for one set",
            "items": [
                {"label": "Roster", "content": r"$A=\{2,4,6,8\}$"},
                {"label": "Set builder", "content": r"$A=\{x: x=2k,\ 1\le k\le4\}$"},
            ],
        },
        "keywords": ["set", "element", "subset", "cardinality", "set builder notation"],
    },
    "nodes": [
        {
            "id": "t1-membership",
            "conceptId": "membership-subset",
            "title": "Elements belong; sets are contained",
            "explanation": "The symbol $\\in$ points from an object to a set that contains it. The symbol $\\subseteq$ points from one set to another and means every element of the first is in the second.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Definitions",
                    "content": r"$x\in A$ iff $x$ is an element of $A$. $X\subseteq A$ iff for every $x$, $x\in X$ implies $x\in A$. $X$ is a *proper* subset ($X\subset A$) when $X\subseteq A$ and $X\ne A$.",
                },
                {
                    "kind": "why",
                    "title": "Every set contains the empty set",
                    "content": r"$\varnothing\subseteq A$ is true for every $A$: there is no element of $\varnothing$ that fails to be in $A$.",
                },
            ],
            "example": r"For $A=\{1,2,3\}$: $2\in A$, $\{2\}\subseteq A$, and $A\nsubseteq\{1,2\}$ because 3 is missing.",
            "question": {
                "prompt": r"For $A=\{1,2,3\}$, which statement is true?",
                "choices": [
                    {"id": "subset", "text": r"$\{2\}\subseteq A$"},
                    {"id": "elem-set", "text": r"$2\subseteq A$"},
                    {"id": "self", "text": r"$A\in A$"},
                ],
            },
            "outcomes": {
                "subset": {
                    "feedback": r"Right: the set $\{2\}$ has all its elements in $A$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-operations",
                },
                "elem-set": {
                    "feedback": r"Not quite: $2$ is an element, so $2\in A$; $\subseteq$ compares two sets.",
                    "remediation": r"Ask: is the left side an object or a set? For an object use $\in$; for a set use $\subseteq$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "element-vs-subset",
                    "nextNodeId": "t1-membership",
                    "reexplainNodeId": "t1-membership-reexplain",
                },
                "self": {
                    "feedback": r"Not quite: a set is not normally an element of itself; $A\subseteq A$ is the true statement.",
                    "remediation": r"Containment of a set in itself is $\subseteq$; $A\in A$ would make $A$ an element of itself.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "self-membership",
                    "nextNodeId": "t1-membership",
                    "reexplainNodeId": "t1-membership-reexplain",
                },
            },
            "keywords": ["element", "subset", "proper subset"],
            "choiceExplanations": {
                "subset": r"Correct: $2\in A$, so $\{2\}\subseteq A$.",
                "elem-set": r"Not quite: $2$ is an element, not a set; use $\in$.",
                "self": r"Not quite: $A\subseteq A$, but $A\in A$ is a different claim.",
            },
        },
        {
            "id": "t1-membership-reexplain",
            "kind": "reexplain",
            "conceptId": "membership-subset",
            "title": "Breaking it down: is the left side an object or a set?",
            "explanation": r"$\in$ relates an object to a set: $2\in\{1,2,3\}$. $\subseteq$ relates a set to a set: $\{2\}\subseteq\{1,2,3\}$. The left side tells you which symbol is legal.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Brace it",
                    "content": r"$2$ is an object; $\{2\}$ is a set. So $2\in A$ and $\{2\}\subseteq A$ are both true for $A=\{1,2,3\}$, but $2\subseteq A$ is not meaningful.",
                },
            ],
            "example": r"For $B=\{\{1\},2\}$: $\{1\}\in B$ and $\{\{1\}\}\subseteq B$.",
            "question": {
                "prompt": r"For $C=\{\{a\},b\}$, which is true?",
                "choices": [
                    {"id": "elem", "text": r"$\{a\}\in C$"},
                    {"id": "sub", "text": r"$a\in C$"},
                ],
            },
            "outcomes": {
                "elem": {
                    "feedback": r"Right: $\{a\}$ is listed as an element of $C$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-operations",
                },
                "sub": {
                    "feedback": r"Careful: $a$ is inside the element $\{a\}$; the element of $C$ is the set $\{a\}$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "element-vs-subset",
                    "nextNodeId": "t1-operations",
                },
            },
            "keywords": ["element", "subset"],
            "choiceExplanations": {
                "elem": r"Correct: $\{a\}\in C$.",
                "sub": r"Not quite: $a$ is not directly listed in $C$.",
            },
        },
        {
            "id": "t1-operations",
            "conceptId": "set-operations",
            "title": "Union, intersection, difference, complement",
            "explanation": "Each operation answers a different question: union collects everything, intersection keeps what is common, difference removes, and complement takes what is outside relative to the universal set.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Definitions",
                    "content": r"$A\cup B=\{x:x\in A\text{ or }x\in B\}$; $A\cap B=\{x:x\in A\text{ and }x\in B\}$; $A-B=\{x:x\in A\text{ and }x\notin B\}$; $A^c=\{x\in U:x\notin A\}$.",
                },
                {
                    "kind": "why",
                    "title": "Difference is not symmetric",
                    "content": r"$A-B$ and $B-A$ usually differ: the order of the operands matters, unlike union and intersection.",
                },
            ],
            "example": r"$A=\{1,2,3\}$, $B=\{2,3,4\}$: $A\cup B=\{1,2,3,4\}$, $A\cap B=\{2,3\}$, $A-B=\{1\}$, $B-A=\{4\}$.",
            "question": {
                "prompt": r"For $A=\{1,2,3\}$ and $B=\{2,3,4\}$, what is $A-B$?",
                "choices": [
                    {"id": "one", "text": r"$\{1\}$"},
                    {"id": "four", "text": r"$\{4\}$"},
                    {"id": "both", "text": r"$\{1,4\}$"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": r"Right: keep the elements of $A$ that are not in $B$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-power-set",
                },
                "four": {
                    "feedback": r"Not quite: $\{4\}$ is $B-A$, the other direction.",
                    "remediation": r"$A-B$ starts from $A$: take $A$ and remove anything in $B$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "difference-direction",
                    "nextNodeId": "t1-operations",
                    "reexplainNodeId": "t1-operations-reexplain",
                },
                "both": {
                    "feedback": r"Not quite: $\{1,4\}$ is the symmetric difference, not $A-B$.",
                    "remediation": r"$A-B$ only removes from $A$; it never adds elements from $B$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "difference-direction",
                    "nextNodeId": "t1-operations",
                    "reexplainNodeId": "t1-operations-reexplain",
                },
            },
            "keywords": ["union", "intersection", "difference", "complement"],
            "choiceExplanations": {
                "one": r"Correct: $1\in A$ and $1\notin B$.",
                "four": r"Not quite: that is $B-A$.",
                "both": r"Not quite: that is $(A-B)\cup(B-A)$.",
            },
        },
        {
            "id": "t1-operations-reexplain",
            "kind": "reexplain",
            "conceptId": "set-operations",
            "title": "Breaking it down: difference keeps the left set's leftovers",
            "explanation": r"Read $A-B$ as “$A$ minus $B$”. Start with a copy of $A$ and cross out every element that also appears in $B$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Cross out",
                    "content": r"$A=\{1,2,3\}$, $B=\{2,3,4\}$: cross 2 and 3 from $A$, leaving $\{1\}$.",
                },
            ],
            "example": r"With the same sets, $B-A$ crosses 2 and 3 from $B$, leaving $\{4\}$.",
            "question": {
                "prompt": r"For $A=\{1,2,3,4\}$ and $B=\{2,4\}$, what is $A-B$?",
                "choices": [
                    {"id": "thirteen", "text": r"$\{1,3\}$"},
                    {"id": "empty", "text": r"$\varnothing$"},
                ],
            },
            "outcomes": {
                "thirteen": {
                    "feedback": r"Right: remove 2 and 4 from $A$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-power-set",
                },
                "empty": {
                    "feedback": r"Careful: $\varnothing$ would mean every element of $A$ is in $B$, which is false here (1 is not).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "difference-direction",
                    "nextNodeId": "t1-power-set",
                },
            },
            "keywords": ["difference"],
            "choiceExplanations": {
                "thirteen": r"Correct: $\{1,3\}$.",
                "empty": r"Not quite: $A$ has elements outside $B$.",
            },
        },
        {
            "id": "t1-power-set",
            "conceptId": "power-set",
            "title": "The power set collects every subset",
            "explanation": r"$\mathcal P(A)$ is the set of all subsets of $A$, including $\varnothing$ and $A$ itself. Each element is independently either in or out of a subset, so an $n$-element set has $2^n$ subsets.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Why $2^n$?",
                    "content": r"For each of the $n$ elements make a yes/no choice: $2\cdot2\cdots2=2^n$ combinations.",
                },
            ],
            "example": r"$\mathcal P(\{a,b\})=\{\varnothing,\{a\},\{b\},\{a,b\}\}$, which has $2^2=4$ elements.",
            "question": {
                "answerType": "numeric",
                "prompt": "How many subsets does a 4-element set have? (Enter a number.)",
                "numericAnswer": "16",
            },
            "outcomes": {
                "correct": {
                    "feedback": r"Right: $2^4=16$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-cartesian",
                },
                "incorrect": {
                    "feedback": r"Not quite. Count the yes/no choices: four elements, each in or out.",
                    "remediation": r"$2^n$ for $n$ elements: $2^4=16$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "power-set-count",
                    "nextNodeId": "t1-power-set",
                    "reexplainNodeId": "t1-power-set-reexplain",
                },
            },
            "keywords": ["power set", "subset"],
            "choiceExplanations": {
                "correct": r"Correct: $16$.",
                "incorrect": r"Not quite: $2^4=16$.",
            },
        },
        {
            "id": "t1-power-set-reexplain",
            "kind": "reexplain",
            "conceptId": "power-set",
            "title": "Breaking it down: one yes/no choice per element",
            "explanation": "Build a subset by walking through the elements and deciding include or exclude. Three elements give 2×2×2 choices.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count the choices",
                    "content": r"$n$ elements → $2^n$ subsets. $|\mathcal P(A)|=2^{|A|}$.",
                },
            ],
            "example": r"For $\{x,y,z\}$: 8 subsets, from $\varnothing$ to $\{x,y,z\}$.",
            "question": {
                "prompt": "How many subsets does a 2-element set have?",
                "choices": [
                    {"id": "four", "text": "4"},
                    {"id": "two", "text": "2"},
                ],
            },
            "outcomes": {
                "four": {
                    "feedback": r"Right: $\varnothing,\{a\},\{b\},\{a,b\}$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-cartesian",
                },
                "two": {
                    "feedback": "Careful: don't forget the empty set and the whole set.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "power-set-count",
                    "nextNodeId": "t1-cartesian",
                },
            },
            "keywords": ["power set"],
            "choiceExplanations": {
                "four": r"Correct: $2^2=4$.",
                "two": "Not quite: that counts only the singleton subsets.",
            },
        },
        {
            "id": "t1-cartesian",
            "conceptId": "cartesian-product",
            "title": "Cartesian product pairs every element with every element",
            "explanation": r"$A\times B$ is the set of all ordered pairs $(a,b)$ with $a\in A$ and $b\in B$. Order matters, and $|A\times B|=|A|\cdot|B|$ by the product rule.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Definition",
                    "content": r"$A\times B=\{(a,b):a\in A,\ b\in B\}$. In general $A\times B\ne B\times A$ unless the sets are equal or one is empty.",
                },
                {
                    "kind": "why",
                    "title": "It is the raw material for relations",
                    "content": "A relation from $A$ to $B$ is any subset of $A\\times B$: first form all possible pairs, then keep the ones that satisfy the relation.",
                },
            ],
            "example": r"$\{a,b\}\times\{1,2,3\}=\{(a,1),(a,2),(a,3),(b,1),(b,2),(b,3)\}$, with $2\cdot3=6$ pairs.",
            "question": {
                "prompt": r"If $|A|=3$ and $|B|=4$, how many elements does $A\times B$ have?",
                "choices": [
                    {"id": "twelve", "text": r"$12$"},
                    {"id": "seven", "text": r"$7$"},
                    {"id": "sixtyfour", "text": r"$64$"},
                ],
            },
            "outcomes": {
                "twelve": {
                    "feedback": r"Right: $3\cdot4=12$ pairs.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-equality",
                },
                "seven": {
                    "feedback": r"Not quite: $7$ is the sum $3+4$, but each first element pairs with every second element.",
                    "remediation": r"For each of the $3$ choices from $A$ there are $4$ choices from $B$: multiply.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cartesian-adds-sizes",
                    "nextNodeId": "t1-cartesian",
                    "reexplainNodeId": "t1-cartesian-reexplain",
                },
                "sixtyfour": {
                    "feedback": r"Not quite: $64$ would be $2^{3+3}$ or similar; the product rule gives $3\cdot4$.",
                    "remediation": r"Count pairs by choosing a first coordinate, then a second: $|A|\cdot|B|$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cartesian-adds-sizes",
                    "nextNodeId": "t1-cartesian",
                    "reexplainNodeId": "t1-cartesian-reexplain",
                },
            },
            "keywords": ["Cartesian product", "ordered pair", "product rule"],
            "choiceExplanations": {
                "twelve": r"Correct: $3\cdot4=12$.",
                "seven": "Not quite: the sizes multiply, they do not add.",
                "sixtyfour": "Not quite: that is not the pair count.",
            },
        },
        {
            "id": "t1-cartesian-reexplain",
            "kind": "reexplain",
            "conceptId": "cartesian-product",
            "title": "Breaking it down: one first coordinate, all second coordinates",
            "explanation": "Fix a first element and list its pairs; the second coordinate runs through all of $B$. Repeat for each element of $A$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "A grid of pairs",
                    "content": r"$A=\{a,b\}$, $B=\{1,2\}$: $(a,1),(a,2)$ then $(b,1),(b,2)$: $2\cdot2=4$.",
                },
            ],
            "example": r"$|\{1,2,3\}\times\{x,y\}|=3\cdot2=6$.",
            "question": {
                "prompt": r"How many ordered pairs with first coordinate from $\{1,2\}$ and second from $\{a,b,c\}$?",
                "choices": [
                    {"id": "six", "text": "6"},
                    {"id": "five", "text": "5"},
                ],
            },
            "outcomes": {
                "six": {
                    "feedback": r"Right: $2\cdot3=6$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-equality",
                },
                "five": {
                    "feedback": r"Careful: it is a product, not a sum: $2\cdot3=6$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cartesian-adds-sizes",
                    "nextNodeId": "t1-equality",
                },
            },
            "keywords": ["Cartesian product"],
            "choiceExplanations": {
                "six": r"Correct: $2\cdot3$.",
                "five": "Not quite: multiply, do not add.",
            },
        },
        {
            "id": "t1-equality",
            "conceptId": "set-equality",
            "title": "Two sets are equal when each contains the other",
            "explanation": r"$A=B$ iff $A\subseteq B$ and $B\subseteq A$. To prove equality, do a double-containment proof; to disprove it, find one element in exactly one of the sets.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Double containment",
                    "content": r"Assume $x\in A$ and derive $x\in B$; then assume $x\in B$ and derive $x\in A$. Both directions establish $A=B$.",
                },
                {
                    "kind": "why",
                    "title": "Order does not matter",
                    "content": r"$\{1,2,3\}=\{3,1,2\}$: equality ignores order and repetition.",
                },
            ],
            "example": r"$A=\{1,2\}$, $B=\{2,1,1\}$: $A=B$ because each is contained in the other.",
            "question": {
                "prompt": r"What does $A\subseteq B$ and $B\subseteq A$ establish?",
                "choices": [
                    {"id": "equal", "text": r"$A=B$"},
                    {"id": "proper", "text": r"$A\subset B$"},
                    {"id": "disjoint", "text": r"$A\cap B=\varnothing$"},
                ],
            },
            "outcomes": {
                "equal": {
                    "feedback": "Right: mutual containment is exactly equality.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "proper": {
                    "feedback": r"Not quite: a proper subset requires $A\ne B$.",
                    "remediation": r"Both containments together force every element to be in both directions, so the sets have the same elements.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "mutual-containment",
                    "nextNodeId": "t1-equality",
                    "reexplainNodeId": "t1-equality-reexplain",
                },
                "disjoint": {
                    "feedback": "Not quite: mutual containment says the opposite of disjoint.",
                    "remediation": r"If $A\subseteq B$ and $B\subseteq A$, every element of one is in the other; intersect is $A$ itself.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "mutual-containment",
                    "nextNodeId": "t1-equality",
                    "reexplainNodeId": "t1-equality-reexplain",
                },
            },
            "keywords": ["set equality", "double containment"],
            "choiceExplanations": {
                "equal": "Correct: equality is mutual containment.",
                "proper": r"Not quite: proper needs $A\ne B$.",
                "disjoint": "Not quite: the sets are nested, not disjoint.",
            },
        },
        {
            "id": "t1-equality-reexplain",
            "kind": "reexplain",
            "conceptId": "set-equality",
            "title": "Breaking it down: prove both directions",
            "explanation": "Equality of sets is an if-and-only-if statement, so a proof has two halves: every element of A is in B, and every element of B is in A. If one half fails, the sets differ.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Find the witness",
                    "content": r"To show $A\ne B$, exhibit $x$ with $x\in A$ but $x\notin B$ (or the reverse).",
                },
            ],
            "example": r"$\{1,2\}\ne\{1\}$ because $2$ is in the first and not the second.",
            "question": {
                "prompt": r"$A=\{1,2\}$, $B=\{2,1\}$. Is $A=B$?",
                "choices": [
                    {"id": "yes", "text": "Yes: both contain 1 and 2."},
                    {"id": "no", "text": "No: the order of elements differs."},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": "Right: sets ignore order.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "no": {
                    "feedback": r"Careful: sets are unordered; $\{1,2\}=\{2,1\}$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "order-matters-in-sets",
                    "nextNodeId": None,
                },
            },
            "keywords": ["set equality"],
            "choiceExplanations": {
                "yes": "Correct: order is irrelevant.",
                "no": "Not quite: sets are unordered collections.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t1.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t1", **enc}, f, ensure_ascii=False)
    print("csc203-t1 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
