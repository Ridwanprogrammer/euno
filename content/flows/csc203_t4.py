import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t4-function-rule",
    "foundation": {
        "title": "Foundation: a function gives exactly one output per allowed input",
        "explanation": "A function is a rule paired with a domain: every allowed input gets exactly one output. Different inputs may share an output, but one input cannot produce two different outputs. The codomain is the declared output set; the range is what the rule actually reaches.",
        "sections": [
            {
                "kind": "formal",
                "title": "The three sets and the rule",
                "content": r"$f:A\to B$: $A$ is the domain, $B$ the codomain, and the range is $f(A)=\{f(a):a\in A\}\subseteq B$.",
            },
            {
                "kind": "notation",
                "title": "Notation",
                "content": r"$f(x)$ means the output for input $x$, not multiplication. $(f\circ g)(x)=f(g(x))$ applies $g$ first.",
            },
        ],
        "keywords": ["function", "domain", "codomain", "range", "mapping"],
    },
    "nodes": [
        {
            "id": "t4-function-rule",
            "conceptId": "function-definition",
            "title": "One input, one output",
            "explanation": "To test whether a pairing is a function, look for an input with two outputs. A missing output for some input also fails if that input is in the domain.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The two failure modes",
                    "content": r"A relation fails to be a function from $A$ to $B$ if some $a\in A$ has two outputs, or has no output at all.",
                },
            ],
            "example": r"From $\{1,2,3\}$: $\{(1,a),(2,b),(3,a)\}$ is a function; $\{(1,a),(1,b),(2,a)\}$ is not (input 1 has two outputs).",
            "question": {
                "prompt": r"Which relation from $\{1,2,3\}$ to $\{a,b\}$ is a function?",
                "choices": [
                    {"id": "good", "text": r"$\{(1,a),(2,b),(3,a)\}$"},
                    {"id": "two-out", "text": r"$\{(1,a),(1,b),(2,a)\}$"},
                    {"id": "missing", "text": r"$\{(1,a),(2,b)\}$"},
                ],
            },
            "outcomes": {
                "good": {
                    "feedback": "Right: every input has exactly one output (sharing a is allowed).",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-injective-surjective",
                },
                "two-out": {
                    "feedback": "Not quite: input 1 maps to both a and b.",
                    "remediation": r"A function may have different inputs share an output, but one input cannot have two outputs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "function-two-outputs",
                    "nextNodeId": "t4-function-rule",
                    "reexplainNodeId": "t4-function-rule-reexplain",
                },
                "missing": {
                    "feedback": "Not quite: input 3 has no output, so it is not a function on the full domain.",
                    "remediation": r"Every element of the domain must be assigned exactly one value.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "function-missing-input",
                    "nextNodeId": "t4-function-rule",
                    "reexplainNodeId": "t4-function-rule-reexplain",
                },
            },
            "keywords": ["function", "domain", "output"],
            "choiceExplanations": {
                "good": "Correct: one output per input.",
                "two-out": "Not quite: one input has two outputs.",
                "missing": "Not quite: one input is unassigned.",
            },
        },
        {
            "id": "t4-function-rule-reexplain",
            "kind": "reexplain",
            "conceptId": "function-definition",
            "title": "Breaking it down: check every input once",
            "explanation": "List the inputs in the domain and count the arrows leaving each. Exactly one arrow per input is required; zero or two is a failure.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count arrows",
                    "content": r"$\{(1,a),(1,b),(2,a)\}$: input 1 has two arrows → not a function.",
                },
            ],
            "example": r"$\{(1,a),(2,a),(3,a)\}$ is a function: three inputs, one arrow each, all to a.",
            "question": {
                "prompt": r"Is $\{(1,a),(2,b),(3,c),(1,d)\}$ from $\{1,2,3\}$ a function?",
                "choices": [
                    {"id": "no", "text": "No: input 1 has two outputs."},
                    {"id": "yes", "text": "Yes: every output is used."},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: one input, two arrows.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-injective-surjective",
                },
                "yes": {
                    "feedback": "Careful: using every output is irrelevant; the failure is input 1 having two outputs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "function-two-outputs",
                    "nextNodeId": "t4-injective-surjective",
                },
            },
            "keywords": ["function"],
            "choiceExplanations": {
                "no": "Correct: input 1 maps twice.",
                "yes": "Not quite: check inputs, not outputs.",
            },
        },
        {
            "id": "t4-injective-surjective",
            "conceptId": "injective-surjective",
            "title": "Injective, surjective, bijective",
            "explanation": r"Injective: no two inputs share an output. Surjective: every codomain value is reached. Bijective: both, which gives a perfect pairing between the sets.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Definitions",
                    "content": r"Injective: $x_1\ne x_2\Rightarrow f(x_1)\ne f(x_2)$. Surjective: for every $b\in B$ there is $a\in A$ with $f(a)=b$. Bijective: injective and surjective.",
                },
                {
                    "kind": "why",
                    "title": "Keep the tests separate",
                    "content": "A function can be injective but not surjective (e.g. $f:\\mathbb R\\to\\mathbb R$, $f(x)=e^x$), or surjective but not injective (e.g. $f(x)=x^2$ on $\\mathbb R\\to[0,\\infty)$).",
                },
            ],
            "example": r"$f:\{1,2,3\}\to\{a,b,c\}$ with $1\to a$, $2\to b$, $3\to b$: not injective (2 and 3 collide) and not surjective (c is missed).",
            "question": {
                "prompt": r"For $f:\{1,2,3\}\to\{a,b,c\}$ with $1\mapsto a$, $2\mapsto b$, $3\mapsto b$, which description is right?",
                "choices": [
                    {"id": "neither", "text": "Neither injective nor surjective"},
                    {"id": "bijective", "text": "Bijective"},
                    {"id": "injective", "text": "Injective but not surjective"},
                ],
            },
            "outcomes": {
                "neither": {
                    "feedback": "Right: 2 and 3 collide, and c is unreached.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-composition",
                },
                "bijective": {
                    "feedback": "Not quite: a bijection needs distinct outputs and all of the codomain covered.",
                    "remediation": r"Check injectivity by looking for collisions and surjectivity by checking each codomain value.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bijective-without-check",
                    "nextNodeId": "t4-injective-surjective",
                    "reexplainNodeId": "t4-injective-surjective-reexplain",
                },
                "injective": {
                    "feedback": "Not quite: two inputs share b, so it is not injective.",
                    "remediation": r"Injective means no collisions among outputs; here $f(2)=f(3)$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "injective-with-collision",
                    "nextNodeId": "t4-injective-surjective",
                    "reexplainNodeId": "t4-injective-surjective-reexplain",
                },
            },
            "keywords": ["injective", "surjective", "bijective", "one-to-one", "onto"],
            "choiceExplanations": {
                "neither": "Correct: collisions and a missed value.",
                "bijective": "Not quite: both properties fail.",
                "injective": "Not quite: 2 and 3 collide.",
            },
        },
        {
            "id": "t4-injective-surjective-reexplain",
            "kind": "reexplain",
            "conceptId": "injective-surjective",
            "title": "Breaking it down: inputs collide? outputs covered?",
            "explanation": "Injective is about the left side: no input is wasted on a duplicate output. Surjective is about the right side: every codomain element is hit at least once.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two separate questions",
                    "content": r"For $f:\{1,2\}\to\{a,b\}$, $1\to a$, $2\to a$: injective? no. Surjective? no ($b$ missed).",
                },
            ],
            "example": r"$f:\{1,2\}\to\{a\}$, both to $a$: surjective (only $a$ exists) but not injective.",
            "question": {
                "prompt": r"$f:\{1,2\}\to\{a\}$, $1\to a$, $2\to a$. Which property holds?",
                "choices": [
                    {"id": "surj", "text": "Surjective only"},
                    {"id": "both", "text": "Bijective"},
                ],
            },
            "outcomes": {
                "surj": {
                    "feedback": "Right: every codomain value is hit, but the inputs collide.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-composition",
                },
                "both": {
                    "feedback": "Careful: the collision means it is not injective.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "injective-with-collision",
                    "nextNodeId": "t4-composition",
                },
            },
            "keywords": ["injective", "surjective"],
            "choiceExplanations": {
                "surj": "Correct: surjective but not injective.",
                "both": "Not quite: injectivity fails.",
            },
        },
        {
            "id": "t4-composition",
            "conceptId": "composition",
            "title": "Composition applies one rule after another",
            "explanation": r"In $(g\circ f)(x)=g(f(x))$, $f$ acts first. Order matters: $g\circ f$ and $f\circ g$ are usually different. Composition is associative and preserves bijections.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Order and properties",
                    "content": r"$f(x)=x+1$, $g(x)=2x$: $(g\circ f)(x)=2(x+1)=2x+2$, while $(f\circ g)(x)=2x+1$. If $f$ and $g$ are bijections, so is $g\circ f$.",
                },
            ],
            "example": r"For $x=3$: $f(3)=4$, $g(4)=8$, so $(g\circ f)(3)=8$; $(f\circ g)(3)=f(6)=7$.",
            "question": {
                "prompt": r"$f(x)=x+1$, $g(x)=2x$: what is $(g\circ f)(x)$?",
                "choices": [
                    {"id": "twoxplus2", "text": r"$2x+2$"},
                    {"id": "twoxplus1", "text": r"$2x+1$"},
                    {"id": "xplus2", "text": r"$x+2$"},
                ],
            },
            "outcomes": {
                "twoxplus2": {
                    "feedback": r"Right: $g(f(x))=2(x+1)$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-inverse",
                },
                "twoxplus1": {
                    "feedback": r"Not quite: that is $(f\circ g)(x)$, the other order.",
                    "remediation": r"Inside out: apply $f$ first, then $g$ to the result.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-order",
                    "nextNodeId": "t4-composition",
                    "reexplainNodeId": "t4-composition-reexplain",
                },
                "xplus2": {
                    "feedback": r"Not quite: $g$ doubles, so the $+1$ is doubled too.",
                    "remediation": r"Substitute $f(x)$ into $g$: $g(u)=2u$ with $u=x+1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-order",
                    "nextNodeId": "t4-composition",
                    "reexplainNodeId": "t4-composition-reexplain",
                },
            },
            "keywords": ["composition", "associative", "order"],
            "choiceExplanations": {
                "twoxplus2": r"Correct: $2(x+1)$.",
                "twoxplus1": r"Not quite: that is $(f\circ g)$.",
                "xplus2": r"Not quite: the doubling applies to the whole $x+1$.",
            },
        },
        {
            "id": "t4-composition-reexplain",
            "kind": "reexplain",
            "conceptId": "composition",
            "title": "Breaking it down: the inside function runs first",
            "explanation": r"Read $(g\circ f)(x)$ from the inside: compute $f(x)$, then feed that value to $g$. Write $u=f(x)$ and substitute.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Name the middle value",
                    "content": r"$u=f(x)=x+1$, then $g(u)=2u=2(x+1)$.",
                },
            ],
            "example": r"$f(x)=x^2$, $g(x)=x+3$: $(g\circ f)(x)=x^2+3$.",
            "question": {
                "prompt": r"$f(x)=x^2$, $g(x)=x+3$: what is $(g\circ f)(x)$?",
                "choices": [
                    {"id": "x2plus3", "text": r"$x^2+3$"},
                    {"id": "xplus3sq", "text": r"$(x+3)^2$"},
                ],
            },
            "outcomes": {
                "x2plus3": {
                    "feedback": "Right: square first, then add 3.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-inverse",
                },
                "xplus3sq": {
                    "feedback": r"Careful: that is $(f\circ g)(x)$: add 3 first, then square.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-order",
                    "nextNodeId": "t4-inverse",
                },
            },
            "keywords": ["composition"],
            "choiceExplanations": {
                "x2plus3": "Correct: $g$ applied to $f(x)$.",
                "xplus3sq": "Not quite: that reverses the order.",
            },
        },
        {
            "id": "t4-inverse",
            "conceptId": "inverse-function",
            "title": "An inverse reverses a bijection",
            "explanation": r"$f^{-1}$ exists exactly when $f$ is bijective: a collision would leave the reverse rule unsure which input to return, and a missed codomain value would have no input at all.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The reversal identities",
                    "content": r"$f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$. To find the formula, solve $y=f(x)$ for $x$.",
                },
            ],
            "example": r"$f(x)=2x+1$ on $\mathbb R$: $y=2x+1\Rightarrow x=(y-1)/2$, so $f^{-1}(y)=(y-1)/2$.",
            "question": {
                "prompt": r"Which function $f:\mathbb R\to\mathbb R$ has an inverse?",
                "choices": [
                    {"id": "linear", "text": r"$f(x)=2x+1$"},
                    {"id": "square", "text": r"$f(x)=x^2$"},
                    {"id": "abs", "text": r"$f(x)=|x|$"},
                ],
            },
            "outcomes": {
                "linear": {
                    "feedback": "Right: the line is one-to-one and onto $\\mathbb R$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-cardinality",
                },
                "square": {
                    "feedback": r"Not quite: $x^2=(-x)^2$ collides, and negative outputs are missed.",
                    "remediation": r"An inverse needs a bijection: check for collisions and uncovered codomain values.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inverse-without-bijection",
                    "nextNodeId": "t4-inverse",
                    "reexplainNodeId": "t4-inverse-reexplain",
                },
                "abs": {
                    "feedback": r"Not quite: $|x|=|-x|$ collides.",
                    "remediation": r"$|\\cdot|$ is not injective on $\\mathbb R$, so it has no inverse there.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inverse-without-bijection",
                    "nextNodeId": "t4-inverse",
                    "reexplainNodeId": "t4-inverse-reexplain",
                },
            },
            "keywords": ["inverse function", "bijection"],
            "choiceExplanations": {
                "linear": "Correct: a bijection on R.",
                "square": "Not quite: not injective, not surjective onto R.",
                "abs": "Not quite: not injective.",
            },
        },
        {
            "id": "t4-inverse-reexplain",
            "kind": "reexplain",
            "conceptId": "inverse-function",
            "title": "Breaking it down: undo must be unambiguous",
            "explanation": "An inverse is a rule that undoes f. If two inputs give the same output, there is no unique thing to undo to; if an output is never produced, the inverse would have nothing to map it to.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Restrict to rescue",
                    "content": r"$x^2$ on $\mathbb R$ has no inverse, but on $[0,\infty)$ it is bijective with inverse $\sqrt y$.",
                },
            ],
            "example": r"$f(x)=x+5$ on $\mathbb Z$ has inverse $f^{-1}(y)=y-5$.",
            "question": {
                "prompt": r"$f(x)=x^2$ restricted to $[0,\infty)\to[0,\infty)$: does it have an inverse?",
                "choices": [
                    {"id": "yes", "text": r"Yes: $\sqrt y$"},
                    {"id": "no", "text": "No: squaring is never invertible."},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": "Right: on this domain it is a bijection.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-cardinality",
                },
                "no": {
                    "feedback": "Careful: restricting the domain removes the collision and covers the codomain.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inverse-without-bijection",
                    "nextNodeId": "t4-cardinality",
                },
            },
            "keywords": ["inverse", "restriction"],
            "choiceExplanations": {
                "yes": "Correct: the restriction is bijective.",
                "no": "Not quite: a suitable domain makes it invertible.",
            },
        },
        {
            "id": "t4-cardinality",
            "conceptId": "cardinality-comparison",
            "title": "Functions compare set sizes",
            "explanation": r"For finite sets: an injection $A\to B$ shows $|A|\le|B|$; a surjection shows $|A|\ge|B|$; a bijection shows $|A|=|B|$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Why",
                    "content": r"An injection gives each element of $A$ its own image in $B$, so $A$ cannot be larger. A surjection covers all of $B$, so $A$ cannot be smaller.",
                },
            ],
            "example": r"If $A$ has 3 elements and $B$ has 5, an injection $A\\to B$ exists but no bijection does.",
            "question": {
                "prompt": r"There is an injection from $A$ to $B$ but no surjection. For finite sets, what follows?",
                "choices": [
                    {"id": "smaller", "text": r"$|A|<|B|$"},
                    {"id": "larger", "text": r"$|A|>|B|$"},
                    {"id": "equal", "text": r"$|A|=|B|$"},
                ],
            },
            "outcomes": {
                "smaller": {
                    "feedback": "Right: injection gives ≤, and no surjection rules out equality.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "larger": {
                    "feedback": "Not quite: an injection cannot exist from a larger finite set into a smaller one.",
                    "remediation": r"Injection → $|A|\le|B|$; absence of surjection → not equal.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cardinality-direction",
                    "nextNodeId": "t4-cardinality",
                    "reexplainNodeId": "t4-cardinality-reexplain",
                },
                "equal": {
                    "feedback": "Not quite: equality would require a bijection, hence a surjection.",
                    "remediation": r"Equal finite sizes imply a bijection exists; here there is no surjection.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cardinality-direction",
                    "nextNodeId": "t4-cardinality",
                    "reexplainNodeId": "t4-cardinality-reexplain",
                },
            },
            "keywords": ["cardinality", "injection", "surjection", "bijection"],
            "choiceExplanations": {
                "smaller": "Correct: ≤ and not =.",
                "larger": "Not quite: injection rules that out.",
                "equal": "Not quite: equality needs a bijection.",
            },
        },
        {
            "id": "t4-cardinality-reexplain",
            "kind": "reexplain",
            "conceptId": "cardinality-comparison",
            "title": "Breaking it down: which direction does each map prove?",
            "explanation": "An injection assigns distinct seats in B to every element of A: B must be at least as big. A surjection covers every seat of B: A must be at least as big.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Seats",
                    "content": r"3 people, 5 seats: injection (each gets a distinct seat) but no surjection (2 seats empty) → $3<5$.",
                },
            ],
            "example": "5 people, 3 seats: surjection (all seats used) but no injection → 5 > 3.",
            "question": {
                "prompt": r"$|A|=4$, $|B|=4$: what map must exist?",
                "choices": [
                    {"id": "bij", "text": "A bijection"},
                    {"id": "inj", "text": "An injection but no bijection"},
                ],
            },
            "outcomes": {
                "bij": {
                    "feedback": "Right: equal finite sizes allow a bijection.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "inj": {
                    "feedback": "Careful: with equal sizes an injection is automatically a bijection.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cardinality-direction",
                    "nextNodeId": None,
                },
            },
            "keywords": ["cardinality"],
            "choiceExplanations": {
                "bij": "Correct: equal sizes.",
                "inj": "Not quite: equal finite sizes give a bijection.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t4.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t4", **enc}, f, ensure_ascii=False)
    print("csc203-t4 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
