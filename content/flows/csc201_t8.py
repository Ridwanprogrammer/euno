import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t8-principles",
    "foundation": {
        "title": "Foundation: engineering decisions trade principles against responsibility",
        "explanation": "Eight principles guide engineering decisions: rigor and formality, separation of concerns, modularity and decomposition, abstraction, anticipation of change, generality, incrementality and reliability. Verification asks whether we built the product right; validation asks whether we built the right product. Professional responsibility adds duties to the public, clients, colleagues and the profession.",
        "sections": [
            {
                "kind": "formal",
                "title": "Verification and validation",
                "content": "**Verification**: does the implementation match the specification? **Validation**: does it meet the user's real need? A perfectly built feature nobody needs passes verification but fails validation.",
            },
            {
                "kind": "why",
                "title": "Maintenance dominates",
                "content": "Most of a system's cost happens after the first release, driven by change requests and trouble reports, so requirements, design and tests must anticipate change.",
            },
        ],
        "keywords": ["principles", "verification", "validation", "requirements", "lifecycle", "professional ethics"],
    },
    "nodes": [
        {
            "id": "t8-principles",
            "conceptId": "engineering-principles",
            "title": "Eight principles, chosen deliberately",
            "explanation": "Rigor and formality; separation of concerns; modularity and decomposition; abstraction; anticipation of change; generality; incrementality; reliability. They often trade off: too much abstraction hurts understanding, too little makes change expensive.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "What each one asks for",
                    "content": "Precision and repeatable checks; one concern at a time; small parts with clear interfaces; what over how; change made local; the general problem solved only where cheap; delivery in checkable steps; promises kept even under failure.",
                },
                {
                    "kind": "why",
                    "title": "Trade-offs, not a checklist",
                    "content": "Engineering is choosing which principle dominates for this decision.",
                },
            ],
            "example": "Designing for a speculative feature (generality) can delay a needed fix (incrementality).",
            "question": {
                "prompt": "Which principle keeps UI, business rules and storage untangled?",
                "choices": [
                    {"id": "separation", "text": "Separation of concerns"},
                    {"id": "incrementality", "text": "Incrementality"},
                    {"id": "generality", "text": "Generality"},
                ],
            },
            "outcomes": {
                "separation": {
                    "feedback": "Right: one aspect at a time.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-vv",
                },
                "incrementality": {
                    "feedback": "Not quite: that is about delivering in steps.",
                    "remediation": "Separation of concerns is what keeps UI, business rules and storage from being tangled.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-principles",
                    "nextNodeId": "t8-principles",
                    "reexplainNodeId": "t8-principles-reexplain",
                },
                "generality": {
                    "feedback": "Not quite: that is about solving the general problem.",
                    "remediation": "The problem named is mixing different aspects, which separation of concerns addresses.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-principles",
                    "nextNodeId": "t8-principles",
                    "reexplainNodeId": "t8-principles-reexplain",
                },
            },
            "keywords": ["rigor", "separation of concerns", "modularity", "abstraction", "incrementality", "reliability"],
            "choiceExplanations": {
                "separation": "Correct: one aspect at a time.",
                "incrementality": "Not quite: that is about steps.",
                "generality": "Not quite: that is about scope.",
            },
        },
        {
            "id": "t8-principles-reexplain",
            "kind": "reexplain",
            "conceptId": "engineering-principles",
            "title": "Breaking it down: principles pull against each other",
            "explanation": "Each principle can be overdone. Abstraction helps hide detail but too much obscures it; generality can cost little or a lot; rigor can speed decisions or slow them. Read the situation and choose.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "No free maximum",
                    "content": "More of a good thing is not always better; the skill is deliberate balance.",
                },
            ],
            "example": "Three layers of interfaces for a one-off script is abstraction overdone.",
            "question": {
                "prompt": "Too much abstraction hurts understanding; too little makes change expensive. What follows?",
                "choices": [
                    {"id": "tradeoff", "text": "Principles trade off; choose deliberately"},
                    {"id": "always", "text": "One principle is always right"},
                ],
            },
            "outcomes": {
                "tradeoff": {
                    "feedback": "Right: engineering judgment balances them.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-vv",
                },
                "always": {
                    "feedback": "Careful: maximizing one principle can damage another.",
                    "remediation": "Decide per situation which principle dominates and which gives way.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-principle-always-wins",
                    "nextNodeId": "t8-vv",
                },
            },
            "keywords": ["trade-offs", "judgment"],
            "choiceExplanations": {
                "tradeoff": "Correct: balance is the skill.",
                "always": "Not quite: they conflict.",
            },
        },
        {
            "id": "t8-vv",
            "conceptId": "verification-validation",
            "title": "Verification checks the build; validation checks the need",
            "explanation": "Verification asks 'are we building the product right?': does the implementation match the specification? Reviews, unit tests and static checks support it. Validation asks 'are we building the right product?': does it meet the user's real need? Acceptance tests and user feedback support it.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two different questions",
                    "content": "Verified but not validated: a feature built exactly to spec that nobody needs.",
                },
                {
                    "kind": "why",
                    "title": "Why both matter",
                    "content": "A specification can itself be wrong; matching it perfectly does not satisfy a user.",
                },
            ],
            "example": "A search page with every requirement implemented but unusable by customers is verified, not validated.",
            "question": {
                "prompt": "A feature matches its spec exactly, but users do not need it. Which is true?",
                "choices": [
                    {"id": "vnotv", "text": "It passes verification but fails validation"},
                    {"id": "vv", "text": "It fails verification but passes validation"},
                    {"id": "both", "text": "It passes both"},
                ],
            },
            "outcomes": {
                "vnotv": {
                    "feedback": "Right: right implementation, wrong product.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-requirements",
                },
                "vv": {
                    "feedback": "Not quite: the two are swapped.",
                    "remediation": "Verification compares implementation to specification (it matches); validation compares it to the real need (it misses).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "swaps-verification-validation",
                    "nextNodeId": "t8-vv",
                    "reexplainNodeId": "t8-vv-reexplain",
                },
                "both": {
                    "feedback": "Not quite: building a spec is not the same as meeting a need.",
                    "remediation": "A correct implementation of an unnecessary feature is still not validated.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "spec-equals-need",
                    "nextNodeId": "t8-vv",
                    "reexplainNodeId": "t8-vv-reexplain",
                },
            },
            "keywords": ["verification", "validation", "specification", "user need"],
            "choiceExplanations": {
                "vnotv": "Correct: spec matched, need missed.",
                "vv": "Not quite: that inverts the definitions.",
                "both": "Not quite: validation is about the need.",
            },
        },
        {
            "id": "t8-vv-reexplain",
            "kind": "reexplain",
            "conceptId": "verification-validation",
            "title": "Breaking it down: spec or need?",
            "explanation": "For any activity ask what it compares against. If it checks code against a specification or design, it is verification. If it checks the product against what users actually need, it is validation.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The reference point",
                    "content": "Specification → verification. Real need → validation.",
                },
            ],
            "example": "A unit test compares behaviour to an expected value: verification.",
            "question": {
                "prompt": "Which activity best provides validation?",
                "choices": [
                    {"id": "acceptance", "text": "Acceptance testing with real users"},
                    {"id": "unit", "text": "Unit tests of one function"},
                ],
            },
            "outcomes": {
                "acceptance": {
                    "feedback": "Right: it checks the real need.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-requirements",
                },
                "unit": {
                    "feedback": "Careful: a unit test checks code against expectations, not users against needs.",
                    "remediation": "Validation needs evidence from users, such as acceptance tests or feedback.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "test-equals-validation",
                    "nextNodeId": "t8-requirements",
                },
            },
            "keywords": ["acceptance testing", "validation"],
            "choiceExplanations": {
                "acceptance": "Correct: user-facing evidence.",
                "unit": "Not quite: that is verification.",
            },
        },
        {
            "id": "t8-requirements",
            "conceptId": "requirements-quality",
            "title": "Requirements must be clear, complete, consistent, testable",
            "explanation": "Clear: terminology matches the user's, statements are unambiguous, assumptions are stated. Complete: every requirement has a priority, and each staged implementation has its requirements. Consistent: no requirement contradicts another or a related document. Testable: for each requirement the test method (test, demonstration, analysis, inspection) is known.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Why testable matters",
                    "content": "'The system shall be user-friendly' names no observable criterion. Rewrite: 'A new user completes a course search in under 2 minutes without help.'",
                },
                {
                    "kind": "why",
                    "title": "Priority is part of completeness",
                    "content": "Without priorities, staging and trade-offs cannot be decided.",
                },
            ],
            "example": "'The system shall be fast' is untestable; '95% of searches return within 2 seconds' is testable.",
            "question": {
                "prompt": "Why is 'the system shall be user-friendly' a weak requirement?",
                "choices": [
                    {"id": "untestable", "text": "It gives no observable criterion, so it cannot be tested"},
                    {"id": "priority", "text": "It has no priority"},
                    {"id": "inconsistent", "text": "It contradicts a related document"},
                ],
            },
            "outcomes": {
                "untestable": {
                    "feedback": "Right: there is no way to decide whether it is met.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-lifecycle",
                },
                "priority": {
                    "feedback": "Not quite: priority is a completeness concern, and this one may well have one.",
                    "remediation": "The core problem is measurability: rewrite it with an observable criterion.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vague-means-missing-priority",
                    "nextNodeId": "t8-requirements",
                    "reexplainNodeId": "t8-requirements-reexplain",
                },
                "inconsistent": {
                    "feedback": "Not quite: nothing here contradicts anything.",
                    "remediation": "The requirement is not wrong, just unmeasurable; replace it with a testable statement.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vague-means-inconsistent",
                    "nextNodeId": "t8-requirements",
                    "reexplainNodeId": "t8-requirements-reexplain",
                },
            },
            "keywords": ["clear", "complete", "consistent", "testable", "priority"],
            "choiceExplanations": {
                "untestable": "Correct: no observable criterion.",
                "priority": "Not quite: that is a different quality.",
                "inconsistent": "Not quite: no contradiction here.",
            },
        },
        {
            "id": "t8-requirements-reexplain",
            "kind": "reexplain",
            "conceptId": "requirements-quality",
            "title": "Breaking it down: could a test decide it?",
            "explanation": "Take the requirement and ask how you would demonstrate it. If no test, demonstration, analysis or inspection could settle whether it is met, it is not testable yet.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Rewrite with a number or observable",
                    "content": "'User-friendly' → 'a new user completes the task in under 2 minutes without help'.",
                },
            ],
            "example": "'Fast' → '95% of searches return within 2 seconds'.",
            "question": {
                "prompt": "A requirement has no known way to test it. Which quality is missing?",
                "choices": [
                    {"id": "testable", "text": "Testable"},
                    {"id": "consistent", "text": "Consistent"},
                ],
            },
            "outcomes": {
                "testable": {
                    "feedback": "Right: the test method is unknown.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-lifecycle",
                },
                "consistent": {
                    "feedback": "Careful: consistency is about contradictions, which is different.",
                    "remediation": "Make the requirement measurable so a test, demonstration, analysis or inspection can check it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vague-means-inconsistent",
                    "nextNodeId": "t8-lifecycle",
                },
            },
            "keywords": ["testable requirements"],
            "choiceExplanations": {
                "testable": "Correct: no test method known.",
                "consistent": "Not quite: that is about contradictions.",
            },
        },
        {
            "id": "t8-lifecycle",
            "conceptId": "development-lifecycle",
            "title": "The lifecycle runs together, and maintenance dominates cost",
            "explanation": "System engineering → requirements analysis → design → implementation → testing → integration → maintenance, with verification and validation across all of it, and project planning, configuration management and quality assurance alongside. Most of a system's cost happens after the first release.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "One picture",
                    "content": "V&V is not a phase; it runs at every stage. Planning, configuration management and QA run alongside.",
                },
                {
                    "kind": "why",
                    "title": "Maintenance is the main event",
                    "content": "Change requests and trouble reports dominate lifecycle cost, so design must anticipate change.",
                },
            ],
            "example": "A released product spends years in maintenance for every few months in initial development.",
            "question": {
                "prompt": "Where does most of a system's cost typically occur?",
                "choices": [
                    {"id": "maintenance", "text": "After the first release, in maintenance"},
                    {"id": "coding", "text": "During initial implementation"},
                    {"id": "requirements", "text": "During requirements analysis only"},
                ],
            },
            "outcomes": {
                "maintenance": {
                    "feedback": "Right: change requests and trouble reports dominate.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-ethics",
                },
                "coding": {
                    "feedback": "Not quite: the first release is early in the cost curve.",
                    "remediation": "Maintenance after release is where most cost accumulates.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cost-is-in-coding",
                    "nextNodeId": "t8-lifecycle",
                    "reexplainNodeId": "t8-lifecycle-reexplain",
                },
                "requirements": {
                    "feedback": "Not quite: requirements matter, but they are not the majority of cost.",
                    "remediation": "Most cost comes later, from evolving and repairing the released system.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cost-is-in-requirements",
                    "nextNodeId": "t8-lifecycle",
                    "reexplainNodeId": "t8-lifecycle-reexplain",
                },
            },
            "keywords": ["lifecycle", "maintenance", "integration", "configuration management"],
            "choiceExplanations": {
                "maintenance": "Correct: the long tail dominates.",
                "coding": "Not quite: implementation is a small share.",
                "requirements": "Not quite: analysis is early, not dominant.",
            },
        },
        {
            "id": "t8-lifecycle-reexplain",
            "kind": "reexplain",
            "conceptId": "development-lifecycle",
            "title": "Breaking it down: V&V is a thread, not a stage",
            "explanation": "Read the lifecycle as stages left to right, then overlay V&V as a line running across all of them. Requirements are validated with users; design is verified by review; code by tests and static checks; integration and acceptance continue both.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Every stage has a check",
                    "content": "Verification and validation activities attach to each stage, not only to testing.",
                },
            ],
            "example": "Requirements reviews are verification of the specification; user interviews are validation of it.",
            "question": {
                "prompt": "Do verification and validation run only during the testing stage?",
                "choices": [
                    {"id": "no", "text": "No: they run across the whole lifecycle"},
                    {"id": "yes", "text": "Yes: only after implementation"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: they are continuous threads.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-ethics",
                },
                "yes": {
                    "feedback": "Careful: requirements and design are checked too.",
                    "remediation": "V&V activities accompany every stage, from requirements through maintenance.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vv-is-a-phase",
                    "nextNodeId": "t8-ethics",
                },
            },
            "keywords": ["V&V", "lifecycle stages"],
            "choiceExplanations": {
                "no": "Correct: across all stages.",
                "yes": "Not quite: that treats V&V as a phase.",
            },
        },
        {
            "id": "t8-ethics",
            "conceptId": "professional-responsibility",
            "title": "The public interest comes first",
            "explanation": "A software engineer serves the employer, other people and society. The IEEE-CS/ACM code commits engineers to the public interest, client and employer, product quality, independent judgment, ethical management, the profession's reputation, fairness to colleagues and continual learning.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Eight commitments",
                    "content": "Public, client and employer, product, judgment, management, profession, colleagues, self.",
                },
                {
                    "kind": "why",
                    "title": "Deadline pressure",
                    "content": "Shipping untested code risks harm to users; the professional response is to surface the risk and negotiate, not to hide it.",
                },
            ],
            "example": "A medical device deadline does not justify skipping safety tests; scope or schedule must move instead.",
            "question": {
                "prompt": "A manager asks you to ship untested code to meet a deadline. What does the code of ethics most directly call for?",
                "choices": [
                    {"id": "raise", "text": "Raise the risk with evidence, keep public interest and product quality primary, and negotiate scope or testing"},
                    {"id": "ship", "text": "Ship it: serving the employer comes first"},
                    {"id": "silent", "text": "Stay silent: the manager owns the decision"},
                ],
            },
            "outcomes": {
                "raise": {
                    "feedback": "Right: independent judgment plus responsibility for the product.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "ship": {
                    "feedback": "Not quite: the public interest is listed first, and untested code may harm users.",
                    "remediation": "Serve the employer well by being honest about risk and finding a safer way to meet the deadline.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "employer-outranks-public",
                    "nextNodeId": None,
                    "reexplainNodeId": "t8-ethics-reexplain",
                },
                "silent": {
                    "feedback": "Not quite: engineers keep judgment independent and honest; silence is not independence.",
                    "remediation": "Professionals are responsible for product quality and must state concerns, not defer them.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ethics-is-management-own-decision",
                    "nextNodeId": None,
                    "reexplainNodeId": "t8-ethics-reexplain",
                },
            },
            "keywords": ["professional responsibility", "IEEE-CS/ACM code", "public interest", "judgment"],
            "choiceExplanations": {
                "raise": "Correct: surface risk and negotiate.",
                "ship": "Not quite: the public comes first.",
                "silent": "Not quite: judgment must be voiced.",
            },
        },
        {
            "id": "t8-ethics-reexplain",
            "kind": "reexplain",
            "conceptId": "professional-responsibility",
            "title": "Breaking it down: who can be harmed?",
            "explanation": "When duties conflict, ask who bears the consequences. Users and the public can be harmed by bad code; the employer can be harmed by hiding the problem too. Honest risk communication serves both.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The ordering",
                    "content": "The code lists the public interest first, then client and employer, then product, judgment and the rest.",
                },
            ],
            "example": "A bank bug that loses customers' money is a public harm, not just an employer inconvenience.",
            "question": {
                "prompt": "In the IEEE-CS/ACM code, which interest is listed first?",
                "choices": [
                    {"id": "public", "text": "The public interest"},
                    {"id": "employer", "text": "The employer's interest"},
                ],
            },
            "outcomes": {
                "public": {
                    "feedback": "Right: public first.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "employer": {
                    "feedback": "Careful: serving the employer is second to the public.",
                    "remediation": "Recall the order: public, client/employer, product, judgment, and so on.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "employer-outranks-public",
                    "nextNodeId": None,
                },
            },
            "keywords": ["public interest"],
            "choiceExplanations": {
                "public": "Correct: it heads the list.",
                "employer": "Not quite: it comes after the public.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-se-t8.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-se-t8", **enc}, f, ensure_ascii=False)
    print("cos201-se-t8 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
