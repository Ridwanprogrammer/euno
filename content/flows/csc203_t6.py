import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t6-binomial-coefficient",
    "foundation": {
        "title": "Foundation: binomial coefficients count subsets, and identities count one thing twice",
        "explanation": "The number $\\binom nk$ counts $k$-element subsets of an $n$-element set. A combinatorial identity is not an arithmetic coincidence: both sides count the same collection in two different ways. That is the double-counting method that proves Pascal's rule, Vandermonde's identity, the hockey-stick identity and the binomial theorem itself.",
        "sections": [
            {
                "kind": "formal",
                "title": "The coefficient",
                "content": r"$\binom nk=\frac{n!}{k!(n-k)!}$ for $0\le k\le n$, and $\binom nk=0$ outside that range. Symmetry: $\binom nk=\binom n{n-k}$; boundary: $\binom n0=\binom nn=1$.",
            },
            {
                "kind": "why",
                "title": "The double-counting mantra",
                "content": "To prove A = B, find one set S, show A counts S one way and B counts S another. Since both count the same thing, A = B.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "One number, many meanings",
            "items": [
                {"label": "Subsets", "content": r"$\binom nk$ = $k$-subsets of an $n$-set"},
                {"label": "Committee", "content": r"$\binom nk$ = committees of size $k$"},
                {"label": "Binomial", "content": "Coefficient of $x^{n-k}y^k$ in $(x+y)^n$"},
            ],
        },
        "keywords": ["binomial coefficient", "combinatorial identity", "double counting", "binomial theorem"],
    },
    "nodes": [
        {
            "id": "t6-binomial-coefficient",
            "conceptId": "binomial-coefficient",
            "title": "The coefficient counts subsets, not arrangements",
            "explanation": r"$\binom nk$ answers “how many groups of $k$?” where order inside the group does not matter. Arrangements are counted by $P(n,k)=k!\binom nk$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Choose, then order",
                    "content": r"$P(n,k)=\frac{n!}{(n-k)!}$ orders $k$ objects; each unordered group was counted $k!$ times, so $\binom nk=P(n,k)/k!$.",
                },
            ],
            "example": r"$\binom52=10$: the 2-element subsets of a 5-set. $P(5,2)=20$: the ordered pairs.",
            "question": {
                "prompt": r"$\binom52$ counts which objects?",
                "choices": [
                    {"id": "subsets", "text": "2-element subsets of a 5-element set"},
                    {"id": "arrangements", "text": "Ordered arrangements of 2 from 5"},
                    {"id": "five-subsets", "text": "5-element subsets of a 2-element set"},
                ],
            },
            "outcomes": {
                "subsets": {
                    "feedback": "Right: unordered selections.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-pascal",
                },
                "arrangements": {
                    "feedback": r"Not quite: that is $P(5,2)=20$.",
                    "remediation": r"Divide the arrangements by $2!$ because each pair was counted in two orders.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "coefficient-vs-permutation",
                    "nextNodeId": "t6-binomial-coefficient",
                    "reexplainNodeId": "t6-binomial-coefficient-reexplain",
                },
                "five-subsets": {
                    "feedback": r"Not quite: the roles are swapped; $\binom52$ chooses 2 from 5.",
                    "remediation": r"$\binom nk$: $n$ is the pool size, $k$ the group size.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "coefficient-vs-permutation",
                    "nextNodeId": "t6-binomial-coefficient",
                    "reexplainNodeId": "t6-binomial-coefficient-reexplain",
                },
            },
            "keywords": ["binomial coefficient", "subset", "permutation"],
            "choiceExplanations": {
                "subsets": "Correct: choose 2 from 5.",
                "arrangements": r"Not quite: that is $P(5,2)$.",
                "five-subsets": "Not quite: the indices are reversed.",
            },
        },
        {
            "id": "t6-binomial-coefficient-reexplain",
            "kind": "reexplain",
            "conceptId": "binomial-coefficient",
            "title": "Breaking it down: order the group, then forget the order",
            "explanation": r"Arranging $k$ chosen objects has $k!$ orders, so each unordered group appears $k!$ times in $P(n,k)$. Divide to forget the order.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Small case",
                    "content": r"$\{a,b\}$ appears as $ab$ and $ba$: $P(5,2)=20$ divided by $2!=10$.",
                },
            ],
            "example": r"3-person committees from 6: $P(6,3)/3!=120/6=20$.",
            "question": {
                "prompt": r"$P(6,3)=120$ arrangements. How many 3-element subsets?",
                "choices": [
                    {"id": "twenty", "text": "20"},
                    {"id": "hundredtwenty", "text": "120"},
                ],
            },
            "outcomes": {
                "twenty": {
                    "feedback": r"Right: $120/3!=20$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-pascal",
                },
                "hundredtwenty": {
                    "feedback": "Careful: divide by the 3! orders of each subset.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "coefficient-vs-permutation",
                    "nextNodeId": "t6-pascal",
                },
            },
            "keywords": ["combination"],
            "choiceExplanations": {
                "twenty": r"Correct: $C(6,3)=20$.",
                "hundredtwenty": r"Not quite: that is $P(6,3)$.",
            },
        },
        {
            "id": "t6-pascal",
            "conceptId": "pascal-rule",
            "title": "Pascal's rule comes from one element's two fates",
            "explanation": r"To choose $k$ from $n$, fix one element $x$. Either $x$ is chosen (then choose $k-1$ from the other $n-1$) or it is not (choose all $k$ from the other $n-1$). The two cases are disjoint and cover everything.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The identity",
                    "content": r"$\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}$ for $1\le k\le n-1$.",
                },
            ],
            "example": r"$\binom42=\binom31+\binom32=3+3=6$.",
            "question": {
                "prompt": "Which case split proves Pascal's rule?",
                "choices": [
                    {"id": "fixed", "text": "Fix one element and split on whether it is in the chosen set"},
                    {"id": "parity", "text": "Split on whether the elements are even or odd"},
                    {"id": "order", "text": "Split on whether order matters"},
                ],
            },
            "outcomes": {
                "fixed": {
                    "feedback": "Right: in or out, and the cases are disjoint.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-binomial-theorem",
                },
                "parity": {
                    "feedback": "Not quite: parity is not what the two terms on the right distinguish.",
                    "remediation": r"The right side has $n-1$: one element was fixed and removed from both terms.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pascal-split",
                    "nextNodeId": "t6-pascal",
                    "reexplainNodeId": "t6-pascal-reexplain",
                },
                "order": {
                    "feedback": "Not quite: binomial coefficients already ignore order.",
                    "remediation": r"The split is on one fixed element being included or excluded.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pascal-split",
                    "nextNodeId": "t6-pascal",
                    "reexplainNodeId": "t6-pascal-reexplain",
                },
            },
            "keywords": ["Pascal's rule", "Pascal's triangle", "double counting"],
            "choiceExplanations": {
                "fixed": "Correct: include or exclude one element.",
                "parity": "Not quite: that is not the split.",
                "order": "Not quite: order is already factored out.",
            },
        },
        {
            "id": "t6-pascal-reexplain",
            "kind": "reexplain",
            "conceptId": "pascal-rule",
            "title": "Breaking it down: two disjoint cases cover all subsets",
            "explanation": r"Every $k$-subset either contains $x$ or does not. If it contains $x$, the remaining $k-1$ come from the other $n-1$ elements. If not, all $k$ come from the other $n-1$. No subset is in both cases.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count each case",
                    "content": r"Contains $x$: $\binom{n-1}{k-1}$. Excludes $x$: $\binom{n-1}{k}$. Sum them.",
                },
            ],
            "example": r"$\binom52$: contains element 1 → $\binom41=4$; excludes 1 → $\binom42=6$; total 10.",
            "question": {
                "prompt": r"$\binom51$ splits as which sum?",
                "choices": [
                    {"id": "sum", "text": r"$\binom40+\binom41$"},
                    {"id": "other", "text": r"$\binom50+\binom51$"},
                ],
            },
            "outcomes": {
                "sum": {
                    "feedback": r"Right: $1+4=5$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-binomial-theorem",
                },
                "other": {
                    "feedback": r"Careful: the top index drops by 1 in both terms.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pascal-split",
                    "nextNodeId": "t6-binomial-theorem",
                },
            },
            "keywords": ["Pascal's rule"],
            "choiceExplanations": {
                "sum": "Correct: the two cases.",
                "other": "Not quite: that keeps the original top index.",
            },
        },
        {
            "id": "t6-binomial-theorem",
            "conceptId": "binomial-theorem",
            "title": "The binomial theorem expands (x+y)^n",
            "explanation": r"$(x+y)^n=\sum_{k=0}^n\binom nk x^{n-k}y^k$: from $n$ factors, choose which $k$ contribute $y$, and there are $\binom nk$ ways. Setting $x=y=1$ gives $2^n=\sum_k\binom nk$, the total number of subsets.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Useful specialisations",
                    "content": r"$x=y=1$: $2^n$. $x=1,y=-1$: $0=\sum(-1)^k\binom nk$ for $n>0$. $x=1,y=2$: $3^n$.",
                },
            ],
            "example": r"Coefficient of $x^5$ in $(2x-3)^7$: need a term $(2x)^{7-k}(-3)^k$ with $7-k=5$, so $k=2$: $\binom72 2^5(-3)^2=21\cdot32\cdot9=6048$.",
            "question": {
                "prompt": r"What is the coefficient of $x^5$ in $(2x-3)^7$?",
                "choices": [
                    {"id": "six", "text": "6048"},
                    {"id": "neg", "text": "−20412"},
                    {"id": "small", "text": "189"},
                ],
            },
            "outcomes": {
                "six": {
                    "feedback": r"Right: $\binom72 2^5(-3)^2=6048$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-double-counting",
                },
                "neg": {
                    "feedback": r"Not quite: that uses $k=5$ instead of $k=2$. Match the exponent: $7-k=5$.",
                    "remediation": r"Set $7-k=5$, so $k=2$, then take $\binom72(2)^{5}(-3)^{2}$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "binomial-term-index",
                    "nextNodeId": "t6-binomial-theorem",
                    "reexplainNodeId": "t6-binomial-theorem-reexplain",
                },
                "small": {
                    "feedback": r"Not quite: that omits the $2^5$ factor from $(2x)^5$.",
                    "remediation": r"$(2x)^5$ contributes $2^5=32$, not 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "binomial-term-index",
                    "nextNodeId": "t6-binomial-theorem",
                    "reexplainNodeId": "t6-binomial-theorem-reexplain",
                },
            },
            "keywords": ["binomial theorem", "coefficient", "special case"],
            "choiceExplanations": {
                "six": r"Correct: $21\cdot32\cdot9=6048$.",
                "neg": r"Not quite: that is the $k=5$ term.",
                "small": r"Not quite: the $(2x)^5$ factor was dropped.",
            },
        },
        {
            "id": "t6-binomial-theorem-reexplain",
            "kind": "reexplain",
            "conceptId": "binomial-theorem",
            "title": "Breaking it down: match the exponent first",
            "explanation": r"Write the general term $\binom nk x^{n-k}y^k$. Set the power of $x$ equal to the target, solve for $k$, then compute the whole term.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "General term",
                    "content": r"For $(2x-3)^7$: term $=\binom7k(2x)^{7-k}(-3)^k$. Want $7-k=5\Rightarrow k=2$.",
                },
            ],
            "example": r"Constant term of $(x+2)^4$: want $4-k=0\Rightarrow k=4$: $\binom44 2^4=16$.",
            "question": {
                "prompt": r"Constant term of $(x+2)^4$?",
                "choices": [
                    {"id": "sixteen", "text": "16"},
                    {"id": "one", "text": "1"},
                ],
            },
            "outcomes": {
                "sixteen": {
                    "feedback": r"Right: $k=4$ leaves $2^4=16$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-double-counting",
                },
                "one": {
                    "feedback": r"Careful: $x^0$ occurs when $k=4$, but the $2^k$ factor remains.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "binomial-term-index",
                    "nextNodeId": "t6-double-counting",
                },
            },
            "keywords": ["general term"],
            "choiceExplanations": {
                "sixteen": "Correct: $2^4$.",
                "one": "Not quite: the coefficient is not 1.",
            },
        },
        {
            "id": "t6-double-counting",
            "conceptId": "double-counting",
            "title": "Vandermonde counts a mixed group by conditioning",
            "explanation": r"$\binom{m+n}{r}=\sum_k\binom mk\binom n{r-k}$: choose $r$ people from $m$ men and $n$ women. The right side conditions on $k$, the number of men chosen.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The two counts",
                    "content": r"Left: choose $r$ directly from $m+n$. Right: choose $k$ men and $r-k$ women, then sum over all possible $k$.",
                },
                {
                    "kind": "why",
                    "title": "A template for many identities",
                    "content": "Split the set into two parts and condition on how many come from one part. The same idea proves the hockey-stick identity with a different split.",
                },
            ],
            "example": r"$\binom{2+3}{2}=\binom20\binom32+\binom21\binom31+\binom22\binom30=3+6+1=10=\binom52$.",
            "question": {
                "prompt": "In the Vandermonde proof, the sum is indexed by…",
                "choices": [
                    {"id": "men", "text": "the number $k$ of men chosen"},
                    {"id": "order", "text": "the order in which people are chosen"},
                    {"id": "tallest", "text": "the tallest person chosen"},
                ],
            },
            "outcomes": {
                "men": {
                    "feedback": "Right: condition on the split between the two parts.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-hockey-stick",
                },
                "order": {
                    "feedback": "Not quite: subsets are unordered, so there is no order to index.",
                    "remediation": r"Condition on how many come from the first part: $k$ men, $r-k$ women.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vandermonde-index",
                    "nextNodeId": "t6-double-counting",
                    "reexplainNodeId": "t6-double-counting-reexplain",
                },
                "tallest": {
                    "feedback": "Not quite: the index is a count, not a particular person.",
                    "remediation": r"Sum over the possible numbers of men: $k=0,\ldots,r$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vandermonde-index",
                    "nextNodeId": "t6-double-counting",
                    "reexplainNodeId": "t6-double-counting-reexplain",
                },
            },
            "keywords": ["Vandermonde identity", "double counting"],
            "choiceExplanations": {
                "men": "Correct: condition on the number from one part.",
                "order": "Not quite: subsets are unordered.",
                "tallest": "Not quite: the index counts, it does not name.",
            },
        },
        {
            "id": "t6-double-counting-reexplain",
            "kind": "reexplain",
            "conceptId": "double-counting",
            "title": "Breaking it down: split the set, then sum over the split",
            "explanation": "Any $r$-subset has some number $k$ of elements from the first part. Group all $r$-subsets by that $k$: the groups are disjoint and cover everything, so add their sizes.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One group at a time",
                    "content": r"For a fixed $k$: $\binom mk$ ways to pick the men, $\binom n{r-k}$ for the women.",
                },
            ],
            "example": r"$m=n=2$, $r=2$: $k=0,1,2$ gives $1+4+1=6=\binom42$.",
            "question": {
                "prompt": r"$m=n=2$, $r=1$: which sum does Vandermonde give?",
                "choices": [
                    {"id": "sum", "text": r"$\binom20\binom21+\binom21\binom20=2+2=4$"},
                    {"id": "wrong", "text": r"$\binom21\binom21=4$"},
                ],
            },
            "outcomes": {
                "sum": {
                    "feedback": r"Right: $4=\binom41$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-hockey-stick",
                },
                "wrong": {
                    "feedback": "Careful: you must sum over every possible k, k=0 and k=1 here.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vandermonde-index",
                    "nextNodeId": "t6-hockey-stick",
                },
            },
            "keywords": ["Vandermonde"],
            "choiceExplanations": {
                "sum": "Correct: sum over k.",
                "wrong": "Not quite: one k is not enough.",
            },
        },
        {
            "id": "t6-hockey-stick",
            "conceptId": "hockey-stick",
            "title": "Hockey-stick adds a diagonal of Pascal's triangle",
            "explanation": r"$\sum_{i=r}^n\binom ir=\binom{n+1}{r+1}$: among the $(r+1)$-subsets of $\{1,\ldots,n+1\}$, classify by the largest chosen element $i+1$; then the other $r$ come from $\{1,\ldots,i\}$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The identity",
                    "content": r"$\binom rr+\binom{r+1}r+\cdots+\binom nr=\binom{n+1}{r+1}$.",
                },
            ],
            "example": r"$\binom22+\binom32+\binom42=1+3+6=10=\binom53$.",
            "question": {
                "prompt": "The hockey-stick identity sums…",
                "choices": [
                    {"id": "diagonal", "text": "a diagonal of Pascal's triangle"},
                    {"id": "row", "text": "a single row of Pascal's triangle"},
                    {"id": "alternating", "text": "an alternating row"},
                ],
            },
            "outcomes": {
                "diagonal": {
                    "feedback": r"Right: fixed lower index $r$, upper index increasing.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "row": {
                    "feedback": r"Not quite: a row has fixed upper index; the sum of one row is $2^n$.",
                    "remediation": r"Hockey-stick keeps the lower index fixed: $\binom ir$ with $i$ increasing.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "hockey-stick-row",
                    "nextNodeId": "t6-hockey-stick",
                    "reexplainNodeId": "t6-hockey-stick-reexplain",
                },
                "alternating": {
                    "feedback": "Not quite: alternating sums involve $(-1)^k$, a different identity.",
                    "remediation": r"Hockey-stick is a plain sum along a diagonal.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "hockey-stick-row",
                    "nextNodeId": "t6-hockey-stick",
                    "reexplainNodeId": "t6-hockey-stick-reexplain",
                },
            },
            "keywords": ["hockey-stick identity", "Pascal's triangle"],
            "choiceExplanations": {
                "diagonal": "Correct: a diagonal.",
                "row": "Not quite: that is a row sum.",
                "alternating": "Not quite: no alternating sign here.",
            },
        },
        {
            "id": "t6-hockey-stick-reexplain",
            "kind": "reexplain",
            "conceptId": "hockey-stick",
            "title": "Breaking it down: classify by the largest element",
            "explanation": r"Every $(r+1)$-subset of $\{1,\ldots,n+1\}$ has a unique largest element. If that element is $i+1$, the rest is an $r$-subset of $\{1,\ldots,i\}$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Partition by the maximum",
                    "content": r"Largest $=i+1$: $\binom ir$ subsets. Summing over $i=r,\ldots,n$ gives all $(r+1)$-subsets: $\binom{n+1}{r+1}$.",
                },
            ],
            "example": r"$r=1$: $1+2+3=6=\binom42$.",
            "question": {
                "prompt": r"$r=1$, $n=4$: what is $\binom11+\binom21+\binom31+\binom41$?",
                "choices": [
                    {"id": "ten", "text": r"$10=\binom52$"},
                    {"id": "five", "text": r"$5=\binom51$"},
                ],
            },
            "outcomes": {
                "ten": {
                    "feedback": r"Right: $1+2+3+4=10$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "five": {
                    "feedback": r"Careful: sum all four terms: $1+2+3+4=10$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "hockey-stick-row",
                    "nextNodeId": None,
                },
            },
            "keywords": ["hockey-stick"],
            "choiceExplanations": {
                "ten": "Correct: the diagonal sums to 10.",
                "five": "Not quite: that drops terms.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t6.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t6", **enc}, f, ensure_ascii=False)
    print("csc203-t6 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
