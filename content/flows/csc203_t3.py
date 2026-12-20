import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t3-pairs",
    "foundation": {
        "title": "Foundation: a relation is a set of ordered pairs",
        "explanation": "A relation from $A$ to $B$ is any subset of $A\\times B$: first imagine every possible pair, then keep the pairs that satisfy the connection. Unlike a function, a relation may pair one input with none, one, or many outputs.",
        "sections": [
            {
                "kind": "formal",
                "title": "Definition",
                "content": r"$R\subseteq A\times B$. We write $aRb$ when $(a,b)\in R$. When $A=B$ we call $R$ a relation **on** $A$.",
            },
            {
                "kind": "why",
                "title": "Why relations are more general than functions",
                "content": "A function must give exactly one output for every input. A relation has no such restriction: it may connect an element to several others or to none.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Three ways to describe one relation",
            "items": [
                {"label": "Pairs", "content": r"$\{(1,2),(2,3)\}$"},
                {"label": "Matrix", "content": "1 at row i, column j when the pair is present"},
                {"label": "Digraph", "content": "An arrow from i to j"},
            ],
        },
        "keywords": ["relation", "ordered pair", "Cartesian product", "digraph", "matrix"],
    },
    "nodes": [
        {
            "id": "t3-pairs",
            "conceptId": "relation-definition",
            "title": "A relation selects pairs from a Cartesian product",
            "explanation": "Most connections can be written as a set of pairs: enrolled in, divides, is a parent of. The Cartesian product is the universe of possible pairs; the relation is the subset that actually holds.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Count the possible relations",
                    "content": r"From $A$ to $B$ there are $|A|\cdot|B|$ possible pairs, and each pair is either in or out, so there are $2^{|A||B|}$ relations in total.",
                },
            ],
            "example": r"$A=\{1,2\}$, $B=\{a,b\}$: four possible pairs, so $2^4=16$ different relations, including $\varnothing$ and the full $A\times B$.",
            "question": {
                "prompt": r"How many different relations are there from $A=\{1,2\}$ to $B=\{a,b\}$?",
                "choices": [
                    {"id": "sixteen", "text": "16"},
                    {"id": "four", "text": "4"},
                    {"id": "eight", "text": "8"},
                ],
            },
            "outcomes": {
                "sixteen": {
                    "feedback": r"Right: four possible pairs, each included or excluded: $2^4=16$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-properties",
                },
                "four": {
                    "feedback": r"Not quite: 4 is the number of possible pairs, not the number of relations.",
                    "remediation": r"A relation is any subset of the 4 pairs, and a 4-element set has $2^4$ subsets.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "relation-as-single-pair",
                    "nextNodeId": "t3-pairs",
                    "reexplainNodeId": "t3-pairs-reexplain",
                },
                "eight": {
                    "feedback": r"Not quite: with 4 possible pairs there are $2^4=16$ subsets, not 8.",
                    "remediation": r"Each of the 4 pairs is independently in or out: $2\cdot2\cdot2\cdot2$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "relation-as-single-pair",
                    "nextNodeId": "t3-pairs",
                    "reexplainNodeId": "t3-pairs-reexplain",
                },
            },
            "keywords": ["relation", "subset", "Cartesian product"],
            "choiceExplanations": {
                "sixteen": r"Correct: $2^4=16$.",
                "four": "Not quite: that counts the pairs.",
                "eight": r"Not quite: $2^4=16$.",
            },
        },
        {
            "id": "t3-pairs-reexplain",
            "kind": "reexplain",
            "conceptId": "relation-definition",
            "title": "Breaking it down: a relation is a subset, not a pair",
            "explanation": "A subset of a 4-element set is chosen by deciding for each pair: include it or not. That is 2 choices four times.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Subsets again",
                    "content": r"A set with $n$ elements has $2^n$ subsets; here $n=|A\times B|$.",
                },
            ],
            "example": r"$|A|=3$, $|B|=1$: 3 possible pairs → 8 relations.",
            "question": {
                "prompt": r"How many relations from a 3-element set to a 1-element set?",
                "choices": [
                    {"id": "eight", "text": "8"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "eight": {
                    "feedback": r"Right: $2^3=8$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-properties",
                },
                "three": {
                    "feedback": r"Careful: 3 is the number of pairs; each may be in or out: $2^3=8$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "relation-as-single-pair",
                    "nextNodeId": "t3-properties",
                },
            },
            "keywords": ["relation", "subset"],
            "choiceExplanations": {
                "eight": r"Correct: $2^3$.",
                "three": "Not quite: subsets, not pairs.",
            },
        },
        {
            "id": "t3-properties",
            "conceptId": "relation-properties",
            "title": "Reflexive, symmetric, antisymmetric, transitive",
            "explanation": r"These four properties say how the pairs behave. Reflexive: every $aRa$. Symmetric: $aRb\\Rightarrow bRa$. Antisymmetric: $aRb$ and $bRa$ force $a=b$. Transitive: $aRb$ and $bRc$ force $aRc$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Use the definitions, not the picture",
                    "content": r"For $\\le$ on numbers: reflexive ($x\\le x$), antisymmetric ($x\\le y$ and $y\\le x\\Rightarrow x=y$), transitive. It is not symmetric unless the elements are equal.",
                },
                {
                    "kind": "why",
                    "title": "Antisymmetric is not “not symmetric”",
                    "content": "Equality is both symmetric and antisymmetric. The properties ask different questions.",
                },
            ],
            "example": r"“Has the same birthday as” is symmetric; “divides” is reflexive, antisymmetric and transitive on positive integers.",
            "question": {
                "prompt": "Which relation is symmetric?",
                "choices": [
                    {"id": "birthday", "text": "“Has the same birthday as”"},
                    {"id": "less", "text": "$<$ on real numbers"},
                    {"id": "divides", "text": "“Divides” on positive integers"},
                ],
            },
            "outcomes": {
                "birthday": {
                    "feedback": "Right: sharing a birthday works both ways.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-equivalence",
                },
                "less": {
                    "feedback": "Not quite: $2<3$ but not $3<2$, so $<$ is antisymmetric, not symmetric.",
                    "remediation": r"Symmetric means every pair can be reversed: if $aRb$ then $bRa$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "less-than-symmetric",
                    "nextNodeId": "t3-properties",
                    "reexplainNodeId": "t3-properties-reexplain",
                },
                "divides": {
                    "feedback": "Not quite: 2 divides 4 but 4 does not divide 2.",
                    "remediation": r"Check the reverse for one counterexample: symmetry would require 4 divides 2.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "divides-symmetric",
                    "nextNodeId": "t3-properties",
                    "reexplainNodeId": "t3-properties-reexplain",
                },
            },
            "keywords": ["reflexive", "symmetric", "antisymmetric", "transitive"],
            "choiceExplanations": {
                "birthday": "Correct: it works in both directions.",
                "less": r"Not quite: $<$ cannot be reversed.",
                "divides": "Not quite: divisibility is not symmetric.",
            },
        },
        {
            "id": "t3-properties-reexplain",
            "kind": "reexplain",
            "conceptId": "relation-properties",
            "title": "Breaking it down: reverse one pair and see",
            "explanation": "For symmetry, take any pair in the relation and check the reversed pair is also there. One failure is enough to disprove it.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "A counterexample",
                    "content": r"$2\le3$ is in $\le$, but $3\le2$ is not, so $\le$ is not symmetric. Yet $\le$ is antisymmetric: both directions only happen when equal.",
                },
            ],
            "example": r"On $\{1,2,3\}$, $R=\{(1,2),(2,1)\}$ is symmetric: every pair has its reverse.",
            "question": {
                "prompt": r"Is $R=\{(1,2),(2,1),(1,1)\}$ on $\{1,2\}$ symmetric?",
                "choices": [
                    {"id": "yes", "text": "Yes: each pair's reverse is present."},
                    {"id": "no", "text": "No: it is missing $(2,2)$."},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": r"Right: $(1,2)$ and $(2,1)$ come as a pair, and $(1,1)$ is its own reverse. Symmetry does not require $(2,2)$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-equivalence",
                },
                "no": {
                    "feedback": r"Careful: $(2,2)$ concerns reflexivity, not symmetry. Symmetry only asks that each present pair's reverse be present.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-symmetric-reflexive",
                    "nextNodeId": "t3-equivalence",
                },
            },
            "keywords": ["symmetric", "reflexive"],
            "choiceExplanations": {
                "yes": "Correct: symmetry only constrains pairs that are present.",
                "no": "Not quite: $(2,2)$ is a reflexivity issue.",
            },
        },
        {
            "id": "t3-equivalence",
            "conceptId": "equivalence-relation",
            "title": "Equivalence relations group things that count as the same",
            "explanation": "A relation that is reflexive, symmetric and transitive behaves like a consistent notion of sameness. Its equivalence classes are disjoint and cover the set, forming a partition.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Congruence modulo n",
                    "content": r"$a\equiv b\pmod n$ iff $n$ divides $a-b$. This is an equivalence relation, and the classes are the possible remainders $0,1,\ldots,n-1$.",
                },
                {
                    "kind": "why",
                    "title": "Classes partition the set",
                    "content": "Two classes are either identical or disjoint, and every element belongs to exactly one.",
                },
            ],
            "example": r"Modulo 3, $[1]=\{\ldots,-2,1,4,7,\ldots\}$; the three classes are $[0],[1],[2]$.",
            "question": {
                "prompt": r"Congruence modulo 3 divides the integers into how many equivalence classes?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "two", "text": "2"},
                    {"id": "infinite", "text": "Infinitely many"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": "Right: one class per remainder 0, 1, 2.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-partial-order",
                },
                "two": {
                    "feedback": "Not quite: remainders modulo 3 are 0, 1 and 2.",
                    "remediation": "The classes correspond exactly to the possible remainders.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "equivalence-class-count",
                    "nextNodeId": "t3-equivalence",
                    "reexplainNodeId": "t3-equivalence-reexplain",
                },
                "infinite": {
                    "feedback": "Not quite: infinitely many integers, but only three classes.",
                    "remediation": r"Each class collects all integers with the same remainder; there are $n$ remainders modulo $n$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "equivalence-class-count",
                    "nextNodeId": "t3-equivalence",
                    "reexplainNodeId": "t3-equivalence-reexplain",
                },
            },
            "keywords": ["equivalence relation", "equivalence class", "partition", "congruence"],
            "choiceExplanations": {
                "three": "Correct: one per remainder.",
                "two": "Not quite: there are three remainders.",
                "infinite": "Not quite: finitely many classes, each infinite.",
            },
        },
        {
            "id": "t3-equivalence-reexplain",
            "kind": "reexplain",
            "conceptId": "equivalence-relation",
            "title": "Breaking it down: classes are grouped by remainder",
            "explanation": "Sort integers into boxes labelled by their remainder after division by n. Each box is one class, and there are n boxes.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Sort by remainder",
                    "content": r"Modulo 3: $7$ has remainder 1, so $7\in[1]$.",
                },
            ],
            "example": r"Modulo 5 there are 5 classes; $12\in[2]$ because $12=2\cdot5+2$.",
            "question": {
                "prompt": r"Modulo 5, which class contains 12?",
                "choices": [
                    {"id": "two", "text": r"$[2]$"},
                    {"id": "twelve", "text": r"$[12]$"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": r"Right: $12\equiv2\pmod5$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-partial-order",
                },
                "twelve": {
                    "feedback": r"Careful: classes are labelled by remainders $0$–$4$; $[12]=[2]$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "equivalence-class-count",
                    "nextNodeId": "t3-partial-order",
                },
            },
            "keywords": ["equivalence class", "remainder"],
            "choiceExplanations": {
                "two": "Correct: 12 mod 5 = 2.",
                "twelve": "Not quite: labels are canonical remainders.",
            },
        },
        {
            "id": "t3-partial-order",
            "conceptId": "partial-order",
            "title": "Partial orders describe hierarchy",
            "explanation": "A relation that is reflexive, antisymmetric and transitive orders elements without necessarily comparing every pair. Set containment is the standard example.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Comparable or not",
                    "content": r"In a partial order, $a$ and $b$ are comparable when $a\\le b$ or $b\\le a$. A **total order** makes every pair comparable. A **Hasse diagram** omits self-loops and transitive arrows.",
                },
                {
                    "kind": "formal",
                    "title": "Least versus minimal",
                    "content": "A least element is below everything; a minimal element has nothing strictly below it. There can be several minimal elements but at most one least element.",
                },
            ],
            "example": r"On $\{\varnothing,\{1\},\{2\},\{1,2\}\}$ under $\subseteq$, $\{1\}$ and $\{2\}$ are incomparable; $\varnothing$ is least.",
            "question": {
                "prompt": r"In a partial order, if $a\le b$ and $b\le a$, what follows?",
                "choices": [
                    {"id": "equal", "text": r"$a=b$"},
                    {"id": "incomparable", "text": r"$a$ and $b$ are incomparable"},
                    {"id": "minimal", "text": "Both are minimal but different"},
                ],
            },
            "outcomes": {
                "equal": {
                    "feedback": "Right: that is antisymmetry.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-representations",
                },
                "incomparable": {
                    "feedback": "Not quite: comparability means one direction holds; here both do.",
                    "remediation": r"Antisymmetry: two-way comparison forces equality.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "antisymmetry-meaning",
                    "nextNodeId": "t3-partial-order",
                    "reexplainNodeId": "t3-partial-order-reexplain",
                },
                "minimal": {
                    "feedback": "Not quite: distinct minimal elements need not compare, but here both comparisons hold.",
                    "remediation": r"If $a\le b$ and $b\le a$, antisymmetry gives $a=b$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "antisymmetry-meaning",
                    "nextNodeId": "t3-partial-order",
                    "reexplainNodeId": "t3-partial-order-reexplain",
                },
            },
            "keywords": ["partial order", "Hasse diagram", "total order", "minimal", "least"],
            "choiceExplanations": {
                "equal": "Correct: antisymmetry.",
                "incomparable": "Not quite: both directions hold, so they are comparable.",
                "minimal": "Not quite: two-way comparison collapses to equality.",
            },
        },
        {
            "id": "t3-partial-order-reexplain",
            "kind": "reexplain",
            "conceptId": "partial-order",
            "title": "Breaking it down: antisymmetry forbids distinct two-way pairs",
            "explanation": "In a partial order you may have a ≤ b or b ≤ a, but never both unless the elements are the same. Distinct elements can be incomparable, which is why it is only a *partial* order.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Containment",
                    "content": r"$A\subseteq B$ and $B\subseteq A$ implies $A=B$.",
                },
            ],
            "example": r"In divisibility, 2 | 6 but not 6 | 2: comparable. 2 and 3 divide neither way: incomparable.",
            "question": {
                "prompt": r"Under divisibility, are 4 and 6 comparable?",
                "choices": [
                    {"id": "no", "text": "No: neither divides the other."},
                    {"id": "yes", "text": "Yes: both are even."},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: 4 does not divide 6 and 6 does not divide 4.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-representations",
                },
                "yes": {
                    "feedback": "Careful: comparability under divisibility means one divides the other, not that they share a factor.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "antisymmetry-meaning",
                    "nextNodeId": "t3-representations",
                },
            },
            "keywords": ["partial order", "comparable"],
            "choiceExplanations": {
                "no": "Correct: neither divides the other.",
                "yes": "Not quite: sharing a factor is not comparability.",
            },
        },
        {
            "id": "t3-representations",
            "conceptId": "relation-operations",
            "title": "Matrices, digraphs, inverses, composition and closure",
            "explanation": "A finite relation can be drawn as a matrix or a directed graph. Operations on relations mirror operations on pairs: inverse reverses, composition chains, closure adds the missing pairs a property requires.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The operations",
                    "content": r"$R^{-1}=\{(b,a):(a,b)\in R\}$; $S\circ R=\{(a,c): \exists b,\ aRb\ \text{and}\ bSc\}$; the transitive closure adds $(a,c)$ whenever a path $a\to\cdots\to c$ exists.",
                },
            ],
            "example": r"For $R=\{(1,2),(2,3)\}$ the transitive closure adds $(1,3)$.",
            "question": {
                "prompt": r"For $R=\{(1,2),(2,3)\}$ on $\{1,2,3\}$, which pair must the transitive closure add?",
                "choices": [
                    {"id": "thirteen", "text": r"$(1,3)$"},
                    {"id": "thirtyone", "text": r"$(3,1)$"},
                    {"id": "nothing", "text": "Nothing: it is already transitive"},
                ],
            },
            "outcomes": {
                "thirteen": {
                    "feedback": r"Right: $1\to2\to3$ implies $1\to3$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "thirtyone": {
                    "feedback": r"Not quite: $(3,1)$ is not implied; the path goes $1\to2\to3$, not back.",
                    "remediation": r"Follow the arrows forward: from 1 you reach 2, and from 2 you reach 3.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "closure-direction",
                    "nextNodeId": "t3-representations",
                    "reexplainNodeId": "t3-representations-reexplain",
                },
                "nothing": {
                    "feedback": r"Not quite: $1$ and $3$ are connected by a two-step path but have no direct pair.",
                    "remediation": r"Transitivity requires the shortcut $(1,3)$ whenever $(1,2)$ and $(2,3)$ are present.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "closure-missing",
                    "nextNodeId": "t3-representations",
                    "reexplainNodeId": "t3-representations-reexplain",
                },
            },
            "keywords": ["inverse relation", "composition", "transitive closure", "matrix", "digraph"],
            "choiceExplanations": {
                "thirteen": r"Correct: $(1,3)$ is the shortcut.",
                "thirtyone": r"Not quite: $(3,1)$ is not a forward path.",
                "nothing": "Not quite: the chain needs its shortcut.",
            },
        },
        {
            "id": "t3-representations-reexplain",
            "kind": "reexplain",
            "conceptId": "relation-operations",
            "title": "Breaking it down: follow the arrows forward",
            "explanation": "A path is a chain of arrows in one direction. The transitive closure makes every reachable endpoint directly connected from the start.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two steps, one shortcut",
                    "content": r"$a\to b$ and $b\to c$ give the shortcut $a\to c$.",
                },
            ],
            "example": r"$R=\{(1,2),(2,3),(3,4)\}$: closure adds $(1,3),(2,4),(1,4)$.",
            "question": {
                "prompt": r"$R=\{(1,2),(2,3),(3,4)\}$: which pair is added first by transitivity from $2\to3\to4$?",
                "choices": [
                    {"id": "twentyfour", "text": r"$(2,4)$"},
                    {"id": "fortytwo", "text": r"$(4,2)$"},
                ],
            },
            "outcomes": {
                "twentyfour": {
                    "feedback": r"Right: $2\to3\to4$ gives $(2,4)$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "fortytwo": {
                    "feedback": r"Careful: paths go in the arrow direction, not backward.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "closure-direction",
                    "nextNodeId": None,
                },
            },
            "keywords": ["transitive closure"],
            "choiceExplanations": {
                "twentyfour": r"Correct: $(2,4)$.",
                "fortytwo": "Not quite: the path goes forward.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t3.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t3", **enc}, f, ensure_ascii=False)
    print("csc203-t3 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
