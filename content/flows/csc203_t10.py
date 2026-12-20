import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t10-counting",
    "foundation": {
        "title": "Foundation: translate the problem before you calculate",
        "explanation": r"Exam questions describe a familiar structure in words and ask you to express it mathematically. Before computing, identify the objects, the rule connecting them, and what is being counted or proved. This workshop mixes sets and counting, relations, functions, logic and proof, recurrences, graphs and modular arithmetic.",
        "sections": [
            {
                "kind": "formal",
                "title": "The exam routine",
                "content": r"1. Rewrite the question using the exact definition of the requested object. 2. Record the domain, assumptions and restrictions before calculating. 3. Decide whether order matters, whether repetition is allowed, and whether cases overlap. 4. Show the key reasoning, not only a final number or label. 5. Test the result with a small example, a counterexample search, or an inverse operation.",
            },
            {
                "kind": "why",
                "title": "The toolkit",
                "content": r"Counting: product rule, blocks, complement. Relations: reflexive, symmetric, transitive. Functions: injective is about inputs, surjective about outputs. Logic: one counterexample refutes a universal claim, induction needs base and step, truth tables settle formulas. Graphs: $\sum\deg(v)=2|E|$. Modular: reduce before multiplying, then reduce again.",
            },
        ],
        "keywords": ["exam", "counting", "relations", "functions", "logic", "graphs", "modular arithmetic"],
    },
    "nodes": [
        {
            "id": "t10-counting",
            "conceptId": "counting-arrangements",
            "title": "Fix positions, make blocks, or count the complement",
            "explanation": r"Restrictions on arrangements are handled by fixing a position, gluing objects into a block, or counting the complement. Four students in a line: if Ada must be first, arrange the other three, $3!=6$. If Ada and Bola must stand together, treat them as one block: $3!$ orders of the block and the other two students, times $2$ internal swaps, gives $12$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Three moves",
                    "content": r"**Fix:** a required position removes one choice. **Block:** “together” glues objects, then multiply by internal arrangements. **Complement:** for “at least one”, count everything and subtract the “none” cases.",
                },
            ],
            "example": r"How many 5-character strings use distinct letters from A–Z? $26\cdot25\cdot24\cdot23\cdot22$.",
            "question": {
                "prompt": "Four distinct students stand in a line. Ada and Bola must stand together. How many orders are possible?",
                "choices": [
                    {"id": "twelve", "text": "12"},
                    {"id": "six", "text": "6"},
                    {"id": "twentyfour", "text": "24"},
                ],
            },
            "outcomes": {
                "twelve": {
                    "feedback": r"Right: $3!\cdot2=12$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-relations",
                },
                "six": {
                    "feedback": "Not quite: 6 counts the orders of the block and the other two students, but forgets that Ada and Bola can swap inside the block.",
                    "remediation": r"Block + 2 others: $3!$ orders; inside the block: $2$ orders. Multiply: $3!\cdot2=12$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "block-forgot-internal-order",
                    "nextNodeId": "t10-counting",
                    "reexplainNodeId": "t10-counting-reexplain",
                },
                "twentyfour": {
                    "feedback": "Not quite: 24 is the number of orders with no restriction at all.",
                    "remediation": r"The restriction reduces the count: glue Ada and Bola into one unit, giving 3 units, then $3!\cdot2=12$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "restriction-ignored",
                    "nextNodeId": "t10-counting",
                    "reexplainNodeId": "t10-counting-reexplain",
                },
            },
            "keywords": ["product rule", "block", "complement"],
            "choiceExplanations": {
                "twelve": "Correct: 3! orders times 2 swaps.",
                "six": "Not quite: forgot the internal swap.",
                "twentyfour": "Not quite: ignored the restriction.",
            },
        },
        {
            "id": "t10-counting-reexplain",
            "kind": "reexplain",
            "conceptId": "counting-arrangements",
            "title": "Breaking it down: a fixed position shrinks the problem",
            "explanation": r"If Ada must stand first, her position is decided: only the remaining three students are arranged, in $3!=6$ ways. Fixing consumes one slot and one object, so you count arrangements of what is left.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Fix one, arrange the rest",
                    "content": r"$n$ objects with one fixed: $(n-1)!$ orders. A block of 2 plus $n-2$ others: $(n-1)!\cdot2$.",
                },
            ],
            "example": r"Four students, Ada first: $3!=6$.",
            "question": {
                "prompt": "Ada must stand first. How many orders of all four students are there?",
                "choices": [
                    {"id": "six", "text": "6"},
                    {"id": "twentyfour", "text": "24"},
                ],
            },
            "outcomes": {
                "six": {
                    "feedback": "Right: arrange the remaining three.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-relations",
                },
                "twentyfour": {
                    "feedback": "Not quite: 24 ignores the restriction.",
                    "remediation": r"With Ada fixed first, only the other three move: $3!=6$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "restriction-ignored",
                    "nextNodeId": "t10-relations",
                },
            },
            "keywords": ["factorial", "fixed position"],
            "choiceExplanations": {
                "six": "Correct: 3!.",
                "twentyfour": "Not quite: 4! with no restriction.",
            },
        },
        {
            "id": "t10-relations",
            "conceptId": "relation-properties",
            "title": "Test each property with a witness",
            "explanation": r"A relation on $A$ is reflexive if $(a,a)$ is in it for every $a$, symmetric if $(x,y)$ implies $(y,x)$, and transitive if $(x,y)$ and $(y,z)$ imply $(x,z)$. For $xRy\iff\gcd(x,y)=1$ on $A=\{2,3,4,5,6\}$: it is symmetric because gcd is symmetric, not reflexive since $\gcd(2,2)=2$, and not transitive since $(2,3)$ and $(3,4)$ are in $R$ but $(2,4)$ is not.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The three tests",
                    "content": r"Reflexive: $\forall a,\ (a,a)\in R$. Symmetric: $(x,y)\in R\Rightarrow(y,x)\in R$. Transitive: $(x,y),(y,z)\in R\Rightarrow(x,z)\in R$. Equivalence relation = all three.",
                },
            ],
            "example": r"$R=\{(2,3),(3,2),(2,5),(5,2),\dots\}$ on $\{2,3,4,5,6\}$: symmetric, not reflexive, not transitive.",
            "question": {
                "prompt": r"For $A=\{2,3,4,5,6\}$ and $xRy\iff\gcd(x,y)=1$, which statement is true?",
                "choices": [
                    {"id": "sym", "text": "Symmetric, but neither reflexive nor transitive"},
                    {"id": "equiv", "text": "An equivalence relation"},
                    {"id": "trans", "text": "Transitive, but not symmetric"},
                ],
            },
            "outcomes": {
                "sym": {
                    "feedback": r"Right: $\gcd$ is symmetric, $(2,2)\notin R$, and $(2,3),(3,4)\in R$ with $(2,4)\notin R$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-functions",
                },
                "equiv": {
                    "feedback": "Not quite: an equivalence relation needs reflexivity and transitivity too.",
                    "remediation": r"Find the witnesses: $(2,2)\notin R$ (not reflexive) and $(2,3),(3,4)\in R$ but $(2,4)\notin R$ (not transitive).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "symmetric-means-equivalence",
                    "nextNodeId": "t10-relations",
                    "reexplainNodeId": "t10-relations-reexplain",
                },
                "trans": {
                    "feedback": r"Not quite: $\gcd(x,y)=\gcd(y,x)$, so the relation is symmetric.",
                    "remediation": r"Swapping a pair never changes the gcd, so $(x,y)\in R\Rightarrow(y,x)\in R$; transitivity is the property that fails.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "relation-properties-swapped",
                    "nextNodeId": "t10-relations",
                    "reexplainNodeId": "t10-relations-reexplain",
                },
            },
            "keywords": ["reflexive", "symmetric", "transitive", "equivalence relation"],
            "choiceExplanations": {
                "sym": "Correct: only symmetry holds.",
                "equiv": "Not quite: reflexivity and transitivity fail.",
                "trans": "Not quite: it is symmetric, and transitivity fails.",
            },
        },
        {
            "id": "t10-relations-reexplain",
            "kind": "reexplain",
            "conceptId": "relation-properties",
            "title": "Breaking it down: transitivity follows chains",
            "explanation": r"Transitivity is about chaining: if $x$ relates to $y$ and $y$ relates to $z$, then $x$ must relate to $z$. Here $2$ relates to $3$ (coprime) and $3$ relates to $4$ (coprime), but $2$ and $4$ share the factor 2, so $(2,4)$ is missing: the chain breaks.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Look for a broken chain",
                    "content": r"To disprove transitivity, find $x,y,z$ with $(x,y),(y,z)\in R$ but $(x,z)\notin R$.",
                },
            ],
            "example": r"$(2,3)$ and $(3,4)$ are in $R$; $(2,4)$ is not, since $\gcd(2,4)=2$.",
            "question": {
                "prompt": "Which two pairs show that R is not transitive?",
                "choices": [
                    {"id": "chain", "text": "(2,3) and (3,4), because (2,4) is missing"},
                    {"id": "reverse", "text": "(2,3) and (3,2), because the direction reverses"},
                ],
            },
            "outcomes": {
                "chain": {
                    "feedback": "Right: that is a broken chain.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-functions",
                },
                "reverse": {
                    "feedback": "Not quite: those two pairs show symmetry, not a failure of transitivity.",
                    "remediation": r"Transitivity needs a middle element: $(2,3)$ and $(3,4)$ chain through 3, and $(2,4)$ is missing.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "symmetry-confused-with-transitivity",
                    "nextNodeId": "t10-functions",
                },
            },
            "keywords": ["transitive", "counterexample"],
            "choiceExplanations": {
                "chain": "Correct: a missing link.",
                "reverse": "Not quite: that is symmetry.",
            },
        },
        {
            "id": "t10-functions",
            "conceptId": "function-properties",
            "title": "Injective asks about inputs, surjective about outputs",
            "explanation": r"For $f:X\to Y$: injective means no two inputs share an output; surjective means every element of $Y$ is hit; bijective means both, and exactly then an inverse exists. For $1\mapsto a$, $2\mapsto b$, $3\mapsto b$ from $\{1,2,3\}$ to $\{a,b,c\}$: the range is $\{a,b\}$, so it is not injective (2 and 3 collide) and not surjective ($c$ is missed).",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Keep the tests separate",
                    "content": r"Injective: $f(x_1)=f(x_2)\Rightarrow x_1=x_2$. Surjective: $\forall y\in Y\ \exists x,\ f(x)=y$. Bijective: both $\iff$ inverse exists.",
                },
            ],
            "example": r"$f(x)=e^x$ from $\mathbb R$ to $\mathbb R$ is injective but not surjective; $f(x)=x^2$ on $\mathbb R\to[0,\infty)$ is surjective but not injective.",
            "question": {
                "prompt": r"For $f:\{1,2,3\}\to\{a,b,c\}$ with $1\mapsto a$, $2\mapsto b$, $3\mapsto b$, which is true?",
                "choices": [
                    {"id": "neither", "text": "Neither injective nor surjective"},
                    {"id": "inj", "text": "Injective, but not surjective"},
                    {"id": "surj", "text": "Surjective, but not injective"},
                ],
            },
            "outcomes": {
                "neither": {
                    "feedback": r"Right: $b$ is hit twice and $c$ is missed.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-logic",
                },
                "inj": {
                    "feedback": "Not quite: injective would forbid 2 and 3 both mapping to b.",
                    "remediation": r"Two inputs share $b$, so it fails injectivity; and $c$ is never hit, so it also fails surjectivity.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "injective-confused-with-surjective",
                    "nextNodeId": "t10-functions",
                    "reexplainNodeId": "t10-functions-reexplain",
                },
                "surj": {
                    "feedback": "Not quite: surjective requires hitting c, which never happens.",
                    "remediation": r"Range is $\{a,b\}\ne\{a,b,c\}$: not surjective. And 2, 3 collide: not injective.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "surjective-judged-by-inputs",
                    "nextNodeId": "t10-functions",
                    "reexplainNodeId": "t10-functions-reexplain",
                },
            },
            "keywords": ["injective", "surjective", "bijective", "range"],
            "choiceExplanations": {
                "neither": "Correct: collision and a missed value.",
                "inj": "Not quite: 2 and 3 collide.",
                "surj": "Not quite: c is missed.",
            },
        },
        {
            "id": "t10-functions-reexplain",
            "kind": "reexplain",
            "conceptId": "function-properties",
            "title": "Breaking it down: surjective means every output appears",
            "explanation": r"Surjectivity is a statement about the codomain: each of $a$, $b$, $c$ must be some input's image. Currently the range is $\{a,b\}$, so $c$ is missing. Changing $3\mapsto c$ gives range $\{a,b,c\}$; changing $3\mapsto a$ still misses $c$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Cover the codomain",
                    "content": r"Surjective $\iff$ range $=$ codomain.",
                },
            ],
            "example": r"$1\mapsto a$, $2\mapsto b$, $3\mapsto c$ is surjective (though still not injective? it is both here).",
            "question": {
                "prompt": "Which change makes the function surjective?",
                "choices": [
                    {"id": "to-c", "text": "Change 3 ↦ c"},
                    {"id": "to-a", "text": "Change 3 ↦ a"},
                ],
            },
            "outcomes": {
                "to-c": {
                    "feedback": "Right: then every codomain element is hit.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-logic",
                },
                "to-a": {
                    "feedback": "Not quite: the range stays {a,b}, so c is still missed.",
                    "remediation": r"Check the codomain: only 3 ↦ c covers the missing element c.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "surjective-judged-by-inputs",
                    "nextNodeId": "t10-logic",
                },
            },
            "keywords": ["surjective", "range", "codomain"],
            "choiceExplanations": {
                "to-c": "Correct: covers c.",
                "to-a": "Not quite: c still missing.",
            },
        },
        {
            "id": "t10-logic",
            "conceptId": "logic-proof",
            "title": "Refute with one counterexample; prove with base and step",
            "explanation": r"A single counterexample refutes a universal claim: $n=41$ makes $n^2+n+41=41\cdot43$ composite. A proof by induction needs a base case and an explicit step. Truth tables decide tautologies, inference rules justify each line, and negating a quantifier flips it: $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Tools",
                    "content": r"Counterexample refutes $\forall$. Induction: base $+$ step. Truth table: all rows. Inference: modus ponens, modus tollens, disjunctive syllogism. Negation: $\forall\leftrightarrow\exists$ with the body negated.",
                },
            ],
            "example": r"Induction for $1+\cdots+n=n(n+1)/2$: base $n=1$; step $\frac{k(k+1)}2+(k+1)=\frac{(k+1)(k+2)}2$.",
            "question": {
                "prompt": r"To disprove “for every integer $n$, $n^2+n+41$ is prime”, what suffices?",
                "choices": [
                    {"id": "counter", "text": "One counterexample, e.g. n = 41"},
                    {"id": "check", "text": "Checking n = 1 to 40"},
                    {"id": "induct", "text": "A proof by induction"},
                ],
            },
            "outcomes": {
                "counter": {
                    "feedback": r"Right: at $n=41$ the value is $41\cdot43$, composite.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-mixed",
                },
                "check": {
                    "feedback": "Not quite: many confirming cases do not prove a universal claim.",
                    "remediation": r"One failure is enough: find $n$ with a factorization, such as $n=41$: $41^2+41+41=41\cdot43$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "examples-prove-universal",
                    "nextNodeId": "t10-logic",
                    "reexplainNodeId": "t10-logic-reexplain",
                },
                "induct": {
                    "feedback": "Not quite: induction proves claims that are true; here a counterexample exists.",
                    "remediation": r"Induction cannot prove a false universal claim; exhibit the failure $n=41$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "induction-for-disproof",
                    "nextNodeId": "t10-logic",
                    "reexplainNodeId": "t10-logic-reexplain",
                },
            },
            "keywords": ["counterexample", "induction", "truth table", "inference", "quantifier negation"],
            "choiceExplanations": {
                "counter": "Correct: one failure refutes.",
                "check": "Not quite: finite checks do not prove.",
                "induct": "Not quite: the claim is false.",
            },
        },
        {
            "id": "t10-logic-reexplain",
            "kind": "reexplain",
            "conceptId": "logic-proof",
            "title": "Breaking it down: a truth table is the ground truth",
            "explanation": r"$(p\to q)\land(q\to p)$ is true only when $p$ and $q$ have the same truth value: both true or both false. That is exactly $p\leftrightarrow q$, so the formula is a contingency, not a tautology. A tautology would be true in all four rows.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Four rows",
                    "content": r"$p=q=0$: 1; $p=0,q=1$: 0; $p=1,q=0$: 0; $p=q=1$: 1.",
                },
            ],
            "example": r"Take $p$: it rains, $q$: the ground is wet. The formula says the two statements are equivalent, which fails if a sprinkler ran.",
            "question": {
                "prompt": r"Is $(p\to q)\land(q\to p)$ a tautology?",
                "choices": [
                    {"id": "contingency", "text": "No: it is a contingency, equivalent to p ↔ q"},
                    {"id": "tautology", "text": "Yes: both implications hold"},
                ],
            },
            "outcomes": {
                "contingency": {
                    "feedback": "Right: rows 01 and 10 are false.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-mixed",
                },
                "tautology": {
                    "feedback": "Not quite: the two implications do not both hold in every row.",
                    "remediation": r"Test $p=0,q=1$: $p\to q$ is 1 but $q\to p$ is 0, so the conjunction is 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "biconditional-called-tautology",
                    "nextNodeId": "t10-mixed",
                },
            },
            "keywords": ["truth table", "tautology", "contingency", "biconditional"],
            "choiceExplanations": {
                "contingency": "Correct: it matches p ↔ q.",
                "tautology": "Not quite: not all rows are true.",
            },
        },
        {
            "id": "t10-mixed",
            "conceptId": "exam-mixed",
            "title": "Reduce before multiplying; count edges twice",
            "explanation": r"In modular questions reduce first: $17\cdot23\equiv2\cdot3=6\equiv1\pmod5$, and the final reduction matters. In graph questions each edge contributes 2 to the degree sum, so 9 edges give total degree 18 and an even number of odd-degree vertices. For recurrences like $F_n=F_{n-1}+F_{n-2}$, carry two initial values and expand backward.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Three quick checks",
                    "content": r"Modular: $(a b)\bmod n=((a\bmod n)(b\bmod n))\bmod n$. Graphs: $\sum\deg(v)=2|E|$. Recurrence: $F_n$ needs $F_0,F_1$ before expanding.",
                },
            ],
            "example": r"$38\equiv2\pmod{12}$; a graph with 9 edges has degree sum 18; $0,1,1,2,3,5,\dots$ for Fibonacci.",
            "question": {
                "prompt": r"Compute $17\cdot23\pmod5$.",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "six", "text": "6"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": r"Right: $2\cdot3=6\equiv1$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "six": {
                    "feedback": "Almost: 6 is congruent to the answer but not reduced modulo 5.",
                    "remediation": r"Residues mod 5 are $0$–$4$: reduce $6$ once more to $1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "forgot-final-reduction",
                    "nextNodeId": None,
                    "reexplainNodeId": "t10-mixed-reexplain",
                },
                "three": {
                    "feedback": r"Not quite: 3 is only $23$ reduced; the factor $17$ still contributes.",
                    "remediation": r"Reduce both factors: $17\equiv2$ and $23\equiv3$, so $2\cdot3=6\equiv1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "reduced-one-factor",
                    "nextNodeId": None,
                    "reexplainNodeId": "t10-mixed-reexplain",
                },
            },
            "keywords": ["modular reduction", "handshaking lemma", "recurrence"],
            "choiceExplanations": {
                "one": "Correct: fully reduced.",
                "six": "Not quite: not reduced.",
                "three": "Not quite: only one factor reduced.",
            },
        },
        {
            "id": "t10-mixed-reexplain",
            "kind": "reexplain",
            "conceptId": "exam-mixed",
            "title": "Breaking it down: a recurrence needs its initial values",
            "explanation": r"$F_n=F_{n-1}+F_{n-2}$ is a rule, not a closed formula: it can only produce terms once two starting values are known. With $F_0=0$ and $F_1=1$: $F_2=1$, $F_3=2$, $F_4=3$, $F_5=5$. Off-by-one on the index is the usual error.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Expand step by step",
                    "content": r"$0,1,1,2,3,5,8,\dots$: each term is the sum of the previous two.",
                },
            ],
            "example": r"$F_6=8$: one step further than $F_5=5$.",
            "question": {
                "prompt": r"With $F_0=0$ and $F_1=1$, what is $F_5$?",
                "choices": [
                    {"id": "five", "text": "5"},
                    {"id": "eight", "text": "8"},
                ],
            },
            "outcomes": {
                "five": {
                    "feedback": "Right: 0, 1, 1, 2, 3, 5.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "eight": {
                    "feedback": "Not quite: 8 is F6; you went one step too far.",
                    "remediation": r"Count from $F_0$: $F_2=1$, $F_3=2$, $F_4=3$, $F_5=5$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "fibonacci-index-shift",
                    "nextNodeId": None,
                },
            },
            "keywords": ["recurrence", "Fibonacci"],
            "choiceExplanations": {
                "five": "Correct: F5.",
                "eight": "Not quite: that is F6.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t10.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t10", **enc}, f, ensure_ascii=False)
    print("csc203-t10 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
