import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t1-crisis",
    "foundation": {
        "title": "Foundation: complexity outgrew informal programming, so software engineering emerged",
        "explanation": "Early programs were small enough for one person to understand end to end. As software grew to run aircraft, keep financial records and manage large organizations, informal ways of planning and building produced late, unreliable, hard-to-maintain systems. The 1968 NATO conference named this the software crisis and helped establish software engineering: a systematic, disciplined and measurable approach to the whole life of software.",
        "sections": [
            {
                "kind": "formal",
                "title": "Programming versus software engineering",
                "content": "**Programming** writes and changes code. **Software engineering** coordinates the full life of a product: understanding the need, deciding what to build, designing it, implementing it, testing it, deploying it and maintaining it.",
            },
            {
                "kind": "why",
                "title": "Why “engineering” was provocative",
                "content": "It claimed that software should be developed with disciplined processes and evidence, not only by individual craftsmanship.",
            },
        ],
        "keywords": ["software crisis", "NATO 1968", "software engineering", "lifecycle", "complexity"],
    },
    "nodes": [
        {
            "id": "t1-crisis",
            "conceptId": "software-crisis",
            "title": "The software crisis: complexity outgrew informal practice",
            "explanation": "As computers became more powerful, organizations asked software to control aircraft, keep financial records and manage large systems. Teams and codebases grew, but planning and building often stayed informal. Projects were then late or over budget, unreliable after delivery, difficult to maintain, or failed to meet what users actually needed.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Symptoms",
                    "content": "Late or over-budget projects, unreliable systems after delivery, expensive maintenance, and software that misses the user's real need.",
                },
                {
                    "kind": "why",
                    "title": "Not simply bad coding",
                    "content": "The core problem was coordination: requirements, design, testing, teams and change all needed organized methods.",
                },
            ],
            "example": "A registration system that runs on one developer's laptop but loses registrations at peak time is a crisis symptom, not a success.",
            "question": {
                "prompt": "Which statement best describes the software crisis?",
                "choices": [
                    {"id": "complexity", "text": "Large software was often late, over budget, unreliable or hard to maintain"},
                    {"id": "coding", "text": "Programmers were unable to write code at all"},
                    {"id": "universal", "text": "Every software project failed"},
                ],
            },
            "outcomes": {
                "complexity": {
                    "feedback": "Right: those recurring difficulties are what the crisis names.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-nato",
                },
                "coding": {
                    "feedback": "Not quite: the crisis was not a lack of coding ability.",
                    "remediation": "The difficulty was coordinating requirements, design, testing, teams and change as systems grew, not writing individual lines of code.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "crisis-is-only-coding",
                    "nextNodeId": "t1-crisis",
                    "reexplainNodeId": "t1-crisis-reexplain",
                },
                "universal": {
                    "feedback": "Not quite: the crisis describes recurring difficulties, not universal failure.",
                    "remediation": "It is not a claim that every project fails; it is the pattern that appears when complexity grows faster than a team can plan, coordinate, verify and maintain.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "every-project-fails",
                    "nextNodeId": "t1-crisis",
                    "reexplainNodeId": "t1-crisis-reexplain",
                },
            },
            "keywords": ["software crisis", "complexity", "maintenance", "requirements"],
            "choiceExplanations": {
                "complexity": "Correct: the crisis is about late, unreliable, unmaintainable systems.",
                "coding": "Not quite: coding ability was not the core issue.",
                "universal": "Not quite: it describes recurring difficulties, not every project.",
            },
        },
        {
            "id": "t1-crisis-reexplain",
            "kind": "reexplain",
            "conceptId": "software-crisis",
            "title": "Breaking it down: what actually went wrong?",
            "explanation": "The crisis was not that nobody could program. Growing systems demanded coordination that informal practice did not provide: agreeing on requirements, designing, testing, managing change and organizing teams.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Four failure modes",
                    "content": "Late or over budget, unreliable, hard to maintain, and wrong for the user.",
                },
            ],
            "example": "A delivered app that users cannot use for the main task, and that the team cannot safely change, is still a failure.",
            "question": {
                "prompt": "An app is delivered on time, but users cannot complete the main task and the team cannot safely change it. Was delivery alone enough to establish success?",
                "choices": [
                    {"id": "no", "text": "No: user needs and maintainability are part of the engineering problem"},
                    {"id": "yes", "text": "Yes: shipping on time is what success means"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: on-time delivery without usable, maintainable software is not success.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-nato",
                },
                "yes": {
                    "feedback": "Careful: a schedule is only one dimension.",
                    "remediation": "If users cannot do the main task and the team cannot change the system safely, the product fails on quality and maintainability even if it shipped on time.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "delivery-implies-success",
                    "nextNodeId": "t1-nato",
                },
            },
            "keywords": ["maintainability", "user needs"],
            "choiceExplanations": {
                "no": "Correct: delivery alone does not make a system successful.",
                "yes": "Not quite: user needs and maintainability count too.",
            },
        },
        {
            "id": "t1-nato",
            "conceptId": "nato-1968",
            "title": "NATO 1968 named the problem and the field",
            "explanation": "At a 1968 NATO conference, researchers and practitioners discussed the crisis and helped establish the term software engineering. The word “engineering” was deliberately provocative: software should be developed systematically, with disciplined processes and evidence, not only by individual craftsmanship.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "What the conference did",
                    "content": "It made the scale of the problem visible and encouraged a field focused on repeatable, organized development.",
                },
                {
                    "kind": "why",
                    "title": "What it did not do",
                    "content": "It did not instantly solve the crisis or create one universal method.",
                },
            ],
            "example": "“Software engineering” became a name people could organize research, education and practice around.",
            "question": {
                "prompt": "What did the 1968 NATO conference actually accomplish?",
                "choices": [
                    {"id": "named", "text": "It established the term software engineering and made the problem visible"},
                    {"id": "solved", "text": "It solved the software crisis with one universal method"},
                ],
            },
            "outcomes": {
                "named": {
                    "feedback": "Right: it named the field and raised awareness.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-lifecycle",
                },
                "solved": {
                    "feedback": "Not quite: no universal method came out of it.",
                    "remediation": "The conference helped make the problem visible; methods and practices were developed afterward and vary by project.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nato-solved-crisis",
                    "nextNodeId": "t1-nato",
                    "reexplainNodeId": "t1-nato-reexplain",
                },
            },
            "keywords": ["NATO 1968", "software engineering", "discipline"],
            "choiceExplanations": {
                "named": "Correct: it named and publicized the problem.",
                "solved": "Not quite: the crisis was not ended by one method.",
            },
        },
        {
            "id": "t1-nato-reexplain",
            "kind": "reexplain",
            "conceptId": "nato-1968",
            "title": "Breaking it down: naming is not solving",
            "explanation": "The conference gave the problem a name and a direction. A name helps a field organize, share evidence and build methods, but it does not by itself fix projects. There was no single agreed method afterward.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Name versus method",
                    "content": "A name identifies the field. A method says how to work. Methods came later, and different projects use different ones.",
                },
            ],
            "example": "“Medicine” names a field, but it does not mean one treatment fits every patient.",
            "question": {
                "prompt": "After NATO 1968, was there one agreed method for building all software?",
                "choices": [
                    {"id": "no", "text": "No: the conference encouraged a field; methods came later and vary by project"},
                    {"id": "yes", "text": "Yes: the conference defined the universal method"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: it named the field, not a single method.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-lifecycle",
                },
                "yes": {
                    "feedback": "Careful: the conference did not produce one universal method.",
                    "remediation": "It made the problem visible; the right process depends on the system's size, risk, users and rate of change.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "nato-solved-crisis",
                    "nextNodeId": "t1-lifecycle",
                },
            },
            "keywords": ["method", "discipline"],
            "choiceExplanations": {
                "no": "Correct: naming a field is not defining one method.",
                "yes": "Not quite: no universal method was agreed.",
            },
        },
        {
            "id": "t1-lifecycle",
            "conceptId": "programming-vs-se",
            "title": "Programming writes code; engineering covers the whole lifecycle",
            "explanation": "Programming writes and changes code. Software engineering coordinates the full life of a product: understanding a need, deciding what to build, designing it, implementing it, testing it, deploying it and maintaining it.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "More than code",
                    "content": "For a student registration system, the team must understand registration rules, handle peak demand, protect student records, test unusual cases, train staff and repair defects after launch.",
                },
                {
                    "kind": "why",
                    "title": "Why code alone fails",
                    "content": "A program that runs on a developer's laptop but loses registrations at peak time is not a successful system.",
                },
            ],
            "example": "A feature is not done when it compiles; it is done when it is tested, deployable, secure enough and maintainable.",
            "question": {
                "prompt": "A team builds a student registration system. Which task is software engineering rather than only programming?",
                "choices": [
                    {"id": "engineering", "text": "Handling peak registration demand and protecting student records"},
                    {"id": "coding", "text": "Writing the registration code"},
                    {"id": "none", "text": "Nothing: engineering is just programming at a larger scale"},
                ],
            },
            "outcomes": {
                "engineering": {
                    "feedback": "Right: that is lifecycle work beyond writing code.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-response",
                },
                "coding": {
                    "feedback": "Not quite: writing code is the programming part.",
                    "remediation": "Engineering also covers requirements, design, security, testing, deployment and maintenance around the code.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "se-equals-programming",
                    "nextNodeId": "t1-lifecycle",
                    "reexplainNodeId": "t1-lifecycle-reexplain",
                },
                "none": {
                    "feedback": "Not quite: engineering is not merely bigger programming.",
                    "remediation": "It adds activities that decide whether the system is useful, safe, testable and maintainable, not just whether the code runs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "se-is-bigger-programming",
                    "nextNodeId": "t1-lifecycle",
                    "reexplainNodeId": "t1-lifecycle-reexplain",
                },
            },
            "keywords": ["programming", "lifecycle", "requirements", "maintenance"],
            "choiceExplanations": {
                "engineering": "Correct: operational and security concerns are engineering work.",
                "coding": "Not quite: that is the programming part.",
                "none": "Not quite: the lifecycle is wider than code.",
            },
        },
        {
            "id": "t1-lifecycle-reexplain",
            "kind": "reexplain",
            "conceptId": "programming-vs-se",
            "title": "Breaking it down: list everything around the code",
            "explanation": "Take any feature and list the work around the code: who needs it, what rules apply, what could go wrong, how it is tested, how it is deployed, who fixes it later. That list is the engineering scope.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Around the code",
                    "content": "Need → requirements → design → code → test → deploy → maintain.",
                },
            ],
            "example": "Login code needs a threat model, password rules, tests, deployment and a plan for fixing bugs.",
            "question": {
                "prompt": "A team writes the code but never tests peak load or protects student data. What is missing?",
                "choices": [
                    {"id": "eng", "text": "The engineering activities around the code"},
                    {"id": "nothing", "text": "Nothing: code is the deliverable"},
                ],
            },
            "outcomes": {
                "eng": {
                    "feedback": "Right: testing, security and operations are part of the system.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-response",
                },
                "nothing": {
                    "feedback": "Careful: untested, insecure code is not a delivered system.",
                    "remediation": "Peak-load behaviour and data protection decide whether the system works in use, so they belong to engineering.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "se-equals-programming",
                    "nextNodeId": "t1-response",
                },
            },
            "keywords": ["lifecycle", "testing", "security"],
            "choiceExplanations": {
                "eng": "Correct: the surrounding work is missing.",
                "nothing": "Not quite: code alone is not a working system.",
            },
        },
        {
            "id": "t1-response",
            "conceptId": "engineering-response",
            "title": "The engineering response organizes complexity and risk",
            "explanation": "Software engineering applies organized methods to control complexity and risk: requirements to agree on the problem, architecture to divide it, version control to coordinate changes, reviews to catch mistakes and tests to provide evidence that behaviour matches expectations.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The toolkit",
                    "content": "Requirements, architecture, version control, reviews and tests each answer a different question about the system.",
                },
                {
                    "kind": "why",
                    "title": "What it buys",
                    "content": "Not perfection: it makes decisions and failures easier to detect, explain and correct. The right process depends on the system's size, risk, users and rate of change.",
                },
            ],
            "example": "A failing test is cheaper than a failed registration day: the evidence arrives before users are affected.",
            "question": {
                "prompt": "What do engineering practices such as requirements, reviews and tests actually guarantee?",
                "choices": [
                    {"id": "evidence", "text": "Better evidence and easier detection of failures, not perfection"},
                    {"id": "perfect", "text": "Perfect software with no defects"},
                    {"id": "same", "text": "That every project should follow the same process"},
                ],
            },
            "outcomes": {
                "evidence": {
                    "feedback": "Right: the practices improve visibility and correction, not perfection.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-definition",
                },
                "perfect": {
                    "feedback": "Not quite: no set of practices guarantees zero defects.",
                    "remediation": "They make decisions and failures easier to detect, explain and correct; they do not eliminate mistakes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "practices-guarantee-perfection",
                    "nextNodeId": "t1-response",
                    "reexplainNodeId": "t1-response-reexplain",
                },
                "same": {
                    "feedback": "Not quite: there is no single right process.",
                    "remediation": "The right process depends on the system's size, risk, users and rate of change.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-process-fits-all",
                    "nextNodeId": "t1-response",
                    "reexplainNodeId": "t1-response-reexplain",
                },
            },
            "keywords": ["requirements", "architecture", "version control", "reviews", "tests"],
            "choiceExplanations": {
                "evidence": "Correct: better evidence, not perfection.",
                "perfect": "Not quite: defects can still slip through.",
                "same": "Not quite: process choice depends on context.",
            },
        },
        {
            "id": "t1-response-reexplain",
            "kind": "reexplain",
            "conceptId": "engineering-response",
            "title": "Breaking it down: what each practice is for",
            "explanation": "Match each practice to the question it answers: requirements (what problem?), architecture (how to divide it?), version control (who changed what?), reviews (what did we miss?), tests (does behaviour match expectations?).",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Pair them up",
                    "content": "Requirements → the problem. Architecture → the structure. Version control → coordination. Reviews → inspection. Tests → evidence of behaviour.",
                },
            ],
            "example": "A test that fails tells you behaviour does not match expectations; a review may catch the mistake before the test is even run.",
            "question": {
                "prompt": "Which practice gives evidence that behaviour matches expectations?",
                "choices": [
                    {"id": "tests", "text": "Tests"},
                    {"id": "reviews", "text": "Reviews"},
                ],
            },
            "outcomes": {
                "tests": {
                    "feedback": "Right: tests execute the system and compare behaviour with expectations.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-definition",
                },
                "reviews": {
                    "feedback": "Careful: reviews catch mistakes by inspection.",
                    "remediation": "Inspection is useful, but behaviour is checked by running tests against expectations.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "practices-interchangeable",
                    "nextNodeId": "t1-definition",
                },
            },
            "keywords": ["tests", "reviews"],
            "choiceExplanations": {
                "tests": "Correct: tests check behaviour.",
                "reviews": "Not quite: reviews inspect; tests provide behavioural evidence.",
            },
        },
        {
            "id": "t1-definition",
            "conceptId": "modern-definition",
            "title": "The modern definition: systematic, disciplined, measurable, evolving",
            "explanation": "Software engineering is the systematic, disciplined and measurable approach to developing, operating, maintaining and evolving software. Systematic: a considered process rather than improvisation. Disciplined: consistent technical decisions and quality checks. Measurable: evidence such as tests, defect rates, delivery progress and user outcomes. Evolving: software keeps changing after its first release.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Each word matters",
                    "content": "**Systematic** → a considered process. **Disciplined** → consistent decisions and checks. **Measurable** → evidence. **Evolving** → change after release.",
                },
                {
                    "kind": "why",
                    "title": "Why the words matter",
                    "content": "A team that only improvises, never measures, or assumes the first release is the end is missing part of the definition.",
                },
            ],
            "example": "Tracking defect rates is measurable; rewriting a module after feedback is evolving.",
            "question": {
                "prompt": "A team uses test results, defect rates and user outcomes to decide what to fix next. Which word of the definition does that illustrate?",
                "choices": [
                    {"id": "measurable", "text": "Measurable"},
                    {"id": "systematic", "text": "Systematic"},
                    {"id": "evolving", "text": "Evolving"},
                ],
            },
            "outcomes": {
                "measurable": {
                    "feedback": "Right: the team decides from evidence.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "systematic": {
                    "feedback": "Not quite: systematic is about having a considered process.",
                    "remediation": "Using evidence to decide is the measurable part; systematic refers to following a process rather than improvising.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "definition-words-confused",
                    "nextNodeId": None,
                    "reexplainNodeId": "t1-definition-reexplain",
                },
                "evolving": {
                    "feedback": "Not quite: evolving is about change after release.",
                    "remediation": "The evidence-based decision is measurable; evolving means the software continues to change over time.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "definition-words-confused",
                    "nextNodeId": None,
                    "reexplainNodeId": "t1-definition-reexplain",
                },
            },
            "keywords": ["systematic", "disciplined", "measurable", "evolving"],
            "choiceExplanations": {
                "measurable": "Correct: evidence drives the decision.",
                "systematic": "Not quite: that word is about process.",
                "evolving": "Not quite: that word is about continuing change.",
            },
        },
        {
            "id": "t1-definition-reexplain",
            "kind": "reexplain",
            "conceptId": "modern-definition",
            "title": "Breaking it down: one word per commitment",
            "explanation": "Systematic = a considered process. Disciplined = consistent decisions and quality checks. Measurable = evidence such as tests and defect rates. Evolving = software keeps changing after release.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Map the words",
                    "content": "Process → systematic. Consistency → disciplined. Evidence → measurable. Change after release → evolving.",
                },
            ],
            "example": "A team that ships version 1 and then maintains it for years is acting on the evolving part.",
            "question": {
                "prompt": "Which word of the definition is about continuing to change software after its first release?",
                "choices": [
                    {"id": "evolving", "text": "Evolving"},
                    {"id": "measurable", "text": "Measurable"},
                ],
            },
            "outcomes": {
                "evolving": {
                    "feedback": "Right: evolving covers change after release.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "measurable": {
                    "feedback": "Careful: measurable is about evidence.",
                    "remediation": "Continued change after release is the evolving part; measurable is about using tests, defect rates and outcomes as evidence.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "definition-words-confused",
                    "nextNodeId": None,
                },
            },
            "keywords": ["evolving", "measurable"],
            "choiceExplanations": {
                "evolving": "Correct: change after release.",
                "measurable": "Not quite: that word is about evidence.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-se-t1.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-se-t1", **enc}, f, ensure_ascii=False)
    print("cos201-se-t1 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
