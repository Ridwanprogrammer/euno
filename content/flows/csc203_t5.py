import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t5-connectives",
    "foundation": {
        "title": "Foundation: a proof is a checked chain from assumptions to a conclusion",
        "explanation": "Mathematical logic studies which conclusions follow from which statements. Propositions have truth values, connectives combine them, quantifiers describe how many objects satisfy a predicate, and a proof is a chain where every step follows from a definition, an earlier step, or a valid rule of inference.",
        "sections": [
            {
                "kind": "formal",
                "title": "The vocabulary",
                "content": r"A **proposition** is true or false. **Connectives**: $\neg$ (not), $\land$ (and), $\lor$ (or), $\to$ (implies), $\leftrightarrow$ (iff). **Quantifiers**: $\forall$ (every), $\exists$ (some).",
            },
            {
                "kind": "why",
                "title": "Why it matters",
                "content": "Every proof in every later topic (induction, relations, counting) relies on these rules, so the habit of checking each step pays off everywhere.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Two kinds of statement",
            "items": [
                {"label": "Propositional", "content": r"$p\to q$: whole statements as atoms"},
                {"label": "Predicate", "content": r"$\forall x\,P(x)$: statements about objects"},
            ],
        },
        "keywords": ["logic", "proposition", "connective", "quantifier", "proof"],
    },
    "nodes": [
        {
            "id": "t5-connectives",
            "conceptId": "connectives",
            "title": "Implication is false only in one case",
            "explanation": r"The conditional $p\to q$ makes a promise: whenever $p$ holds, $q$ must hold. It is violated only when $p$ is true and $q$ is false. If $p$ is false, the promise is not broken, so the implication counts as true (vacuously).",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The truth table",
                    "content": r"$p\to q\equiv\neg p\lor q$. It is false exactly for $p=1$, $q=0$.",
                },
                {
                    "kind": "why",
                    "title": "Not cause and effect",
                    "content": r"“If $2=3$ then the moon is made of cheese” is true as a material implication, because the premise is false. Logic tracks truth values, not causality.",
                },
            ],
            "example": "“If it rains, the ground is wet”: on a dry day with no rain (p false) the sentence is not violated, whether or not the ground is wet.",
            "question": {
                "prompt": r"When is $p\to q$ false?",
                "choices": [
                    {"id": "tf", "text": r"When $p$ is true and $q$ is false"},
                    {"id": "ft", "text": r"When $p$ is false and $q$ is true"},
                    {"id": "tt", "text": r"When both are true"},
                ],
            },
            "outcomes": {
                "tf": {
                    "feedback": "Right: that is the only broken promise.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-quantifiers",
                },
                "ft": {
                    "feedback": r"Not quite: if $p$ is false the promise is not tested, so the implication is true.",
                    "remediation": r"Rewrite $p\to q$ as $\neg p\lor q$ and check the row $p=0,q=1$: $1\lor1=1$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "implication-false-with-false-premise",
                    "nextNodeId": "t5-connectives",
                    "reexplainNodeId": "t5-connectives-reexplain",
                },
                "tt": {
                    "feedback": r"Not quite: when both are true the implication is true.",
                    "remediation": r"The implication fails only when the premise holds and the conclusion does not.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "implication-false-with-false-premise",
                    "nextNodeId": "t5-connectives",
                    "reexplainNodeId": "t5-connectives-reexplain",
                },
            },
            "keywords": ["implication", "conditional", "vacuous truth"],
            "choiceExplanations": {
                "tf": "Correct: true premise, false conclusion.",
                "ft": "Not quite: a false premise makes it vacuously true.",
                "tt": "Not quite: that row is true.",
            },
        },
        {
            "id": "t5-connectives-reexplain",
            "kind": "reexplain",
            "conceptId": "connectives",
            "title": "Breaking it down: an implication is a broken promise",
            "explanation": r"$p\to q$ promises “if $p$ then $q$”. A promise is broken only if the condition happened and the result did not. If the condition never happened, nothing was broken.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The four rows",
                    "content": r"$1\to1$ true, $1\to0$ false, $0\to1$ true, $0\to0$ true.",
                },
            ],
            "example": r"“If you score 90, you get an A”: scoring 95 but not getting an A breaks it; scoring 80 and not getting an A does not.",
            "question": {
                "prompt": r"Is $p\to q$ true when $p=0$ and $q=0$?",
                "choices": [
                    {"id": "true", "text": "True: the promise was never tested."},
                    {"id": "false", "text": "False: both are false."},
                ],
            },
            "outcomes": {
                "true": {
                    "feedback": "Right: vacuous truth.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-quantifiers",
                },
                "false": {
                    "feedback": r"Careful: $0\to0$ is true; only $1\to0$ is false.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "implication-false-with-false-premise",
                    "nextNodeId": "t5-quantifiers",
                },
            },
            "keywords": ["implication"],
            "choiceExplanations": {
                "true": "Correct: vacuous truth.",
                "false": "Not quite: the false row needs a true premise.",
            },
        },
        {
            "id": "t5-quantifiers",
            "conceptId": "quantifiers",
            "title": "Negating a quantifier flips it",
            "explanation": r"$\neg\forall x\,P(x)$ means $\exists x\,\neg P(x)$: if not every object satisfies $P$, some object fails it. Similarly $\neg\exists x\,P(x)$ means $\forall x\,\neg P(x)$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The two negation laws",
                    "content": r"$\neg(\forall x\,P(x))\equiv\exists x\,\neg P(x)$ and $\neg(\exists x\,P(x))\equiv\forall x\,\neg P(x)$.",
                },
                {
                    "kind": "why",
                    "title": "Nested quantifiers",
                    "content": r"$\forall x\exists y$ is not the same as $\exists y\forall x$: the second implies the first, not the reverse.",
                },
            ],
            "example": r"“Every student passed” negates to “some student did not pass”, not to “no student passed”.",
            "question": {
                "prompt": r"What is the negation of $\forall x\,P(x)$?",
                "choices": [
                    {"id": "exists-not", "text": r"$\exists x\,\neg P(x)$"},
                    {"id": "forall-not", "text": r"$\forall x\,\neg P(x)$"},
                    {"id": "not-exists", "text": r"$\neg\exists x\,P(x)$"},
                ],
            },
            "outcomes": {
                "exists-not": {
                    "feedback": "Right: flip the quantifier and negate the body.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-tautology",
                },
                "forall-not": {
                    "feedback": r"Not quite: $\forall x\,\neg P(x)$ says *every* object fails, which is stronger than the negation.",
                    "remediation": r"One counterexample suffices to negate a universal claim, so the negation is existential.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "negation-keeps-quantifier",
                    "nextNodeId": "t5-quantifiers",
                    "reexplainNodeId": "t5-quantifiers-reexplain",
                },
                "not-exists": {
                    "feedback": r"Not quite: $\neg\exists x\,P(x)$ is equivalent to $\forall x\,\neg P(x)$, the same trap in another form.",
                    "remediation": r"Negate the outer quantifier first: $\forall$ becomes $\exists$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "negation-keeps-quantifier",
                    "nextNodeId": "t5-quantifiers",
                    "reexplainNodeId": "t5-quantifiers-reexplain",
                },
            },
            "keywords": ["universal quantifier", "existential quantifier", "negation"],
            "choiceExplanations": {
                "exists-not": "Correct: flip to exists and negate inside.",
                "forall-not": "Not quite: that says all fail.",
                "not-exists": "Not quite: that is equivalent to all fail.",
            },
        },
        {
            "id": "t5-quantifiers-reexplain",
            "kind": "reexplain",
            "conceptId": "quantifiers",
            "title": "Breaking it down: to refute a universal claim, one counterexample",
            "explanation": "“All students passed” is false as soon as one student did not. That witness is exactly what the existential negation claims.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Flip and negate",
                    "content": r"$\neg\forall x\,P(x)$: there is an $x$ with $P(x)$ false, i.e. $\exists x\,\neg P(x)$.",
                },
            ],
            "example": r"$\neg(\exists x\,(x^2=2))\equiv\forall x\,(x^2\ne2)$ over integers.",
            "question": {
                "prompt": r"Negate: “there exists a prime that is even.”",
                "choices": [
                    {"id": "all", "text": "Every prime is odd."},
                    {"id": "none", "text": "No prime exists."},
                ],
            },
            "outcomes": {
                "all": {
                    "feedback": "Right: the negation flips exists to for all and negates the predicate.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-tautology",
                },
                "none": {
                    "feedback": r"Careful: $\neg\exists x\,P(x)$ would be “no prime is even”, which is different.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "negation-keeps-quantifier",
                    "nextNodeId": "t5-tautology",
                },
            },
            "keywords": ["negation", "quantifier"],
            "choiceExplanations": {
                "all": "Correct: for all primes, not even.",
                "none": "Not quite: that negates the existence of primes, not the property.",
            },
        },
        {
            "id": "t5-tautology",
            "conceptId": "tautology-equivalence",
            "title": "Tautologies and logical equivalence",
            "explanation": r"A tautology is true in every row of its truth table; a contradiction is false in every row; a contingency is sometimes true. Two statements are equivalent exactly when their tables match, or when their biconditional is a tautology.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Examples",
                    "content": r"$p\lor\neg p$ is a tautology; $p\land\neg p$ is a contradiction; $p\to q$ is a contingency. De Morgan: $\neg(p\lor q)\equiv\neg p\land\neg q$.",
                },
            ],
            "example": r"To refute an alleged equivalence, find one row where the two statements differ.",
            "question": {
                "prompt": "Which formula is a tautology?",
                "choices": [
                    {"id": "excluded", "text": r"$p\lor\neg p$"},
                    {"id": "contra", "text": r"$p\land\neg p$"},
                    {"id": "impl", "text": r"$p\to q$"},
                ],
            },
            "outcomes": {
                "excluded": {
                    "feedback": "Right: one of $p$ or its negation must be true.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-proof-methods",
                },
                "contra": {
                    "feedback": "Not quite: $p\\land\\neg p$ is always false, a contradiction.",
                    "remediation": "A tautology is always true; test both values of $p$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "contradiction-called-tautology",
                    "nextNodeId": "t5-tautology",
                },
                "impl": {
                    "feedback": r"Not quite: $p\to q$ is false when $p=1$, $q=0$, so it is not always true.",
                    "remediation": r"Check the row $p=1,q=0$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "contingency-called-tautology",
                    "nextNodeId": "t5-tautology",
                },
            },
            "keywords": ["tautology", "contradiction", "contingency", "logical equivalence"],
            "choiceExplanations": {
                "excluded": "Correct: excluded middle.",
                "contra": "Not quite: it is always false.",
                "impl": "Not quite: one row is false.",
            },
        },
        {
            "id": "t5-proof-methods",
            "conceptId": "proof-methods",
            "title": "Match the proof method to the claim",
            "explanation": "Direct proof assumes the premise and derives the conclusion. Contrapositive proves ¬q→¬p, which is equivalent. Contradiction assumes the claim false and derives an impossibility. Cases split the domain, and induction handles claims about all integers from a base onward.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Which method when?",
                    "content": r"$p\to q$: direct or contrapositive. Existential: exhibit an example. Universal: a general argument or induction. “No such object”: contradiction.",
                },
            ],
            "example": r"To prove “if $n^2$ is odd then $n$ is odd”, prove the contrapositive: $n$ even → $n^2$ even.",
            "question": {
                "prompt": r"To prove $p\to q$ by contrapositive, what do you prove?",
                "choices": [
                    {"id": "contra", "text": r"$\neg q\to\neg p$"},
                    {"id": "converse", "text": r"$q\to p$"},
                    {"id": "inverse", "text": r"$\neg p\to\neg q$"},
                ],
            },
            "outcomes": {
                "contra": {
                    "feedback": "Right: the contrapositive is equivalent to the original.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-inference",
                },
                "converse": {
                    "feedback": "Not quite: the converse is not equivalent in general.",
                    "remediation": r"$p\to q$ is equivalent to its contrapositive $\neg q\to\neg p$, not to the converse.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "converse-confused-with-contrapositive",
                    "nextNodeId": "t5-proof-methods",
                    "reexplainNodeId": "t5-proof-methods-reexplain",
                },
                "inverse": {
                    "feedback": "Not quite: the inverse is also not equivalent to the original.",
                    "remediation": r"Flip and negate: $\neg q\to\neg p$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "converse-confused-with-contrapositive",
                    "nextNodeId": "t5-proof-methods",
                    "reexplainNodeId": "t5-proof-methods-reexplain",
                },
            },
            "keywords": ["direct proof", "contrapositive", "contradiction", "induction", "cases"],
            "choiceExplanations": {
                "contra": "Correct: equivalent form.",
                "converse": "Not quite: not equivalent.",
                "inverse": "Not quite: not equivalent either.",
            },
        },
        {
            "id": "t5-proof-methods-reexplain",
            "kind": "reexplain",
            "conceptId": "proof-methods",
            "title": "Breaking it down: only the contrapositive is equivalent",
            "explanation": r"$p\to q$, its converse $q\to p$, its inverse $\neg p\to\neg q$, and its contrapositive $\neg q\to\neg p$: only the last has the same truth table as the original.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One counterexample",
                    "content": r"$p$: it rains, $q$: the ground is wet. The converse says wet ground implies rain, which is false if a sprinkler ran.",
                },
            ],
            "example": r"$p\to q$ and $\neg q\to\neg p$ always agree: if no wet ground then certainly no rain.",
            "question": {
                "prompt": r"Which pair is logically equivalent?",
                "choices": [
                    {"id": "orig-contra", "text": r"$p\to q$ and $\neg q\to\neg p$"},
                    {"id": "orig-converse", "text": r"$p\to q$ and $q\to p$"},
                ],
            },
            "outcomes": {
                "orig-contra": {
                    "feedback": "Right: the contrapositive.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-inference",
                },
                "orig-converse": {
                    "feedback": "Careful: the converse is not equivalent in general.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "converse-confused-with-contrapositive",
                    "nextNodeId": "t5-inference",
                },
            },
            "keywords": ["converse", "contrapositive", "inverse"],
            "choiceExplanations": {
                "orig-contra": "Correct: equivalence.",
                "orig-converse": "Not quite: the converse can differ.",
            },
        },
        {
            "id": "t5-inference",
            "conceptId": "inference-rules",
            "title": "Every proof step should be justified",
            "explanation": "A rule of inference is a pattern whose corresponding implication is a tautology. Naming the rule makes a proof checkable: each line follows from earlier lines by a known pattern.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The core rules",
                    "content": r"Modus ponens: $p\to q$, $p$ ⊢ $q$. Modus tollens: $p\to q$, $\neg q$ ⊢ $\neg p$. Hypothetical syllogism: $p\to q$, $q\to r$ ⊢ $p\to r$. Disjunctive syllogism: $p\lor q$, $\neg p$ ⊢ $q$. Resolution: $p\lor q$, $\neg p\lor r$ ⊢ $q\lor r$.",
                },
            ],
            "example": r"“If it rains, the ground is wet. It is raining.” → the ground is wet (modus ponens). “The ground is not wet.” → it is not raining (modus tollens).",
            "question": {
                "prompt": r"From $p\to q$ and $\neg q$, what follows?",
                "choices": [
                    {"id": "notp", "text": r"$\neg p$"},
                    {"id": "p", "text": r"$p$"},
                    {"id": "q", "text": r"$q$"},
                ],
            },
            "outcomes": {
                "notp": {
                    "feedback": "Right: modus tollens.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "p": {
                    "feedback": "Not quite: affirming the premise is not warranted; q could be false only if p were false.",
                    "remediation": r"$p\to q$ and $\neg q$ force $\neg p$ (modus tollens).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "denying-consequent-confusion",
                    "nextNodeId": "t5-inference",
                    "reexplainNodeId": "t5-inference-reexplain",
                },
                "q": {
                    "feedback": "Not quite: q is already known to be false.",
                    "remediation": r"You cannot conclude q; the premises give $\neg q$ and therefore $\neg p$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "denying-consequent-confusion",
                    "nextNodeId": "t5-inference",
                    "reexplainNodeId": "t5-inference-reexplain",
                },
            },
            "keywords": ["modus ponens", "modus tollens", "syllogism", "resolution"],
            "choiceExplanations": {
                "notp": "Correct: modus tollens.",
                "p": "Not quite: that is affirming the consequent's error.",
                "q": "Not quite: q is false by premise.",
            },
        },
        {
            "id": "t5-inference-reexplain",
            "kind": "reexplain",
            "conceptId": "inference-rules",
            "title": "Breaking it down: modus tollens is the contrapositive at work",
            "explanation": r"$p\to q$ is equivalent to $\neg q\to\neg p$. Given $\neg q$, modus ponens on the contrapositive gives $\neg p$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two ways to see it",
                    "content": r"1. Use $p\to q$ and $\neg q$ directly (modus tollens). 2. Rewrite as $\neg q\to\neg p$, then apply modus ponens with $\neg q$.",
                },
            ],
            "example": r"“If it rained, the ground is wet” plus “the ground is not wet” gives “it did not rain”.",
            "question": {
                "prompt": r"From $p\to q$ and $\neg q$, which is valid?",
                "choices": [
                    {"id": "valid", "text": r"$\neg p$"},
                    {"id": "invalid", "text": r"$p$"},
                ],
            },
            "outcomes": {
                "valid": {
                    "feedback": "Right.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "invalid": {
                    "feedback": r"Careful: if $p$ were true, $q$ would have to be true, contradicting $\neg q$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "denying-consequent-confusion",
                    "nextNodeId": None,
                },
            },
            "keywords": ["modus tollens"],
            "choiceExplanations": {
                "valid": r"Correct: $\neg p$.",
                "invalid": "Not quite: p would force q.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t5.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t5", **enc}, f, ensure_ascii=False)
    print("csc203-t5 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
