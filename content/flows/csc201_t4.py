import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t4-problem",
    "foundation": {
        "title": "Foundation: requirements engineering finds the real problem and pins it down",
        "explanation": "“I need an app” describes a solution, not necessarily the problem. Requirements engineering is the work of discovering, analyzing, documenting, validating and managing what a system must do and the qualities it must have. Good requirements make the right problem testable before the team efficiently builds the wrong solution.",
        "sections": [
            {
                "kind": "formal",
                "title": "Two kinds of requirement",
                "content": "A **functional requirement** states a service or response the system must provide. A **non-functional requirement** constrains or describes qualities such as performance, security, availability, usability, accessibility and maintainability.",
            },
            {
                "kind": "why",
                "title": "Why the effort pays",
                "content": "Building the wrong solution efficiently still fails the user; requirements work exposes the misunderstanding while it is cheap to fix.",
            },
        ],
        "keywords": ["requirements engineering", "functional requirement", "non-functional requirement", "elicitation", "validation", "requirements management"],
    },
    "nodes": [
        {
            "id": "t4-problem",
            "conceptId": "real-problem",
            "title": "Start from the problem, not the requested solution",
            "explanation": "When a student says “I need an app”, that describes a possible solution, not necessarily the problem. Perhaps they need a reliable way to see deadlines, or perhaps course announcements are scattered. Requirements engineering discovers the need before committing to a solution.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "What requirements engineering covers",
                    "content": "Discovering, analyzing, documenting, validating and managing what the system must do and the qualities it must have.",
                },
                {
                    "kind": "why",
                    "title": "Solution statements hide problems",
                    "content": "If you build the requested app without checking the need, you may deliver the wrong thing very efficiently.",
                },
            ],
            "example": "“I need an app” might really mean “I keep missing deadlines because announcements are scattered”.",
            "question": {
                "prompt": "A student says “I need an app”. What is the first requirements step?",
                "choices": [
                    {"id": "problem", "text": "Find out what problem the app should solve and who has it"},
                    {"id": "build", "text": "Start building the app immediately"},
                    {"id": "features", "text": "List every feature the app could have"},
                ],
            },
            "outcomes": {
                "problem": {
                    "feedback": "Right: understand the need before choosing a solution.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-functional",
                },
                "build": {
                    "feedback": "Not quite: building fast can deliver the wrong thing.",
                    "remediation": "First discover the underlying need; otherwise efficient delivery still fails the user.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "solution-as-requirement",
                    "nextNodeId": "t4-problem",
                    "reexplainNodeId": "t4-problem-reexplain",
                },
                "features": {
                    "feedback": "Not quite: a feature list is not a problem statement.",
                    "remediation": "Features are possible solutions; requirements work starts from who needs what and why.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "features-before-need",
                    "nextNodeId": "t4-problem",
                    "reexplainNodeId": "t4-problem-reexplain",
                },
            },
            "keywords": ["problem", "solution", "need", "stakeholder"],
            "choiceExplanations": {
                "problem": "Correct: clarify the need first.",
                "build": "Not quite: that skips discovery.",
                "features": "Not quite: features are not the problem.",
            },
        },
        {
            "id": "t4-problem-reexplain",
            "kind": "reexplain",
            "conceptId": "real-problem",
            "title": "Breaking it down: separate the need from the solution",
            "explanation": "Ask “what would this app let you do?” and “what happens today without it?”. The answers describe the need; the app is only one way to meet it.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Need versus solution",
                    "content": "Need: see all deadlines in one place. Solutions: an app, a weekly email, a calendar feed.",
                },
            ],
            "example": "If announcements are scattered, consolidating them may matter more than a new app.",
            "question": {
                "prompt": "The real issue is that course announcements are scattered. Which is the better requirement direction?",
                "choices": [
                    {"id": "need", "text": "Students need one reliable place to see deadlines and announcements"},
                    {"id": "app", "text": "Build a mobile app with a chat feature"},
                ],
            },
            "outcomes": {
                "need": {
                    "feedback": "Right: it states the need, not a chosen solution.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-functional",
                },
                "app": {
                    "feedback": "Careful: that is a solution without a stated need.",
                    "remediation": "A requirement should describe what users need; the solution should be chosen after comparing options.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "solution-as-requirement",
                    "nextNodeId": "t4-functional",
                },
            },
            "keywords": ["need", "solution"],
            "choiceExplanations": {
                "need": "Correct: the need comes first.",
                "app": "Not quite: that is a solution.",
            },
        },
        {
            "id": "t4-functional",
            "conceptId": "functional-requirements",
            "title": "Functional requirements describe behaviour",
            "explanation": "A functional requirement states a service or response the system must provide. A good one names the trigger, the expected behaviour and any relevant conditions, for example: “When a student selects a course, the system shall display its current topics.”",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Forms",
                    "content": "Use cases, user stories or detailed statements. A user story explains who needs the capability and why: “As a student, I want to see upcoming deadlines so I can plan my study time.”",
                },
                {
                    "kind": "why",
                    "title": "Make it testable",
                    "content": "Acceptance criteria turn a story into something the team can check: given this situation, when this happens, then this is the expected result.",
                },
            ],
            "example": "Trigger: student selects a course. Behavior: show current topics. Condition: topics exist for that course.",
            "question": {
                "prompt": "Which is a functional requirement?",
                "choices": [
                    {"id": "behavior", "text": "When a student selects a course, the system shall display its current topics"},
                    {"id": "performance", "text": "The course list shall load within two seconds for 95% of requests"},
                    {"id": "accessibility", "text": "The interface shall be usable with a screen reader"},
                ],
            },
            "outcomes": {
                "behavior": {
                    "feedback": "Right: it states a service the system provides.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-nfr",
                },
                "performance": {
                    "feedback": "Not quite: that is a quality constraint.",
                    "remediation": "Speed is a non-functional requirement; a functional one describes behaviour such as displaying topics after a selection.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nfr-is-functional",
                    "nextNodeId": "t4-functional",
                    "reexplainNodeId": "t4-functional-reexplain",
                },
                "accessibility": {
                    "feedback": "Not quite: accessibility is a quality, not a service.",
                    "remediation": "It constrains how the system must be usable; a functional requirement names a specific behaviour or response.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nfr-is-functional",
                    "nextNodeId": "t4-functional",
                    "reexplainNodeId": "t4-functional-reexplain",
                },
            },
            "keywords": ["functional requirement", "trigger", "use case", "user story", "acceptance criteria"],
            "choiceExplanations": {
                "behavior": "Correct: an observable service.",
                "performance": "Not quite: that is non-functional.",
                "accessibility": "Not quite: that is a quality.",
            },
        },
        {
            "id": "t4-functional-reexplain",
            "kind": "reexplain",
            "conceptId": "functional-requirements",
            "title": "Breaking it down: behaviour versus quality",
            "explanation": "Ask what the system does versus how well it must do it. “Display the topics” is something it does; “within two seconds” is how well. Both matter, but only the first is functional.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The split",
                    "content": "Functional → an action or response. Non-functional → a constraint on speed, security, availability, usability and so on.",
                },
            ],
            "example": "“The system shall email a reminder before a deadline” is functional; “the email shall arrive within one minute” is non-functional.",
            "question": {
                "prompt": "A user story says: “As a student, I want to see upcoming deadlines so I can plan my study time.” What makes it testable?",
                "choices": [
                    {"id": "criteria", "text": "Acceptance criteria that define expected behavior"},
                    {"id": "format", "text": "The story format alone"},
                ],
            },
            "outcomes": {
                "criteria": {
                    "feedback": "Right: acceptance criteria make completion checkable.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-nfr",
                },
                "format": {
                    "feedback": "Careful: a story explains who and why, but not exactly what counts as done.",
                    "remediation": "Add acceptance criteria so the team can test whether the behaviour is correct.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "story-is-enough",
                    "nextNodeId": "t4-nfr",
                },
            },
            "keywords": ["user story", "acceptance criteria"],
            "choiceExplanations": {
                "criteria": "Correct: testable criteria complete the story.",
                "format": "Not quite: format alone is not testable.",
            },
        },
        {
            "id": "t4-nfr",
            "conceptId": "non-functional-requirements",
            "title": "Non-functional requirements describe quality",
            "explanation": "A non-functional requirement constrains or describes qualities such as performance, security, availability, usability, accessibility and maintainability. “The system should be fast” is too vague to verify; state a measurable condition, context and threshold where possible.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Measurable beats vague",
                    "content": "Weak: “the system should be fast”. Strong: “For $95\\%$ of requests, the course list shall load within two seconds under the expected peak load.”",
                },
                {
                    "kind": "why",
                    "title": "Qualities can conflict",
                    "content": "Stronger security may add interaction steps; higher availability may increase cost. Requirements should make these trade-offs explicit.",
                },
            ],
            "example": "“Students can quickly find a topic” becomes testable only after naming who searches, what fields are searched, what results look like, and how speed is measured.",
            "question": {
                "prompt": "Which is a well-written non-functional requirement?",
                "choices": [
                    {"id": "measurable", "text": "For $95\\%$ of requests, the course list shall load within two seconds under expected peak load"},
                    {"id": "vague", "text": "The system should be fast"},
                    {"id": "functional", "text": "The system shall let students enroll in courses"},
                ],
            },
            "outcomes": {
                "measurable": {
                    "feedback": "Right: it states a metric, context and threshold.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-elicitation",
                },
                "vague": {
                    "feedback": "Not quite: nobody can verify “fast”.",
                    "remediation": "Add a measurable condition, the context, and a threshold, such as 95% of requests under two seconds at peak load.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vague-quality-goal",
                    "nextNodeId": "t4-nfr",
                    "reexplainNodeId": "t4-nfr-reexplain",
                },
                "functional": {
                    "feedback": "Not quite: that describes behaviour, not a quality.",
                    "remediation": "Enrolling is a functional service; non-functional requirements constrain qualities like performance or security.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "functional-is-nfr",
                    "nextNodeId": "t4-nfr",
                    "reexplainNodeId": "t4-nfr-reexplain",
                },
            },
            "keywords": ["non-functional requirement", "performance", "security", "availability", "measurable"],
            "choiceExplanations": {
                "measurable": "Correct: metric, context and threshold.",
                "vague": "Not quite: unverifiable.",
                "functional": "Not quite: that is behaviour.",
            },
        },
        {
            "id": "t4-nfr-reexplain",
            "kind": "reexplain",
            "conceptId": "non-functional-requirements",
            "title": "Breaking it down: metric, context, threshold",
            "explanation": "A testable quality requirement answers three questions: what is measured, under which conditions, and how good is good enough. Without all three, no one can agree when it passes.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Three pieces",
                    "content": "Metric (load time), context (peak load, course list), threshold (two seconds for $95\\%$ of requests).",
                },
            ],
            "example": "“The app is secure” becomes: “When a student opens their grades without a valid session, the system shall deny access and log the attempt.”",
            "question": {
                "prompt": "Why is “the system should be fast” a poor requirement?",
                "choices": [
                    {"id": "unverifiable", "text": "It has no measurable condition, context or threshold, so no one can verify it"},
                    {"id": "short", "text": "It is too short to be a requirement"},
                ],
            },
            "outcomes": {
                "unverifiable": {
                    "feedback": "Right: without numbers and context it cannot be tested.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-elicitation",
                },
                "short": {
                    "feedback": "Careful: length is not the issue.",
                    "remediation": "A short requirement can be precise; this one lacks a metric, context and threshold.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "vague-quality-goal",
                    "nextNodeId": "t4-elicitation",
                },
            },
            "keywords": ["metric", "threshold", "context"],
            "choiceExplanations": {
                "unverifiable": "Correct: nothing can be measured.",
                "short": "Not quite: brevity is not the problem.",
            },
        },
        {
            "id": "t4-elicitation",
            "conceptId": "elicitation",
            "title": "Elicit requirements from everyone affected",
            "explanation": "Elicitation means drawing out information from stakeholders. Interviews surface goals, observation shows actual workarounds, workshops build agreement, surveys reach many people, document analysis recovers rules, and prototypes help people react to concrete examples.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Who is a stakeholder",
                    "content": "Users, customers, operators, regulators and anyone affected by the system. Their goals may conflict.",
                },
                {
                    "kind": "why",
                    "title": "Why use several techniques",
                    "content": "Each reveals different things. Recording only the loudest request can miss important needs.",
                },
            ],
            "example": "Staff say registration is simple, but observation shows they re-enter data in a spreadsheet every morning.",
            "question": {
                "prompt": "The team needs to know how staff actually handle registration workarounds. Which technique fits best?",
                "choices": [
                    {"id": "observe", "text": "Observation of staff at work"},
                    {"id": "survey", "text": "A survey asking users to guess what staff do"},
                    {"id": "none", "text": "No elicitation: the developer already knows the process"},
                ],
            },
            "outcomes": {
                "observe": {
                    "feedback": "Right: observation shows actual work, not just reported work.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-manage",
                },
                "survey": {
                    "feedback": "Not quite: surveys are useful, but they capture what people report, not what they actually do.",
                    "remediation": "For real workarounds, watch the work; observation reveals the steps people do not mention.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "elicitation-technique-blind",
                    "nextNodeId": "t4-elicitation",
                    "reexplainNodeId": "t4-elicitation-reexplain",
                },
                "none": {
                    "feedback": "Not quite: assumptions about the process are exactly what elicitation tests.",
                    "remediation": "Talk to and observe the people affected before trusting your model of their work.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "developer-knows-process",
                    "nextNodeId": "t4-elicitation",
                    "reexplainNodeId": "t4-elicitation-reexplain",
                },
            },
            "keywords": ["elicitation", "stakeholder", "interview", "observation", "prototype"],
            "choiceExplanations": {
                "observe": "Correct: observation reveals real workarounds.",
                "survey": "Not quite: it misses actual behavior.",
                "none": "Not quite: assumptions must be checked.",
            },
        },
        {
            "id": "t4-elicitation-reexplain",
            "kind": "reexplain",
            "conceptId": "elicitation",
            "title": "Breaking it down: match the technique to what you need",
            "explanation": "Need goals? Interview. Need actual behavior? Observe. Need reactions to an idea? Prototype. Need many opinions? Survey. Need formal rules? Analyze documents. No single technique shows everything.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Technique to evidence",
                    "content": "Interview → goals. Observation → workarounds. Prototype → reactions. Survey → breadth. Documents → rules.",
                },
            ],
            "example": "A prototype can reveal that users find a workflow confusing even when they said it was fine in an interview.",
            "question": {
                "prompt": "Stakeholders disagree: students want faster registration, staff want more checks. What should the team do?",
                "choices": [
                    {"id": "all", "text": "Elicit from all affected groups and record the conflicting goals"},
                    {"id": "loud", "text": "Follow the loudest request"},
                ],
            },
            "outcomes": {
                "all": {
                    "feedback": "Right: conflicting goals must be surfaced and balanced explicitly.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-manage",
                },
                "loud": {
                    "feedback": "Careful: the loudest request may not represent the most important need.",
                    "remediation": "Collect goals from every affected group, then prioritize with the conflicts visible.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "loudest-stakeholder-wins",
                    "nextNodeId": "t4-manage",
                },
            },
            "keywords": ["stakeholder conflict", "elicitation"],
            "choiceExplanations": {
                "all": "Correct: gather and record conflicts.",
                "loud": "Not quite: volume is not priority.",
            },
        },
        {
            "id": "t4-manage",
            "conceptId": "analysis-validation-management",
            "title": "Analyze, validate and manage change",
            "explanation": "Analysis checks whether requirements are feasible, consistent, prioritized and complete enough to guide design. Validation asks whether they describe the system people actually need. Requirements management records versions, decisions, dependencies and change impact.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Three activities",
                    "content": "**Analyze**: feasible, consistent, prioritized, complete enough. **Validate**: reviews, scenarios, acceptance tests and prototypes expose misunderstandings early. **Manage**: versions, decisions, dependencies, impact.",
                },
                {
                    "kind": "why",
                    "title": "Change is expected",
                    "content": "Requirements change as users learn and the environment changes. Management is not refusing change; it is understanding the consequences before committing.",
                },
            ],
            "example": "A prototype shows that a “simple” filter is confusing; the change is recorded, its impact assessed, and the requirement revised deliberately.",
            "question": {
                "prompt": "A requirement changes after users see a prototype. What does requirements management do?",
                "choices": [
                    {"id": "impact", "text": "Records versions, decisions, dependencies and change impact before committing"},
                    {"id": "refuse", "text": "Refuses the change to protect the plan"},
                    {"id": "ignore", "text": "Ignores it until release"},
                ],
            },
            "outcomes": {
                "impact": {
                    "feedback": "Right: understand the consequences, then decide.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "refuse": {
                    "feedback": "Not quite: management is not resistance to change.",
                    "remediation": "It tracks the change and its consequences so the team can decide deliberately, not block it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "management-means-refusing-change",
                    "nextNodeId": None,
                    "reexplainNodeId": "t4-manage-reexplain",
                },
                "ignore": {
                    "feedback": "Not quite: ignoring change hides its cost.",
                    "remediation": "Record the change, assess its impact, and update the requirement and its tests deliberately.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "management-means-ignoring-change",
                    "nextNodeId": None,
                    "reexplainNodeId": "t4-manage-reexplain",
                },
            },
            "keywords": ["analysis", "validation", "requirements management", "change impact"],
            "choiceExplanations": {
                "impact": "Correct: assess before committing.",
                "refuse": "Not quite: change is not forbidden.",
                "ignore": "Not quite: hidden change is costly.",
            },
        },
        {
            "id": "t4-manage-reexplain",
            "kind": "reexplain",
            "conceptId": "analysis-validation-management",
            "title": "Breaking it down: right requirements versus right system",
            "explanation": "Validation is about the right requirements: do they describe what people actually need? Verification, later, is about whether the built system meets those requirements. Reviews, scenarios, acceptance tests and prototypes are validation tools because they expose misunderstanding early.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two questions",
                    "content": "Validation: did we specify the right thing? Verification: did we build what we specified?",
                },
            ],
            "example": "A prototype that users reject is a successful validation: it prevented building the wrong system.",
            "question": {
                "prompt": "What is the purpose of validation?",
                "choices": [
                    {"id": "right", "text": "Checking that the requirements describe the system people actually need"},
                    {"id": "verify", "text": "Proving that every requirement is implemented"},
                ],
            },
            "outcomes": {
                "right": {
                    "feedback": "Right: validation checks the needs, not the implementation.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "verify": {
                    "feedback": "Careful: that is verification.",
                    "remediation": "Validation asks whether we chose the right requirements; verification checks the system against them.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "validation-equals-verification",
                    "nextNodeId": None,
                },
            },
            "keywords": ["validation", "verification"],
            "choiceExplanations": {
                "right": "Correct: validate the need.",
                "verify": "Not quite: that is verification.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-se-t4.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-se-t4", **enc}, f, ensure_ascii=False)
    print("cos201-se-t4 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
