import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t7-sequence",
    "foundation": {
        "title": "Foundation: a recurrence is a recipe for a sequence",
        "explanation": "A recurrence expresses each term from earlier ones, so it needs initial conditions to start. Solving it means finding a closed form: a formula for the $n$th term that no longer refers to previous terms.",
        "sections": [
            {
                "kind": "formal",
                "title": "The pieces",
                "content": r"A recurrence is **linear** if it is a combination of previous terms with coefficients, **homogeneous** if there is no extra forcing term $f(n)$, and of **order** $k$ if it uses $a_{n-k}$.",
            },
            {
                "kind": "notation",
                "title": "Examples",
                "content": r"Arithmetic: $a_n=a_{n-1}+d$. Geometric: $a_n=ra_{n-1}$. Fibonacci: $F_n=F_{n-1}+F_{n-2}$. Hanoi: $H_n=2H_{n-1}+1$.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Recurrence versus closed form",
            "items": [
                {"label": "Recurrence", "content": r"$a_n=a_{n-1}+2$, $a_0=1$"},
                {"label": "Closed form", "content": r"$a_n=2n+1$"},
            ],
        },
        "keywords": ["recurrence relation", "initial conditions", "closed form", "sequence"],
    },
    "nodes": [
        {
            "id": "t7-sequence",
            "conceptId": "recurrence-definition",
            "title": "Initial conditions anchor the sequence",
            "explanation": "The recurrence says how to step; the initial conditions say where to start. Without them, many sequences satisfy the same rule.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Generate terms",
                    "content": r"With $F_0=0$, $F_1=1$ and $F_n=F_{n-1}+F_{n-2}$: $F_2=1$, $F_3=2$, $F_4=3$, $F_5=5$.",
                },
                {
                    "kind": "why",
                    "title": "Why base cases matter",
                    "content": r"The same rule with $F_0=1,F_1=1$ gives a different sequence. The rule alone does not determine the sequence.",
                },
            ],
            "example": r"$F_5=F_4+F_3=3+2=5$.",
            "question": {
                "prompt": r"$F_0=0$, $F_1=1$, $F_n=F_{n-1}+F_{n-2}$. What is $F_5$?",
                "choices": [
                    {"id": "five", "text": "5"},
                    {"id": "eight", "text": "8"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "five": {
                    "feedback": r"Right: $0,1,1,2,3,5$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-first-order",
                },
                "eight": {
                    "feedback": r"Not quite: 8 is $F_6$, one step too far.",
                    "remediation": r"Build the terms in order: $F_2=1,F_3=2,F_4=3,F_5=5$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "off-by-one-index",
                    "nextNodeId": "t7-sequence",
                    "reexplainNodeId": "t7-sequence-reexplain",
                },
                "three": {
                    "feedback": r"Not quite: 3 is $F_4$.",
                    "remediation": r"Each term uses the two before it; continue one step past $F_4$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "off-by-one-index",
                    "nextNodeId": "t7-sequence",
                    "reexplainNodeId": "t7-sequence-reexplain",
                },
            },
            "keywords": ["initial conditions", "Fibonacci", "sequence"],
            "choiceExplanations": {
                "five": r"Correct: $F_5=5$.",
                "eight": r"Not quite: that is $F_6$.",
                "three": r"Not quite: that is $F_4$.",
            },
        },
        {
            "id": "t7-sequence-reexplain",
            "kind": "reexplain",
            "conceptId": "recurrence-definition",
            "title": "Breaking it down: write the table, then step",
            "explanation": r"Make a table with $n$ and $a_n$ and fill it from the base cases upward. Each new row looks back exactly as many rows as the order of the recurrence.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One row at a time",
                    "content": r"$n$: 0 1 2 3 4 5; $F$: 0 1 1 2 3 5.",
                },
            ],
            "example": r"$H_1=1$, $H_n=2H_{n-1}+1$: $H_2=3$, $H_3=7$, $H_4=15$.",
            "question": {
                "prompt": r"$H_1=1$, $H_n=2H_{n-1}+1$. What is $H_3$?",
                "choices": [
                    {"id": "seven", "text": "7"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "seven": {
                    "feedback": r"Right: $H_2=3$, $H_3=7$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-first-order",
                },
                "three": {
                    "feedback": r"Careful: 3 is $H_2$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "off-by-one-index",
                    "nextNodeId": "t7-first-order",
                },
            },
            "keywords": ["sequence", "index"],
            "choiceExplanations": {
                "seven": "Correct: two steps from H1.",
                "three": "Not quite: that is one step.",
            },
        },
        {
            "id": "t7-first-order",
            "conceptId": "first-order",
            "title": "First-order linear: solve by a particular solution",
            "explanation": r"For $a_n=ca_{n-1}+K$ with $c\ne1$, try a constant particular solution $p$: $p=cp+K$ gives $p=K/(1-c)$. The general solution is $a_n=Ac^n+K/(1-c)$, and $A$ is set by the initial condition.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two stages",
                    "content": r"1. Homogeneous part $Ac^n$. 2. Particular constant $p=K/(1-c)$. 3. Fit $A$ with $a_0$.",
                },
            ],
            "example": r"$a_n=2a_{n-1}+5$, $a_0=1$: $p=5/(1-2)=-5$, so $a_n=A2^n-5$; $1=A-5$ gives $A=6$: $a_n=6\cdot2^n-5$.",
            "question": {
                "prompt": r"Solve $a_n=2a_{n-1}+5$, $a_0=1$.",
                "choices": [
                    {"id": "six-two-n", "text": r"$a_n=6\cdot2^n-5$"},
                    {"id": "five-two-n", "text": r"$a_n=5\cdot2^n+1$"},
                    {"id": "two-n-five", "text": r"$a_n=2^n+5$"},
                ],
            },
            "outcomes": {
                "six-two-n": {
                    "feedback": "Right: particular −5 plus homogeneous part fitted to the initial value.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-characteristic",
                },
                "five-two-n": {
                    "feedback": r"Not quite: check $n=0$: $5\cdot1+1=6\ne1$.",
                    "remediation": r"After finding the particular solution, use $a_0$ to solve for the homogeneous coefficient.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "skips-initial-condition",
                    "nextNodeId": "t7-first-order",
                    "reexplainNodeId": "t7-first-order-reexplain",
                },
                "two-n-five": {
                    "feedback": r"Not quite: that solves $a_n=2a_{n-1}$ with a shift, not the forcing $+5$.",
                    "remediation": r"The constant forcing changes the particular solution: $p=K/(1-c)=-5$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-forcing",
                    "nextNodeId": "t7-first-order",
                    "reexplainNodeId": "t7-first-order-reexplain",
                },
            },
            "keywords": ["first order", "particular solution", "homogeneous"],
            "choiceExplanations": {
                "six-two-n": r"Correct: $6\cdot2^n-5$.",
                "five-two-n": r"Not quite: $a_0$ would be 6.",
                "two-n-five": "Not quite: the forcing is ignored.",
            },
        },
        {
            "id": "t7-first-order-reexplain",
            "kind": "reexplain",
            "conceptId": "first-order",
            "title": "Breaking it down: find the steady particular value first",
            "explanation": "A constant forcing has a constant particular solution: the value that repeats under the rule. Solve p = cp + K, then fit the exponential part with the initial condition.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The fixed value",
                    "content": r"$p=2p+5\Rightarrow p=-5$: if the sequence ever reaches −5, it stays there.",
                },
            ],
            "example": r"$a_n=3a_{n-1}+2$, $a_0=0$: $p=2/(1-3)=-1$; $0=A-1\Rightarrow A=1$; $a_n=3^n-1$.",
            "question": {
                "prompt": r"$a_n=3a_{n-1}+2$: what is the constant particular solution?",
                "choices": [
                    {"id": "minus-one", "text": r"$-1$"},
                    {"id": "two", "text": r"$2$"},
                ],
            },
            "outcomes": {
                "minus-one": {
                    "feedback": r"Right: $p=2/(1-3)=-1$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-characteristic",
                },
                "two": {
                    "feedback": r"Careful: 2 is the forcing, not the fixed value: $2=3\cdot2+2$ is false.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignores-forcing",
                    "nextNodeId": "t7-characteristic",
                },
            },
            "keywords": ["particular solution"],
            "choiceExplanations": {
                "minus-one": "Correct: the fixed value.",
                "two": "Not quite: that is K.",
            },
        },
        {
            "id": "t7-characteristic",
            "conceptId": "characteristic-equation",
            "title": "Second order: the characteristic equation",
            "explanation": r"Assume $a_n=r^n$. Substituting into $a_n=c_1a_{n-1}+c_2a_{n-2}$ and dividing by $r^{n-2}$ gives $r^2-c_1r-c_2=0$. Its roots decide the form of the solution.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Signs matter",
                    "content": r"For $a_n=5a_{n-1}-6a_{n-2}$: $r^2-5r+6=0$, since $-c_2=-(-6)=+6$.",
                },
                {
                    "kind": "formal",
                    "title": "Distinct roots",
                    "content": r"$a_n=\alpha r_1^n+\beta r_2^n$, with $\alpha,\beta$ from the initial conditions.",
                },
            ],
            "example": r"$r^2-5r+6=(r-2)(r-3)$: $a_n=\alpha2^n+\beta3^n$. With $a_0=1,a_1=4$: $\alpha+\beta=1$, $2\alpha+3\beta=4$, so $\alpha=-1,\beta=2$.",
            "question": {
                "prompt": r"For $a_n=5a_{n-1}-6a_{n-2}$, what is the characteristic equation?",
                "choices": [
                    {"id": "correct", "text": r"$r^2-5r+6=0$"},
                    {"id": "plus", "text": r"$r^2+5r+6=0$"},
                    {"id": "swap", "text": r"$r^2-6r+5=0$"},
                ],
            },
            "outcomes": {
                "correct": {
                    "feedback": r"Right: $r^2-5r-(-6)=r^2-5r+6$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-repeated-root",
                },
                "plus": {
                    "feedback": r"Not quite: the coefficients enter with a minus sign: $r^2-c_1r-c_2$.",
                    "remediation": r"$a_n=5a_{n-1}-6a_{n-2}$ gives $r^2-5r+6=0$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "characteristic-sign",
                    "nextNodeId": "t7-characteristic",
                    "reexplainNodeId": "t7-characteristic-reexplain",
                },
                "swap": {
                    "feedback": "Not quite: 5 multiplies the $n-1$ term, so it is the coefficient of $r$, not the constant.",
                    "remediation": r"Match powers: $r^n$ term gives $r^2$, $a_{n-1}$ gives $r$, $a_{n-2}$ gives 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "characteristic-sign",
                    "nextNodeId": "t7-characteristic",
                    "reexplainNodeId": "t7-characteristic-reexplain",
                },
            },
            "keywords": ["characteristic equation", "second order", "roots"],
            "choiceExplanations": {
                "correct": "Correct: signs follow the subtraction form.",
                "plus": "Not quite: the signs are wrong.",
                "swap": "Not quite: coefficients are attached to the wrong powers.",
            },
        },
        {
            "id": "t7-characteristic-reexplain",
            "kind": "reexplain",
            "conceptId": "characteristic-equation",
            "title": "Breaking it down: substitute and divide",
            "explanation": r"Put $a_n=r^n$ into the recurrence: $r^n=c_1r^{n-1}+c_2r^{n-2}$. Divide every term by $r^{n-2}$ to get $r^2=c_1r+c_2$, then move everything left: $r^2-c_1r-c_2=0$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Do the division",
                    "content": r"$r^n/r^{n-2}=r^2$, $r^{n-1}/r^{n-2}=r$, $r^{n-2}/r^{n-2}=1$.",
                },
            ],
            "example": r"For $a_n=4a_{n-1}-4a_{n-2}$: $r^2-4r+4=0$.",
            "question": {
                "prompt": r"For $a_n=3a_{n-1}+10a_{n-2}$, the characteristic equation is:",
                "choices": [
                    {"id": "correct", "text": r"$r^2-3r-10=0$"},
                    {"id": "wrong", "text": r"$r^2+3r-10=0$"},
                ],
            },
            "outcomes": {
                "correct": {
                    "feedback": r"Right: $r^2-3r-10=(r-5)(r+2)$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-repeated-root",
                },
                "wrong": {
                    "feedback": r"Careful: $c_1=3$ enters as $-3$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "characteristic-sign",
                    "nextNodeId": "t7-repeated-root",
                },
            },
            "keywords": ["characteristic equation"],
            "choiceExplanations": {
                "correct": "Correct: subtract both terms.",
                "wrong": "Not quite: the sign of $c_1$ is wrong.",
            },
        },
        {
            "id": "t7-repeated-root",
            "conceptId": "repeated-root",
            "title": "Repeated root: multiply the second solution by n",
            "explanation": r"If the characteristic equation has a double root $r$, then $r^n$ and $nr^n$ are independent solutions, so $a_n=(\alpha+\beta n)r^n$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Why n?",
                    "content": r"A double root leaves only one exponential solution; trying $nr^n$ provides a second independent one, just as $n$ appears for the resonance case in non-homogeneous recurrences.",
                },
            ],
            "example": r"$a_n=4a_{n-1}-4a_{n-2}$, $a_0=1$, $a_1=4$: $r=2$ double; $a_n=(\alpha+\beta n)2^n$; $\alpha=1$, $(1+\beta)2=4\Rightarrow\beta=1$; $a_n=(n+1)2^n$.",
            "question": {
                "prompt": r"A characteristic equation has the double root $r=2$. Which form is the general solution?",
                "choices": [
                    {"id": "poly", "text": r"$(\alpha+\beta n)2^n$"},
                    {"id": "two-exp", "text": r"$\alpha2^n+\beta2^n$"},
                    {"id": "single", "text": r"$\alpha2^n$"},
                ],
            },
            "outcomes": {
                "poly": {
                    "feedback": "Right: the $n$ factor gives the second independent solution.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-master",
                },
                "two-exp": {
                    "feedback": r"Not quite: $\alpha2^n+\beta2^n$ is just $(\alpha+\beta)2^n$, one solution with a renamed constant.",
                    "remediation": r"For a repeated root, the second solution is $n\cdot r^n$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "repeated-root-no-n",
                    "nextNodeId": "t7-repeated-root",
                    "reexplainNodeId": "t7-repeated-root-reexplain",
                },
                "single": {
                    "feedback": "Not quite: a second-order recurrence needs two independent solutions to fit two initial conditions.",
                    "remediation": r"Use $(\alpha+\beta n)r^n$ so both constants are available.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "repeated-root-no-n",
                    "nextNodeId": "t7-repeated-root",
                    "reexplainNodeId": "t7-repeated-root-reexplain",
                },
            },
            "keywords": ["repeated root", "multiplicity"],
            "choiceExplanations": {
                "poly": "Correct: two independent solutions.",
                "two-exp": "Not quite: it collapses to one.",
                "single": "Not quite: it cannot fit two initial conditions.",
            },
        },
        {
            "id": "t7-repeated-root-reexplain",
            "kind": "reexplain",
            "conceptId": "repeated-root",
            "title": "Breaking it down: you need two independent pieces",
            "explanation": r"Two initial conditions require two independent solutions. When $r$ repeats, $r^n$ only supplies one; $nr^n$ supplies the other.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Independence",
                    "content": r"$r^n$ and $n r^n$ are not constant multiples of each other, so they count as two.",
                },
            ],
            "example": r"$r=3$ double: $a_n=(\alpha+\beta n)3^n$. With $a_0=1,a_1=6$: $\alpha=1$, $(1+\beta)3=6\Rightarrow\beta=1$.",
            "question": {
                "prompt": r"$a_n=6a_{n-1}-9a_{n-2}$, $a_0=1$, $a_1=6$. Which is $a_n$?",
                "choices": [
                    {"id": "correct", "text": r"$(n+1)3^n$"},
                    {"id": "wrong", "text": r"$3^n$"},
                ],
            },
            "outcomes": {
                "correct": {
                    "feedback": r"Right: $(n+1)3^n$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-master",
                },
                "wrong": {
                    "feedback": r"Careful: $3^n$ gives $a_1=3$, not 6.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "repeated-root-no-n",
                    "nextNodeId": "t7-master",
                },
            },
            "keywords": ["repeated root"],
            "choiceExplanations": {
                "correct": "Correct: fits both initial conditions.",
                "wrong": "Not quite: fails a1=6.",
            },
        },
        {
            "id": "t7-master",
            "conceptId": "master-theorem",
            "title": "Master Theorem: compare the forcing with n^(log_b a)",
            "explanation": r"For $T(n)=aT(n/b)+f(n)$, compare $f(n)$ with $n^{\log_ba}$. If $f$ is smaller, $T=\Theta(n^{\log_ba})$; if comparable, multiply by a log; if larger (with the regularity condition), $T=\Theta(f(n))$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The three cases",
                    "content": r"Case 1: $f=O(n^{\log_ba-\epsilon})$. Case 2: $f=\Theta(n^{\log_ba}\log^kn)$. Case 3: $f=\Omega(n^{\log_ba+\epsilon})$ and $af(n/b)\le cf(n)$ for some $c<1$.",
                },
            ],
            "example": r"$T(n)=2T(n/2)+n$: $\log_22=1$ and $f=n=\Theta(n^1)$, so case 2 with $k=0$: $T=\Theta(n\log n)$.",
            "question": {
                "prompt": r"Solve $T(n)=2T(n/2)+n$.",
                "choices": [
                    {"id": "nlogn", "text": r"$\Theta(n\log n)$"},
                    {"id": "n2", "text": r"$\Theta(n^2)$"},
                    {"id": "n", "text": r"$\Theta(n)$"},
                ],
            },
            "outcomes": {
                "nlogn": {
                    "feedback": r"Right: case 2 adds one log factor.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "n2": {
                    "feedback": r"Not quite: that would need $f(n)$ to dominate as $n^2$.",
                    "remediation": r"Compare $f=n$ with $n^{\log_22}=n$: they match, so case 2 applies.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "master-case-choice",
                    "nextNodeId": "t7-master",
                    "reexplainNodeId": "t7-master-reexplain",
                },
                "n": {
                    "feedback": r"Not quite: you still pay a log factor for $n$ levels of work.",
                    "remediation": r"Case 2 with $k=0$ gives $\Theta(n\log n)$, not $\Theta(n)$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "master-case-choice",
                    "nextNodeId": "t7-master",
                    "reexplainNodeId": "t7-master-reexplain",
                },
            },
            "keywords": ["Master Theorem", "divide and conquer", "complexity"],
            "choiceExplanations": {
                "nlogn": "Correct: case 2.",
                "n2": "Not quite: the forcing is not larger than the root power.",
                "n": "Not quite: the log factor is missing.",
            },
        },
        {
            "id": "t7-master-reexplain",
            "kind": "reexplain",
            "conceptId": "master-theorem",
            "title": "Breaking it down: compute log_b a first",
            "explanation": r"Always compute $n^{\log_ba}$ before reading the cases. Then compare the growth of $f(n)$ with it: smaller, equal (up to logs), or larger.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One comparison",
                    "content": r"$T(n)=4T(n/2)+n$: $\log_24=2$, and $f=n$ is smaller, so case 1 gives $\Theta(n^2)$.",
                },
            ],
            "example": r"$T(n)=T(n/2)+1$: $\log_21=0$, $f=1=\Theta(n^0)$, case 2: $\Theta(\log n)$.",
            "question": {
                "prompt": r"$T(n)=4T(n/2)+n$: which case?",
                "choices": [
                    {"id": "one", "text": r"Case 1: $\Theta(n^2)$"},
                    {"id": "two", "text": r"Case 2: $\Theta(n\log n)$"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": r"Right: $f=n$ is smaller than $n^2$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "two": {
                    "feedback": r"Careful: $\log_24=2$, not 1; $n$ is smaller than $n^2$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "master-case-choice",
                    "nextNodeId": None,
                },
            },
            "keywords": ["Master Theorem"],
            "choiceExplanations": {
                "one": "Correct: the root power dominates.",
                "two": "Not quite: the comparison is with n^2.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t7.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t7", **enc}, f, ensure_ascii=False)
    print("csc203-t7 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
