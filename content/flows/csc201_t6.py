import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t6-evidence",
    "foundation": {
        "title": "Foundation: testing gathers evidence; QA builds confidence",
        "explanation": "A test is an experiment: provide inputs or actions, observe the result, compare it with an expectation. Testing can reveal defects, but no finite set of tests proves that a complex program has none. Quality assurance is broader: standards, reviews, static analysis, build checks and testing together prevent and detect problems throughout development.",
        "sections": [
            {
                "kind": "formal",
                "title": "The basic vocabulary",
                "content": "A **defect** is a flaw in an artifact. A **failure** is observable incorrect behaviour when the defect is activated. A system may contain a defect that a particular test never reaches.",
            },
            {
                "kind": "why",
                "title": "Levels trade off",
                "content": "Lower-level tests are usually faster and more focused; higher-level tests show broader behaviour but may be slower and harder to diagnose.",
            },
        ],
        "keywords": ["test", "defect", "failure", "quality assurance", "regression"],
    },
    "nodes": [
        {
            "id": "t6-evidence",
            "conceptId": "testing-as-experiment",
            "title": "A test is an experiment, not proof",
            "explanation": "A test provides inputs or actions, observes the result, and compares it with an expectation. Testing can reveal defects, but no finite set of tests proves that a complex program has no defects.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Defect versus failure",
                    "content": "A defect is a flaw in the artifact; a failure is observable incorrect behaviour when the defect is activated. A defect may sit unreached by any test.",
                },
                {
                    "kind": "why",
                    "title": "Evidence, not certainty",
                    "content": "A passing suite supports the cases it covers; it says nothing about inputs it never tries.",
                },
            ],
            "example": "A login form can pass every test except the one that submits an expired token, while the defect still exists.",
            "question": {
                "prompt": "A test suite passes. Which claim is justified?",
                "choices": [
                    {"id": "evidence", "text": "No defect was observed in the tested cases, but the program may still contain defects"},
                    {"id": "proof", "text": "The program has no defects left"},
                    {"id": "allfail", "text": "Every defect would necessarily have caused a failure"},
                ],
            },
            "outcomes": {
                "evidence": {
                    "feedback": "Right: passing tests are evidence for the cases tried, not a proof.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-levels",
                },
                "proof": {
                    "feedback": "Not quite: a finite suite cannot cover all inputs of a complex program.",
                    "remediation": "Treat green tests as evidence about the tested cases; keep looking for untested paths and boundaries.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "passing-tests-prove-correctness",
                    "nextNodeId": "t6-evidence",
                    "reexplainNodeId": "t6-evidence-reexplain",
                },
                "allfail": {
                    "feedback": "Not quite: a defect only becomes a failure when activated.",
                    "remediation": "A defect in unreached code may never fail; that is why tests are samples, not proofs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "defect-always-fails",
                    "nextNodeId": "t6-evidence",
                    "reexplainNodeId": "t6-evidence-reexplain",
                },
            },
            "keywords": ["test", "defect", "failure", "evidence"],
            "choiceExplanations": {
                "evidence": "Correct: observed behaviour only.",
                "proof": "Not quite: absence of evidence is not proof of absence.",
                "allfail": "Not quite: activation is needed for a failure.",
            },
        },
        {
            "id": "t6-evidence-reexplain",
            "kind": "reexplain",
            "conceptId": "testing-as-experiment",
            "title": "Breaking it down: defect in, failure out",
            "explanation": "A defect is a property of the code; a failure is an event observed at run time. The path between them is an input that activates the defect and a test that checks the result.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "No activation, no failure",
                    "content": "If no test executes the faulty line with the triggering input, the run looks correct even though the defect exists.",
                },
            ],
            "example": "Division by zero only fails when the denominator actually reaches zero.",
            "question": {
                "prompt": "A defect exists in code that no test executes. Has a failure occurred?",
                "choices": [
                    {"id": "no", "text": "No: a failure is observable incorrect behaviour, and the defect is never activated"},
                    {"id": "yes", "text": "Yes: every defect is already a failure"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: the defect is latent until activated.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-levels",
                },
                "yes": {
                    "feedback": "Careful: the vocabulary distinguishes the flaw from the observed misbehaviour.",
                    "remediation": "A defect is a flaw in the artifact; a failure needs an execution that exposes it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "defect-always-fails",
                    "nextNodeId": "t6-levels",
                },
            },
            "keywords": ["defect", "failure"],
            "choiceExplanations": {
                "no": "Correct: latent until activated.",
                "yes": "Not quite: defect and failure differ.",
            },
        },
        {
            "id": "t6-levels",
            "conceptId": "test-levels",
            "title": "Test at the level that can see the behaviour",
            "explanation": "Unit tests check a small component, often a function or class, in isolation. Integration tests check that components work together, such as a service and database. System tests check the complete application against its requirements. Acceptance tests give evidence that the system meets user or customer needs.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Four levels",
                    "content": "Unit: one component. Integration: components together. System: whole application versus requirements. Acceptance: whole system versus user needs.",
                },
                {
                    "kind": "why",
                    "title": "Each level sees something different",
                    "content": "A unit test cannot see wiring mistakes between components; an integration test can, but may be slower to diagnose.",
                },
            ],
            "example": "Testing that a repository saves and loads through a real database is integration testing; testing the repository's SQL builder alone is unit testing.",
            "question": {
                "prompt": "A test starts the payment service and verifies it stores a row in the database. Which level is this?",
                "choices": [
                    {"id": "integration", "text": "Integration"},
                    {"id": "unit", "text": "Unit"},
                    {"id": "acceptance", "text": "Acceptance"},
                ],
            },
            "outcomes": {
                "integration": {
                    "feedback": "Right: two components, service and database, work together.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-cases",
                },
                "unit": {
                    "feedback": "Not quite: a unit test isolates one component.",
                    "remediation": "This test exercises the service and the database together, which is integration.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "integration-looks-like-unit",
                    "nextNodeId": "t6-levels",
                    "reexplainNodeId": "t6-levels-reexplain",
                },
                "acceptance": {
                    "feedback": "Not quite: acceptance tests check user needs against the whole system.",
                    "remediation": "The test checks cooperation of two components, not whether users' needs are met, so it is integration.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "integration-looks-like-acceptance",
                    "nextNodeId": "t6-levels",
                    "reexplainNodeId": "t6-levels-reexplain",
                },
            },
            "keywords": ["unit", "integration", "system", "acceptance"],
            "choiceExplanations": {
                "integration": "Correct: components together.",
                "unit": "Not quite: that isolates one component.",
                "acceptance": "Not quite: that is about user needs.",
            },
        },
        {
            "id": "t6-levels-reexplain",
            "kind": "reexplain",
            "conceptId": "test-levels",
            "title": "Breaking it down: what has to be running?",
            "explanation": "Ask what the test needs to exist: one class alone (unit), several components wired together (integration), the whole app against requirements (system), or the whole system against user needs (acceptance).",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Scope decides the level",
                    "content": "The more of the system must run, the higher the level; higher levels are broader but slower.",
                },
            ],
            "example": "A function that formats a date needs nothing else: unit.",
            "question": {
                "prompt": "Which test level is usually fastest and most focused?",
                "choices": [
                    {"id": "unit", "text": "Unit"},
                    {"id": "system", "text": "System"},
                ],
            },
            "outcomes": {
                "unit": {
                    "feedback": "Right: one small component in isolation.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-cases",
                },
                "system": {
                    "feedback": "Careful: system tests run the whole application and are slower.",
                    "remediation": "Narrow scope means speed: unit tests isolate one component.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "higher-level-is-faster",
                    "nextNodeId": "t6-cases",
                },
            },
            "keywords": ["unit", "system"],
            "choiceExplanations": {
                "unit": "Correct: small and isolated.",
                "system": "Not quite: broad means slower.",
            },
        },
        {
            "id": "t6-cases",
            "conceptId": "test-case-selection",
            "title": "Choose cases that expose boundaries",
            "explanation": "Boundary-value analysis focuses on the edges where mistakes cluster. For ages valid from $0$ through $120$, test $0$, $120$, and the invalid neighbours $-1$ and $121$. Equivalence partitioning divides inputs into groups expected to behave similarly and tests a representative from each group.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Why the edges",
                    "content": "Off-by-one errors live where `>=` meets `>`; only the just-outside values can tell them apart.",
                },
                {
                    "kind": "why",
                    "title": "Assert the intended outcome",
                    "content": "For authentication, cover correct credentials, wrong password, unknown account, missing fields, expired token and a user without permission, and assert what each should do, not merely that the page did not crash.",
                },
            ],
            "example": "For a field accepting $0 \\le age \\le 120$, $-1$, $0$, $120$ and $121$ probe all four edges.",
            "question": {
                "prompt": "Ages are valid from $0$ through $120$. Which set best applies boundary-value analysis?",
                "choices": [
                    {"id": "edges", "text": "$-1, 0, 120, 121$"},
                    {"id": "ordinary", "text": "$60$ only"},
                    {"id": "exhaustive", "text": "Every integer from $0$ to $120$"},
                ],
            },
            "outcomes": {
                "edges": {
                    "feedback": "Right: both valid edges and both invalid neighbours.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-regression",
                },
                "ordinary": {
                    "feedback": "Not quite: 60 is an ordinary value in the middle.",
                    "remediation": "Boundaries are the edges and their immediate neighbours: $0$, $120$, and just outside.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ordinary-value-is-boundary",
                    "nextNodeId": "t6-cases",
                    "reexplainNodeId": "t6-cases-reexplain",
                },
                "exhaustive": {
                    "feedback": "Not quite: testing every value is exhaustive testing, not boundary analysis.",
                    "remediation": "Boundary-value analysis deliberately samples the edges where defects concentrate instead of trying everything.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "exhaustive-is-boundary-analysis",
                    "nextNodeId": "t6-cases",
                    "reexplainNodeId": "t6-cases-reexplain",
                },
            },
            "keywords": ["boundary-value analysis", "equivalence partitioning", "edge cases"],
            "choiceExplanations": {
                "edges": "Correct: valid and invalid edges.",
                "ordinary": "Not quite: a middle value misses the edges.",
                "exhaustive": "Not quite: that is not the technique.",
            },
        },
        {
            "id": "t6-cases-reexplain",
            "kind": "reexplain",
            "conceptId": "test-case-selection",
            "title": "Breaking it down: find the edge, then step outside",
            "explanation": "Write the valid range first. The boundaries are its two ends; the most revealing tests are the ends themselves and one step beyond each, because that is where `<` and `<=` differ.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Range in, tests out",
                    "content": "For $8 \\le length \\le 20$: $8$ and $20$ are edges; $7$ and $21$ probe just outside.",
                },
            ],
            "example": "A password of exactly 8 characters must be accepted; 7 must not.",
            "question": {
                "prompt": "A password must be 8-20 characters. Which length is a boundary value?",
                "choices": [
                    {"id": "eight", "text": "8"},
                    {"id": "twelve", "text": "12"},
                ],
            },
            "outcomes": {
                "eight": {
                    "feedback": "Right: the lower edge of the valid range.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-regression",
                },
                "twelve": {
                    "feedback": "Careful: 12 is comfortably inside the range.",
                    "remediation": "Boundaries are the ends of the range and their neighbours, like 7, 8, 20 and 21.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ordinary-value-is-boundary",
                    "nextNodeId": "t6-regression",
                },
            },
            "keywords": ["boundary values", "range"],
            "choiceExplanations": {
                "eight": "Correct: an edge of the range.",
                "twelve": "Not quite: an ordinary interior value.",
            },
        },
        {
            "id": "t6-regression",
            "conceptId": "regression-and-tdd",
            "title": "Keep a test for every fixed defect",
            "explanation": "A regression test checks that previously working behaviour remains intact after changes. When a defect is fixed, add or retain a test that would have detected it. Automated tests can run repeatedly and give fast feedback, but they must be maintained as the product changes.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The TDD cycle",
                    "content": "Write a failing test for a small behaviour, implement the simplest code that passes, then refactor while keeping the tests green.",
                },
                {
                    "kind": "why",
                    "title": "One practice among several",
                    "content": "TDD is a development practice, not a substitute for other validation.",
                },
            ],
            "example": "A test that asserts a 10% discount changes a 100 price to 90 would have failed before the discount bug was fixed.",
            "question": {
                "prompt": "You fixed a bug where a discount was ignored. What should you add?",
                "choices": [
                    {"id": "regression", "text": "A regression test that would have failed before the fix"},
                    {"id": "nothing", "text": "Nothing: the fix is complete"},
                    {"id": "delete", "text": "Delete the old tests to avoid conflicts"},
                ],
            },
            "outcomes": {
                "regression": {
                    "feedback": "Right: the test proves the bug is gone and guards against its return.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-qa",
                },
                "nothing": {
                    "feedback": "Not quite: without a test the bug can silently return.",
                    "remediation": "Add a test that fails on the old behaviour, so the fix is checked now and later.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "fix-needs-no-test",
                    "nextNodeId": "t6-regression",
                    "reexplainNodeId": "t6-regression-reexplain",
                },
                "delete": {
                    "feedback": "Not quite: old tests guard other behaviour.",
                    "remediation": "Keep the suite green and add the new regression test; deleting tests removes evidence.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "tests-block-fixes",
                    "nextNodeId": "t6-regression",
                    "reexplainNodeId": "t6-regression-reexplain",
                },
            },
            "keywords": ["regression", "automation", "test-driven development", "refactor"],
            "choiceExplanations": {
                "regression": "Correct: a test tied to the defect.",
                "nothing": "Not quite: the bug could come back unseen.",
                "delete": "Not quite: that discards protection.",
            },
        },
        {
            "id": "t6-regression-reexplain",
            "kind": "reexplain",
            "conceptId": "regression-and-tdd",
            "title": "Breaking it down: red, green, refactor",
            "explanation": "In TDD the test comes first and must fail for the right reason (red). Then the simplest passing implementation (green). Then improve the design while tests stay green (refactor). A fixed bug gets a permanent test so the red never returns.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Why write a failing test first",
                    "content": "If the test passes before the code exists, it is not testing the new behaviour.",
                },
            ],
            "example": "Discount test fails (red), discount code added (green), duplicated logic cleaned up (refactor).",
            "question": {
                "prompt": "What is the TDD order?",
                "choices": [
                    {"id": "redgreen", "text": "Write a failing test, make it pass, then refactor"},
                    {"id": "codefirst", "text": "Write all the code, then the tests"},
                ],
            },
            "outcomes": {
                "redgreen": {
                    "feedback": "Right: red, green, refactor.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-qa",
                },
                "codefirst": {
                    "feedback": "Careful: that is test-after, not test-driven.",
                    "remediation": "In TDD the failing test drives the next small implementation step, followed by refactoring.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "tdd-is-test-after",
                    "nextNodeId": "t6-qa",
                },
            },
            "keywords": ["TDD", "red green refactor"],
            "choiceExplanations": {
                "redgreen": "Correct: the canonical cycle.",
                "codefirst": "Not quite: tests lead in TDD.",
            },
        },
        {
            "id": "t6-qa",
            "conceptId": "quality-assurance",
            "title": "QA prevents and detects; testing is one part",
            "explanation": "Quality assurance includes planned activities to prevent and detect quality problems throughout development: coding standards, reviews, build checks, risk analysis, process improvement and testing. Reviews can detect defects before code runs; static analysis finds suspicious patterns without executing; dynamic tests execute under chosen conditions. Quality cannot be tested in at the end.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Different techniques, different defects",
                    "content": "A review reads code, static analysis inspects it mechanically, a dynamic test runs it. Each catches classes of problem the others may miss.",
                },
                {
                    "kind": "why",
                    "title": "Interaction bugs",
                    "content": "If an invoice total is wrong only when discount and tax combine, unit tests of each calculation can both pass.",
                },
            ],
            "example": "A code review spots a missing null check; a static analyzer flags an unused variable; a system test finds the discount-plus-tax error.",
            "question": {
                "prompt": "The invoice total is wrong only when discount and tax are both applied; unit tests of each calculation pass. What is the best next step?",
                "choices": [
                    {"id": "combined", "text": "Add an integration or system test of the combined path"},
                    {"id": "moreunits", "text": "Add more unit tests of the same two calculations"},
                    {"id": "accept", "text": "Accept the unit tests as proof"},
                ],
            },
            "outcomes": {
                "combined": {
                    "feedback": "Right: the interaction is what fails, so test the interaction.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "moreunits": {
                    "feedback": "Not quite: more of the same isolated tests cannot see the interaction.",
                    "remediation": "Exercise discount and tax together in one test; only that path reproduces the defect.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "more-unit-tests-cover-interactions",
                    "nextNodeId": None,
                    "reexplainNodeId": "t6-qa-reexplain",
                },
                "accept": {
                    "feedback": "Not quite: green tests cover only what they exercise.",
                    "remediation": "Match QA evidence to the risk: the combined path needs its own test.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "green-suite-means-quality",
                    "nextNodeId": None,
                    "reexplainNodeId": "t6-qa-reexplain",
                },
            },
            "keywords": ["quality assurance", "review", "static analysis", "integration"],
            "choiceExplanations": {
                "combined": "Correct: test the interaction.",
                "moreunits": "Not quite: same blind spot.",
                "accept": "Not quite: passing tests are not proof.",
            },
        },
        {
            "id": "t6-qa-reexplain",
            "kind": "reexplain",
            "conceptId": "quality-assurance",
            "title": "Breaking it down: does it run?",
            "explanation": "Sort techniques by whether the program executes. Reviews and static analysis inspect without running; dynamic tests run under chosen conditions. Then ask which class of defect the technique can see.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "No execution, no runtime evidence",
                    "content": "Static analysis can flag patterns but cannot observe actual behaviour.",
                },
            ],
            "example": "A linter reports an unused import without running anything.",
            "question": {
                "prompt": "Does static analysis execute the program?",
                "choices": [
                    {"id": "no", "text": "No: it inspects code without running it"},
                    {"id": "yes", "text": "Yes: it runs the program with special inputs"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: inspection, not execution.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "yes": {
                    "feedback": "Careful: running with inputs is dynamic testing.",
                    "remediation": "Static analysis reads the code; dynamic tests execute it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "static-analysis-runs-code",
                    "nextNodeId": None,
                },
            },
            "keywords": ["static analysis", "dynamic testing"],
            "choiceExplanations": {
                "no": "Correct: it does not run the code.",
                "yes": "Not quite: that describes dynamic testing.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-se-t6.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-se-t6", **enc}, f, ensure_ascii=False)
    print("cos201-se-t6 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
