import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t9-congruence",
    "foundation": {
        "title": "Foundation: modular arithmetic is arithmetic on a circle",
        "explanation": r"Instead of an infinite number line, modular arithmetic wraps around at a fixed modulus $n$: a clock with $n$ hours labelled $0$ to $n-1$. Two integers are congruent modulo $n$ when they land on the same position, and every operation can be done on positions instead of full numbers.",
        "sections": [
            {
                "kind": "formal",
                "title": "Congruence and residues",
                "content": r"$a\equiv b\pmod n\iff n\mid(a-b)\iff a\bmod n=b\bmod n$. Congruence is an equivalence relation, so $\mathbb Z$ splits into $n$ residue classes $[0],\dots,[n-1]$. If $a\equiv b$ and $c\equiv d\pmod n$ then $a+c\equiv b+d$, $a-c\equiv b-d$ and $ac\equiv bd\pmod n$.",
            },
            {
                "kind": "why",
                "title": "The circle picture",
                "content": r"Addition walks clockwise, subtraction counter-clockwise, multiplication is repeated walking. An inverse is the walk that undoes another walk, CRT aligns several circles, and Fermat/Euler say a walk eventually returns to 1. RSA, hashing and checksums all live here.",
            },
        ],
        "keywords": ["modulus", "congruence", "residue", "inverse", "CRT", "Fermat", "Euler"],
    },
    "nodes": [
        {
            "id": "t9-congruence",
            "conceptId": "congruence-properties",
            "title": "Congruence is equality of remainders",
            "explanation": r"$a\equiv b\pmod n$ means $n\mid a-b$, equivalently $a$ and $b$ leave the same remainder on division by $n$. Congruence is reflexive, symmetric and transitive, and it is compatible with addition, subtraction, multiplication and powers: congruent inputs always give congruent outputs.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "What transfers",
                    "content": r"If $a\equiv b$ and $c\equiv d\pmod n$: $a+c\equiv b+d$, $a-c\equiv b-d$, $ac\equiv bd$, and $a^k\equiv b^k$. Division does not transfer automatically.",
                },
                {
                    "kind": "why",
                    "title": "Why we reduce",
                    "content": r"Because the operations are compatible, you may replace any number by its residue at any step: this keeps computations small without changing the answer.",
                },
            ],
            "example": r"$17\equiv5\pmod{12}$, $-3\equiv9\pmod{12}$, and $100\equiv1\pmod{11}$.",
            "question": {
                "prompt": r"If $a\equiv b\pmod n$ and $c\equiv d\pmod n$, which statement is always true?",
                "choices": [
                    {"id": "product", "text": r"$ac\equiv bd\pmod n$"},
                    {"id": "quotient", "text": r"$a/c\equiv b/d\pmod n$"},
                    {"id": "pow", "text": r"$a^c\equiv b^d\pmod n$"},
                ],
            },
            "outcomes": {
                "product": {
                    "feedback": "Right: multiplication is compatible with congruence.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-inverse",
                },
                "quotient": {
                    "feedback": "Not quite: division is only valid when the divisor is invertible modulo n.",
                    "remediation": r"$2\equiv8\pmod 6$ and $2\equiv8$, but dividing by 2 gives $1$ versus $4$, which differ mod 6. Division needs $\gcd(c,n)=1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "division-always-compatible",
                    "nextNodeId": "t9-congruence",
                    "reexplainNodeId": "t9-congruence-reexplain",
                },
                "pow": {
                    "feedback": "Not quite: the exponents are not being replaced by congruent values in the right way.",
                    "remediation": r"The safe rule is $a^k\equiv b^k$ for the same exponent $k$; replacing the exponent too requires $\gcd(a,n)=1$ (Euler).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "exponent-not-compatible",
                    "nextNodeId": "t9-congruence",
                    "reexplainNodeId": "t9-congruence-reexplain",
                },
            },
            "keywords": ["congruence", "equivalence relation", "arithmetic compatibility"],
            "choiceExplanations": {
                "product": "Correct: multiply the two congruences.",
                "quotient": "Not quite: only invertible divisors may be cancelled.",
                "pow": "Not quite: same exponent transfers, not arbitrary exponents.",
            },
        },
        {
            "id": "t9-congruence-reexplain",
            "kind": "reexplain",
            "conceptId": "congruence-properties",
            "title": "Breaking it down: reduce before multiplying, then reduce again",
            "explanation": r"Compute $17\cdot23\pmod5$: reduce each factor first, $17\equiv2$ and $23\equiv3$, so the product is congruent to $2\cdot3=6$. But 6 is not yet a residue mod 5: reduce once more, $6\equiv1$. Final reduction is part of the answer.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two reductions",
                    "content": r"$a b\bmod n=((a\bmod n)(b\bmod n))\bmod n$: reduce the factors, multiply, reduce the result.",
                },
            ],
            "example": r"$1234\cdot5678\pmod 9$: $1234\equiv10\equiv1$ and $5678\equiv26\equiv8$, so $1\cdot8=8\pmod 9$.",
            "question": {
                "prompt": r"Compute $17\cdot23\pmod5$.",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "six", "text": "6"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": r"Right: $2\cdot3=6\equiv1$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-inverse",
                },
                "six": {
                    "feedback": "Almost: 6 is congruent to the answer but not a residue mod 5.",
                    "remediation": r"The residues modulo 5 are $0,1,2,3,4$; reduce $6$ once more to $1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "forgot-final-reduction",
                    "nextNodeId": "t9-inverse",
                },
            },
            "keywords": ["reduction", "residue"],
            "choiceExplanations": {
                "one": "Correct: 6 reduces to 1 mod 5.",
                "six": "Not quite: 6 ≡ 1 but is not reduced.",
            },
        },
        {
            "id": "t9-inverse",
            "conceptId": "modular-inverse",
            "title": "An inverse exists exactly when gcd(a,n)=1",
            "explanation": r"The inverse of $a$ modulo $n$ is $x$ with $ax\equiv1\pmod n$. By Bézout's identity it exists iff $\gcd(a,n)=1$, and it is found with the extended Euclidean algorithm. If $\gcd(a,n)>1$, then $a$ is a zero divisor and “division by $a$” is not allowed.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Existence and computation",
                    "content": r"$ax+ny=1\iff ax\equiv1\pmod n$. Extended Euclid on $(a,n)$ produces $x$. Example: $3x+7y=1$ with $1=7-2\cdot3$ gives $x=-2\equiv5\pmod7$.",
                },
                {
                    "kind": "why",
                    "title": "Zero divisors",
                    "content": r"Modulo 6, $\gcd(2,6)=2$ and $2\cdot3=6\equiv0$: multiplying by 2 can collapse a non-zero number to 0, so 2 cannot be cancelled.",
                },
            ],
            "example": r"$3^{-1}\equiv5\pmod7$ because $3\cdot5=15\equiv1$.",
            "question": {
                "prompt": r"Compute $3^{-1}\pmod7$.",
                "choices": [
                    {"id": "five", "text": "5"},
                    {"id": "four", "text": "4"},
                    {"id": "two", "text": "2"},
                ],
            },
            "outcomes": {
                "five": {
                    "feedback": r"Right: $3\cdot5=15\equiv1$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-linear",
                },
                "four": {
                    "feedback": r"Not quite: $3+4=7\equiv0$, that is the additive inverse.",
                    "remediation": r"Multiplicative inverse means $3x\equiv1$, not $3+x\equiv0$: check $x=5$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inverse-confused-with-additive-inverse",
                    "nextNodeId": "t9-inverse",
                    "reexplainNodeId": "t9-inverse-reexplain",
                },
                "two": {
                    "feedback": r"Not quite: $3\cdot2=6\equiv-1\pmod7$.",
                    "remediation": r"You are one sign away: the inverse of 3 is $-2\equiv5$, since $3\cdot5=15\equiv1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inverse-sign-error",
                    "nextNodeId": "t9-inverse",
                    "reexplainNodeId": "t9-inverse-reexplain",
                },
            },
            "keywords": ["modular inverse", "unit", "zero divisor", "extended Euclidean algorithm"],
            "choiceExplanations": {
                "five": "Correct: 3·5 ≡ 1.",
                "four": "Not quite: that is the additive inverse.",
                "two": "Not quite: 3·2 ≡ −1.",
            },
        },
        {
            "id": "t9-inverse-reexplain",
            "kind": "reexplain",
            "conceptId": "modular-inverse",
            "title": "Breaking it down: no inverse means you can hit zero",
            "explanation": r"Modulo 6, multiplying by 4 cycles through $4,2,0$: $4\cdot3=12\equiv0$. You can never reach 1, so 4 has no inverse. The reason is $\gcd(4,6)=2>1$: any common factor of $a$ and $n$ survives every product $ax$, while 1 has no such factor.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The gcd test",
                    "content": r"$a$ is invertible mod $n\iff\gcd(a,n)=1$. Otherwise $a$ is a zero divisor.",
                },
            ],
            "example": r"Modulo 12: 5 is invertible ($5\cdot5=25\equiv1$), 4 is not ($\gcd(4,12)=4$).",
            "question": {
                "prompt": "Does 4 have a multiplicative inverse modulo 6?",
                "choices": [
                    {"id": "no", "text": "No, because gcd(4,6)=2"},
                    {"id": "yes", "text": "Yes, because 4 is not 0 modulo 6"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: a common factor blocks the inverse.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-linear",
                },
                "yes": {
                    "feedback": "Not quite: being non-zero is not enough.",
                    "remediation": r"$4\cdot3=12\equiv0\pmod6$, so 4 is a zero divisor; $\gcd(4,6)=2\ne1$ means no inverse.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nonzero-implies-invertible",
                    "nextNodeId": "t9-linear",
                },
            },
            "keywords": ["zero divisor", "inverse"],
            "choiceExplanations": {
                "no": "Correct: gcd is not 1.",
                "yes": "Not quite: non-zero does not imply invertible.",
            },
        },
        {
            "id": "t9-linear",
            "conceptId": "linear-congruences",
            "title": "ax≡b is solvable iff gcd(a,n) divides b",
            "explanation": r"Let $d=\gcd(a,n)$. If $d\nmid b$ there is no solution. If $d\mid b$, divide the congruence and the modulus by $d$: $(a/d)x\equiv(b/d)\pmod{n/d}$, where the coefficient is now invertible. That gives one solution modulo $n/d$, hence exactly $d$ solutions modulo $n$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The solution set",
                    "content": r"$ax\equiv b\pmod n$: if $d=\gcd(a,n)\mid b$, solutions are $x_0,\ x_0+\frac nd,\ \dots,\ x_0+(d-1)\frac nd\pmod n$.",
                },
            ],
            "example": r"$6x\equiv9\pmod{15}$: $d=3\mid9$, divide to $2x\equiv3\pmod5$, so $x\equiv4\pmod5$ and the solutions mod 15 are $4,9,14$.",
            "question": {
                "prompt": r"How many solutions modulo 15 does $6x\equiv9\pmod{15}$ have?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "one", "text": "1"},
                    {"id": "zero", "text": "0"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": r"Right: $d=\gcd(6,15)=3$ solutions.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-crt",
                },
                "one": {
                    "feedback": "Not quite: after dividing you get one solution mod 5, which lifts to 3 solutions mod 15.",
                    "remediation": r"$x\equiv4\pmod5$ gives $x=4,9,14$ modulo 15.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "linear-congruence-unique",
                    "nextNodeId": "t9-linear",
                    "reexplainNodeId": "t9-linear-reexplain",
                },
                "zero": {
                    "feedback": "Not quite: 6 has no inverse, but that does not mean no solution.",
                    "remediation": r"Check the condition: $d=\gcd(6,15)=3$ divides $9$, so solutions exist (three of them).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "no-inverse-means-no-solution",
                    "nextNodeId": "t9-linear",
                    "reexplainNodeId": "t9-linear-reexplain",
                },
            },
            "keywords": ["linear congruence", "gcd", "solutions"],
            "choiceExplanations": {
                "three": "Correct: d = 3.",
                "one": "Not quite: count the lifts modulo 15.",
                "zero": "Not quite: the gcd divides b.",
            },
        },
        {
            "id": "t9-linear-reexplain",
            "kind": "reexplain",
            "conceptId": "linear-congruences",
            "title": "Breaking it down: divide everything by d, including the modulus",
            "explanation": r"Dividing $6x\equiv9\pmod{15}$ by 3 gives $2x\equiv3$. The modulus must shrink too: $15/3=5$. The reason is that “mod 15” statements are about multiples of 15, and after dividing all terms by 3 the relevant multiples are of 5.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Same operation on all three",
                    "content": r"$ax\equiv b\pmod n$ and $d\mid a,b,n$ give $\frac adx\equiv\frac bd\pmod{\frac nd}$.",
                },
            ],
            "example": r"$6x\equiv9\pmod{15}\iff2x\equiv3\pmod5$: $x\equiv4\pmod5$.",
            "question": {
                "prompt": r"After dividing $6x\equiv9\pmod{15}$ by $d=3$, which congruence do you solve?",
                "choices": [
                    {"id": "right", "text": r"$2x\equiv3\pmod5$"},
                    {"id": "wrong", "text": r"$2x\equiv3\pmod{15}$"},
                ],
            },
            "outcomes": {
                "right": {
                    "feedback": "Right: divide the modulus as well.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-crt",
                },
                "wrong": {
                    "feedback": "Not quite: the modulus must also be divided by 3.",
                    "remediation": r"$15/3=5$, so the reduced congruence lives modulo 5.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "forgot-divide-modulus",
                    "nextNodeId": "t9-crt",
                },
            },
            "keywords": ["linear congruence"],
            "choiceExplanations": {
                "right": "Correct.",
                "wrong": "Not quite: modulus stays if you only divide coefficients.",
            },
        },
        {
            "id": "t9-crt",
            "conceptId": "chinese-remainder",
            "title": "CRT: coprime moduli pin down one solution",
            "explanation": r"If $n_1,\dots,n_k$ are pairwise coprime, the system $x\equiv a_i\pmod{n_i}$ has a unique solution modulo $N=n_1\cdots n_k$. Constructively, $x=\sum a_iN_iy_i$ where $N_i=N/n_i$ and $y_i=N_i^{-1}\pmod{n_i}$. With non-coprime moduli a solution exists only if the residues agree modulo the gcd of every pair.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Construction",
                    "content": r"$N_i=N/n_i$, $y_i\equiv N_i^{-1}\pmod{n_i}$, $x\equiv\sum a_iN_iy_i\pmod N$.",
                },
                {
                    "kind": "why",
                    "title": "Non-coprime moduli",
                    "content": r"$x\equiv2\pmod6$ and $x\equiv3\pmod4$ conflict: $2\not\equiv3\pmod{\gcd(6,4)=2}$.",
                },
            ],
            "example": r"$x\equiv2\pmod3$, $x\equiv3\pmod5$: the solution is $x\equiv8\pmod{15}$.",
            "question": {
                "prompt": r"Solve $x\equiv2\pmod3$ and $x\equiv3\pmod5$.",
                "choices": [
                    {"id": "eight", "text": r"$x\equiv8\pmod{15}$"},
                    {"id": "two", "text": r"$x\equiv2\pmod{15}$"},
                    {"id": "three", "text": r"$x\equiv3\pmod{15}$"},
                ],
            },
            "outcomes": {
                "eight": {
                    "feedback": r"Right: $8\equiv2\pmod3$ and $8\equiv3\pmod5$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-fermat",
                },
                "two": {
                    "feedback": r"Not quite: 2 satisfies the first congruence but not the second ($2\not\equiv3\pmod5$).",
                    "remediation": r"List numbers $\equiv2\pmod3$: 2, 5, 8, 11, 14; the first that is $\equiv3\pmod5$ is 8.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "crt-copies-one-residue",
                    "nextNodeId": "t9-crt",
                    "reexplainNodeId": "t9-crt-reexplain",
                },
                "three": {
                    "feedback": r"Not quite: 3 satisfies the second congruence but not the first ($3\not\equiv2\pmod3$).",
                    "remediation": r"The answer must satisfy both: test 8: $8\bmod3=2$ and $8\bmod5=3$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "crt-copies-one-residue",
                    "nextNodeId": "t9-crt",
                    "reexplainNodeId": "t9-crt-reexplain",
                },
            },
            "keywords": ["Chinese remainder theorem", "coprime moduli"],
            "choiceExplanations": {
                "eight": "Correct: both congruences hold.",
                "two": "Not quite: fails mod 5.",
                "three": "Not quite: fails mod 3.",
            },
        },
        {
            "id": "t9-crt-reexplain",
            "kind": "reexplain",
            "conceptId": "chinese-remainder",
            "title": "Breaking it down: CRT needs compatible moduli",
            "explanation": r"$x\equiv2\pmod6$ forces $x$ even, while $x\equiv3\pmod4$ forces $x$ odd. Since the moduli share the factor 2, the system is contradictory. In general, check $a_i\equiv a_j\pmod{\gcd(n_i,n_j)}$ before solving.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Compatibility first",
                    "content": r"The system $x\equiv a_i\pmod{n_i}$ is solvable iff $a_i\equiv a_j\pmod{\gcd(n_i,n_j)}$ for every pair. If solvable, the solution is unique modulo $\mathrm{lcm}(n_1,\dots,n_k)$.",
                },
            ],
            "example": r"$x\equiv2\pmod6$, $x\equiv4\pmod4$ is compatible: $2\equiv4\pmod2$; it gives $x\equiv8\pmod{12}$.",
            "question": {
                "prompt": r"How many solutions modulo 12 does $x\equiv2\pmod6$, $x\equiv3\pmod4$ have?",
                "choices": [
                    {"id": "zero", "text": "0"},
                    {"id": "one", "text": "1"},
                ],
            },
            "outcomes": {
                "zero": {
                    "feedback": "Right: the residues disagree modulo 2.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-fermat",
                },
                "one": {
                    "feedback": "Not quite: CRT only promises a solution when the moduli are coprime or the residues are compatible.",
                    "remediation": r"$2\not\equiv3\pmod2$, so no $x$ can satisfy both; the answer is 0, not 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "crt-always-solvable",
                    "nextNodeId": "t9-fermat",
                },
            },
            "keywords": ["CRT", "non-coprime moduli"],
            "choiceExplanations": {
                "zero": "Correct: incompatible.",
                "one": "Not quite: compatibility fails.",
            },
        },
        {
            "id": "t9-fermat",
            "conceptId": "fermat-euler",
            "title": "Fermat and Euler: exponents live modulo φ(n)",
            "explanation": r"If $p$ is prime and $p\nmid a$, Fermat's little theorem gives $a^{p-1}\equiv1\pmod p$. Euler's theorem generalizes: if $\gcd(a,n)=1$ then $a^{\varphi(n)}\equiv1\pmod n$, where $\varphi(n)$ counts the residues coprime to $n$. So exponents can be reduced modulo $\varphi(n)$, which is what makes RSA work.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The theorems",
                    "content": r"FLT: $p$ prime, $p\nmid a$ ⇒ $a^{p-1}\equiv1\pmod p$, and $a^p\equiv a\pmod p$ for all $a$. Euler: $\gcd(a,n)=1$ ⇒ $a^{\varphi(n)}\equiv1\pmod n$.",
                },
                {
                    "kind": "formal",
                    "title": "Totient",
                    "content": r"$\varphi(p)=p-1$, $\varphi(p^k)=p^k-p^{k-1}$, and $\varphi(mn)=\varphi(m)\varphi(n)$ when $\gcd(m,n)=1$. E.g. $\varphi(12)=\varphi(4)\varphi(3)=2\cdot2=4$.",
                },
            ],
            "example": r"$7^{100}\pmod{15}$: $\varphi(15)=8$, $100\equiv4\pmod8$, $7^4\equiv1$, so the answer is 1.",
            "question": {
                "prompt": r"Compute $3^{100}\pmod{11}$.",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "three", "text": "3"},
                    {"id": "zero", "text": "0"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": r"Right: $3^{10}\equiv1$ and $100$ is a multiple of 10, so $3^{100}\equiv1$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "three": {
                    "feedback": r"Not quite: you reduced the exponent modulo 11 instead of modulo $10$.",
                    "remediation": r"Fermat gives $3^{10}\equiv1$: reduce the exponent modulo $p-1=10$, and $100\equiv0$, so $3^{100}\equiv(3^{10})^{10}\equiv1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "reduce-exponent-mod-p",
                    "nextNodeId": None,
                    "reexplainNodeId": "t9-fermat-reexplain",
                },
                "zero": {
                    "feedback": "Not quite: a power of 3 is never divisible by 11.",
                    "remediation": r"$3^{100}=(3^{10})^{10}\equiv1^{10}=1$; also $3^0=1$, not 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "zero-exponent-means-zero",
                    "nextNodeId": None,
                    "reexplainNodeId": "t9-fermat-reexplain",
                },
            },
            "keywords": ["Fermat's little theorem", "Euler's theorem", "totient", "RSA"],
            "choiceExplanations": {
                "one": "Correct: the exponent is a multiple of 10.",
                "three": "Not quite: reduce mod 10, not mod 11.",
                "zero": "Not quite: 11 does not divide a power of 3.",
            },
        },
        {
            "id": "t9-fermat-reexplain",
            "kind": "reexplain",
            "conceptId": "fermat-euler",
            "title": "Breaking it down: the exponent cycles with period φ(n)",
            "explanation": r"Powers of $a$ modulo $n$ repeat after $\varphi(n)$ steps (when $\gcd(a,n)=1$), so only the exponent's remainder modulo $\varphi(n)$ matters. Here $n=15$, $\varphi(15)=8$, and $100=12\cdot8+4$: $7^{100}\equiv7^4$. Since $7^2\equiv4$ and $7^4\equiv16\equiv1$, the answer is 1.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Reduce the exponent, not the base",
                    "content": r"$a^k\bmod n=(a^{\varphi(n)})^{q}\cdot a^{r}\equiv a^{r}$ with $k=q\varphi(n)+r$.",
                },
            ],
            "example": r"$7^{100}\pmod{15}$: exponent $100\equiv4\pmod8$, then $7^4\equiv1$.",
            "question": {
                "prompt": r"Compute $7^{100}\pmod{15}$.",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "four", "text": "4"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": r"Right: $100\equiv4\pmod8$ and $7^4\equiv1$.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "four": {
                    "feedback": "Close: 4 is the exponent remainder, not the value.",
                    "remediation": r"After reducing to $7^4$, evaluate: $7^2=49\equiv4$, so $7^4\equiv4^2=16\equiv1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "exponent-remainder-as-answer",
                    "nextNodeId": None,
                },
            },
            "keywords": ["Euler's theorem", "totient"],
            "choiceExplanations": {
                "one": "Correct.",
                "four": "Not quite: that is the reduced exponent.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t9.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t9", **enc}, f, ensure_ascii=False)
    print("csc203-t9 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
