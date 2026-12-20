import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t2-route",
    "foundation": {
        "title": "Foundation: a process model is a route through uncertain work",
        "explanation": "Building software is like organizing a journey: some constraints are known early, while other details become clear only along the way. A software process model describes how a team organizes requirements, design, coding, testing, delivery and feedback. No model is best for every project; the right choice depends on how stable the requirements are, how costly a mistake would be, how quickly users need working software, and how much feedback is available.",
        "sections": [
            {
                "kind": "formal",
                "title": "Four questions that choose a process",
                "content": "Are requirements stable? What does a late mistake cost? How soon do users need working software? How much feedback can the team get? A regulated project may even mix agile iteration with formal records and approvals.",
            },
            {
                "kind": "why",
                "title": "Judge by outcomes",
                "content": "A process is useful when it helps deliver valuable software reliably and learn from change, not when its ceremonies merely resemble a textbook diagram.",
            },
        ],
        "keywords": ["process model", "waterfall", "iterative", "agile", "spiral", "feedback"],
    },
    "nodes": [
        {
            "id": "t2-route",
            "conceptId": "process-choice",
            "title": "A process model is a route, not a rule",
            "explanation": "A process model describes how a team organizes activities such as requirements, design, coding, testing, delivery and feedback. No model is best for every project: the fit depends on requirement stability, the cost of a mistake, how soon users need working software, and how much feedback is available.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The context signals",
                    "content": "Stable requirements favor up-front planning. Frequent feedback favors iteration. Big technical or safety unknowns favor risk-driven work. A stream of small changes favors Kanban or continuous delivery.",
                },
                {
                    "kind": "why",
                    "title": "Tendencies, not rigid rules",
                    "content": "These are tendencies: a regulated project may use agile iteration while keeping formal records and approvals.",
                },
            ],
            "example": "A payroll system with legally fixed rules and an experimental student-support app may need different processes.",
            "question": {
                "prompt": "A team is choosing a process model. Which factor should drive the choice?",
                "choices": [
                    {"id": "context", "text": "Requirement stability, the cost of mistakes, how soon users need software, and available feedback"},
                    {"id": "best", "text": "Which model is universally best"},
                    {"id": "ceremony", "text": "How closely the meetings match a textbook diagram"},
                ],
            },
            "outcomes": {
                "context": {
                    "feedback": "Right: the project's uncertainty and risk decide the fit.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-waterfall",
                },
                "best": {
                    "feedback": "Not quite: no model is best for every project.",
                    "remediation": "Match the model to requirement stability, mistake cost, urgency and feedback rather than looking for a universal winner.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "one-best-process",
                    "nextNodeId": "t2-route",
                    "reexplainNodeId": "t2-route-reexplain",
                },
                "ceremony": {
                    "feedback": "Not quite: ceremony is not the measure.",
                    "remediation": "A process is good when it helps deliver valuable software reliably and learn from change, not when its meetings look like a diagram.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ceremony-equals-process",
                    "nextNodeId": "t2-route",
                    "reexplainNodeId": "t2-route-reexplain",
                },
            },
            "keywords": ["process model", "context", "requirements stability", "risk"],
            "choiceExplanations": {
                "context": "Correct: context decides the fit.",
                "best": "Not quite: there is no universal best model.",
                "ceremony": "Not quite: ceremonies are not the goal.",
            },
        },
        {
            "id": "t2-route-reexplain",
            "kind": "reexplain",
            "conceptId": "process-choice",
            "title": "Breaking it down: match the model to the uncertainty",
            "explanation": "Stable requirements and expensive late changes favor sequential planning. Frequent feedback and shifting priorities favor iterative or agile cycles. Major technical or safety unknowns favor risk-driven work. A continuous stream of small changes favors Kanban or continuous delivery.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Signal to tendency",
                    "content": "Stable + formal → sequential. Changing + feedback-rich → iterative or agile. High risk → spiral-style investigation. Continuous small changes → Kanban.",
                },
            ],
            "example": "A legally fixed payroll rule set is a signal for careful up-front planning.",
            "question": {
                "prompt": "Requirements are fixed by law, approvals are formal, and a late design change would be very costly. Which tendency fits?",
                "choices": [
                    {"id": "sequential", "text": "More sequential planning, such as waterfall"},
                    {"id": "agile", "text": "Agile cycles with no up-front planning"},
                ],
            },
            "outcomes": {
                "sequential": {
                    "feedback": "Right: stability and expensive mistakes favor planning up front.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-waterfall",
                },
                "agile": {
                    "feedback": "Careful: context points the other way here.",
                    "remediation": "When requirements are stable and late changes are costly, sequential planning reduces risk; agile also plans, but this project's uncertainty is low.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "process-choice-ignores-context",
                    "nextNodeId": "t2-waterfall",
                },
            },
            "keywords": ["context", "sequential", "agile"],
            "choiceExplanations": {
                "sequential": "Correct: stable and costly-to-change favors up-front planning.",
                "agile": "Not quite: this context favors sequential planning.",
            },
        },
        {
            "id": "t2-waterfall",
            "conceptId": "waterfall",
            "title": "Waterfall runs ordered phases with late feedback",
            "explanation": "Waterfall organizes work into ordered phases, often requirements, design, implementation, testing, deployment and maintenance. Each phase is expected to produce information or artifacts used by the next.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "When it fits",
                    "content": "Stable requirements, formal approvals, and a high cost of changing a design late.",
                },
                {
                    "kind": "why",
                    "title": "The trade-off",
                    "content": "Dependencies and documentation are visible, but working software and user feedback may arrive late; incorrect assumptions can survive several phases before they are discovered.",
                },
            ],
            "example": "If a wrong requirement is found only during testing, the design and code built on it must be reworked.",
            "question": {
                "prompt": "When does the waterfall model fit a project best?",
                "choices": [
                    {"id": "stable", "text": "When requirements are stable, approvals are formal and late design changes are expensive"},
                    {"id": "always", "text": "Always: ordered phases are the safest default"},
                    {"id": "early", "text": "When users must react to working software early"},
                ],
            },
            "outcomes": {
                "stable": {
                    "feedback": "Right: stable requirements make late feedback less dangerous.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-iterative",
                },
                "always": {
                    "feedback": "Not quite: ordered phases are not always safest.",
                    "remediation": "When requirements are uncertain, late feedback lets wrong assumptions live through many phases; a more iterative route reduces that risk.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "waterfall-always-safest",
                    "nextNodeId": "t2-waterfall",
                    "reexplainNodeId": "t2-waterfall-reexplain",
                },
                "early": {
                    "feedback": "Not quite: waterfall delivers working software late.",
                    "remediation": "If users must react early, choose a process that produces an early working increment instead.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "waterfall-delivers-early",
                    "nextNodeId": "t2-waterfall",
                    "reexplainNodeId": "t2-waterfall-reexplain",
                },
            },
            "keywords": ["waterfall", "phases", "documentation", "late feedback"],
            "choiceExplanations": {
                "stable": "Correct: stable requirements suit ordered phases.",
                "always": "Not quite: uncertainty makes it risky.",
                "early": "Not quite: waterfall gives feedback late.",
            },
        },
        {
            "id": "t2-waterfall-reexplain",
            "kind": "reexplain",
            "conceptId": "waterfall",
            "title": "Breaking it down: where does feedback arrive?",
            "explanation": "In waterfall, feedback mostly arrives after implementation, often at testing or deployment. That is fine when assumptions are already stable, and expensive when they are not. The model is not literally “never go back”: real projects revisit decisions, but backtracking is costly because later work rests on earlier assumptions.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The cost of being wrong late",
                    "content": "A requirement mistake found in testing forces rework of design and code, not just the requirement document.",
                },
            ],
            "example": "A team that discovers a misread rule only at acceptance testing pays for the whole design built on it.",
            "question": {
                "prompt": "What is the main weakness of waterfall?",
                "choices": [
                    {"id": "late", "text": "Working software and user feedback arrive late, so wrong assumptions survive several phases"},
                    {"id": "never", "text": "It literally forbids returning to an earlier phase"},
                ],
            },
            "outcomes": {
                "late": {
                    "feedback": "Right: late feedback makes wrong assumptions expensive.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-iterative",
                },
                "never": {
                    "feedback": "Careful: projects do revisit decisions.",
                    "remediation": "The issue is not a formal prohibition but the cost: backtracking is expensive because later work depends on earlier assumptions.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "waterfall-never-revisits",
                    "nextNodeId": "t2-iterative",
                },
            },
            "keywords": ["feedback", "rework", "backtracking"],
            "choiceExplanations": {
                "late": "Correct: late feedback is the weakness.",
                "never": "Not quite: revisiting happens; it is just expensive.",
            },
        },
        {
            "id": "t2-iterative",
            "conceptId": "iterative-incremental",
            "title": "Iterative work improves; incremental work delivers slices",
            "explanation": "Iterative development revisits and improves a solution through repeated cycles. Incremental development delivers parts of the product in useful slices. Teams often do both: release a small working capability, learn from its use, and improve it in the next cycle.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two axes",
                    "content": "**Iterative** = refine in cycles. **Incremental** = ship useful slices.",
                },
                {
                    "kind": "why",
                    "title": "Why combine them",
                    "content": "For a course portal, an early increment might support viewing courses; later increments add progress tracking and reminders, each improved after use.",
                },
            ],
            "example": "Each delivery gives users something testable before the entire product is finished.",
            "question": {
                "prompt": "A course portal first ships course viewing, then adds progress tracking and reminders. What is this?",
                "choices": [
                    {"id": "incremental", "text": "Incremental delivery of useful slices"},
                    {"id": "waterfall", "text": "Waterfall, because features are ordered"},
                    {"id": "bigbang", "text": "Big-bang delivery: everything at the end"},
                ],
            },
            "outcomes": {
                "incremental": {
                    "feedback": "Right: each release adds a usable slice.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-agile",
                },
                "waterfall": {
                    "feedback": "Not quite: order alone does not make it waterfall.",
                    "remediation": "Waterfall is one pass through phases per deliverable; here each release adds a working slice and feeds learning.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "any-order-is-waterfall",
                    "nextNodeId": "t2-iterative",
                    "reexplainNodeId": "t2-iterative-reexplain",
                },
                "bigbang": {
                    "feedback": "Not quite: the whole point is early, useful slices.",
                    "remediation": "Big-bang delivery waits for everything; incremental delivery ships part of the product early.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "increment-equals-finished",
                    "nextNodeId": "t2-iterative",
                    "reexplainNodeId": "t2-iterative-reexplain",
                },
            },
            "keywords": ["iterative", "incremental", "increment", "feedback"],
            "choiceExplanations": {
                "incremental": "Correct: useful slices, delivered over time.",
                "waterfall": "Not quite: this is not a single sequential pass.",
                "bigbang": "Not quite: delivery is early and partial.",
            },
        },
        {
            "id": "t2-iterative-reexplain",
            "kind": "reexplain",
            "conceptId": "iterative-incremental",
            "title": "Breaking it down: what does an early increment buy?",
            "explanation": "An increment gives users something testable early. Their reaction is evidence the team can use before building the rest, which reduces the risk of building the wrong thing.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Slice, test, learn",
                    "content": "A smaller release produces feedback sooner and cheaper than a full product.",
                },
            ],
            "example": "Testing course search with students next week beats waiting until the whole portal is built.",
            "question": {
                "prompt": "Why release an early increment of the course portal?",
                "choices": [
                    {"id": "learn", "text": "It gives users something testable and the team learns before building more"},
                    {"id": "finished", "text": "It proves the whole product is finished"},
                ],
            },
            "outcomes": {
                "learn": {
                    "feedback": "Right: early evidence reduces risk.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-agile",
                },
                "finished": {
                    "feedback": "Careful: an increment is one slice.",
                    "remediation": "It is not the finished product; it exists so users can test it and the team can learn.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "increment-equals-finished",
                    "nextNodeId": "t2-agile",
                },
            },
            "keywords": ["increment", "feedback", "risk"],
            "choiceExplanations": {
                "learn": "Correct: early evidence.",
                "finished": "Not quite: it is a slice, not the whole.",
            },
        },
        {
            "id": "t2-agile",
            "conceptId": "agile-scrum-kanban",
            "title": "Agile shortens feedback loops; Scrum and Kanban organize the work",
            "explanation": "Agile is a family of approaches that values short feedback loops, collaboration and adapting plans as learning happens. It does not mean no planning or no documentation: planning is revisited as evidence changes.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Scrum in one paragraph",
                    "content": "A team works in time-boxed **sprints**, selects work, produces a usable increment, and inspects progress and obstacles. The **product backlog** is an ordered list of work. The product owner helps prioritize value, the Scrum Master supports the process, and developers create the increment. These are accountabilities, not simply job titles.",
                },
                {
                    "kind": "formal",
                    "title": "Kanban",
                    "content": "Kanban visualizes work through stages and limits work in progress. Limiting simultaneous work reveals bottlenecks and encourages finishing tasks before starting too many new ones.",
                },
            ],
            "example": "A team that holds every ceremony but ships nothing has agile rituals without agile outcomes.",
            "question": {
                "prompt": "Which statement about Agile is correct?",
                "choices": [
                    {"id": "adapt", "text": "It values short feedback loops and adapts plans as evidence changes"},
                    {"id": "none", "text": "It means no planning and no documentation"},
                    {"id": "ceremony", "text": "It succeeds when every ceremony is followed"},
                ],
            },
            "outcomes": {
                "adapt": {
                    "feedback": "Right: feedback and adaptation are the point.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-spiral",
                },
                "none": {
                    "feedback": "Not quite: agile is not planning-free.",
                    "remediation": "It keeps planning and documentation that add value, but revisits them as evidence changes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "agile-means-no-planning",
                    "nextNodeId": "t2-agile",
                    "reexplainNodeId": "t2-agile-reexplain",
                },
                "ceremony": {
                    "feedback": "Not quite: ceremonies are means, not the goal.",
                    "remediation": "Judge the process by whether it helps deliver valuable software and learn, not by ceremony compliance.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ceremony-equals-success",
                    "nextNodeId": "t2-agile",
                    "reexplainNodeId": "t2-agile-reexplain",
                },
            },
            "keywords": ["agile", "sprint", "backlog", "Scrum", "Kanban", "work in progress"],
            "choiceExplanations": {
                "adapt": "Correct: short loops and adaptation.",
                "none": "Not quite: planning and documentation remain.",
                "ceremony": "Not quite: ceremonies are not the outcome.",
            },
        },
        {
            "id": "t2-agile-reexplain",
            "kind": "reexplain",
            "conceptId": "agile-scrum-kanban",
            "title": "Breaking it down: backlog, sprint, increment",
            "explanation": "In Scrum, the backlog holds ordered work, a sprint is a time-box, and the increment is the usable result. The roles are accountabilities: prioritize value, support the process, and build the increment.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Three words",
                    "content": "Backlog = ordered work. Sprint = time-box. Increment = usable result.",
                },
            ],
            "example": "If a sprint produces nothing usable, the time-box ran but the increment did not.",
            "question": {
                "prompt": "In Scrum, what is the product backlog?",
                "choices": [
                    {"id": "ordered", "text": "An ordered list of work, prioritized for value"},
                    {"id": "meetings", "text": "The set of meetings held during a sprint"},
                ],
            },
            "outcomes": {
                "ordered": {
                    "feedback": "Right: it is the ordered work list.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-spiral",
                },
                "meetings": {
                    "feedback": "Careful: meetings are ceremonies, not the backlog.",
                    "remediation": "The backlog is the ordered list of work; ceremonies organize when the team inspects and plans it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "backlog-is-meetings",
                    "nextNodeId": "t2-spiral",
                },
            },
            "keywords": ["backlog", "sprint", "increment"],
            "choiceExplanations": {
                "ordered": "Correct: ordered work.",
                "meetings": "Not quite: that is a different thing.",
            },
        },
        {
            "id": "t2-spiral",
            "conceptId": "spiral-risk",
            "title": "The spiral model repeats cycles to reduce risk",
            "explanation": "The spiral model organizes development into repeated cycles that emphasize identifying and reducing risk. Each cycle sets objectives, examines alternatives and risks, develops or evaluates a solution, and plans the next cycle.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "When it helps",
                    "content": "Large, high-risk systems where an unknown, such as technical feasibility, safety or performance, must be investigated early.",
                },
                {
                    "kind": "why",
                    "title": "The cost",
                    "content": "It requires skilled risk analysis and may be excessive for a small, well-understood project. And a process is only good if it helps deliver value and learn, not if its ceremonies look right.",
                },
            ],
            "example": "A medical-device team may prototype a safety assumption before committing to a full design.",
            "question": {
                "prompt": "The spiral model is most useful when…",
                "choices": [
                    {"id": "risk", "text": "A large system has major technical or safety unknowns to investigate early"},
                    {"id": "small", "text": "A small, well-understood project needs heavy process"},
                    {"id": "stable", "text": "Requirements are stable and nothing is risky"},
                ],
            },
            "outcomes": {
                "risk": {
                    "feedback": "Right: the cycles exist to reduce real risk.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "small": {
                    "feedback": "Not quite: heavy risk cycles may be excessive there.",
                    "remediation": "Spiral-style work pays off when risk is real; a small, understood project gains little from it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "spiral-for-everything",
                    "nextNodeId": None,
                    "reexplainNodeId": "t2-spiral-reexplain",
                },
                "stable": {
                    "feedback": "Not quite: the spiral is risk-driven.",
                    "remediation": "With no significant risk, the risk analysis cycles add cost without much benefit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "spiral-without-risk",
                    "nextNodeId": None,
                    "reexplainNodeId": "t2-spiral-reexplain",
                },
            },
            "keywords": ["spiral", "risk", "prototype", "risk analysis"],
            "choiceExplanations": {
                "risk": "Correct: high risk is the reason to use it.",
                "small": "Not quite: it may be overkill.",
                "stable": "Not quite: the spiral exists to reduce risk.",
            },
        },
        {
            "id": "t2-spiral-reexplain",
            "kind": "reexplain",
            "conceptId": "spiral-risk",
            "title": "Breaking it down: each cycle is a risk decision",
            "explanation": "A spiral cycle asks: what are we trying to achieve, what could go wrong, which alternatives reduce that risk, what did we learn, and what comes next? Documentation is a byproduct of those decisions.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The cycle",
                    "content": "Objectives → alternatives and risks → develop or evaluate → plan the next cycle.",
                },
            ],
            "example": "Testing a performance assumption with a prototype is a risk-reduction cycle.",
            "question": {
                "prompt": "Why does each spiral cycle examine alternatives and risks before developing?",
                "choices": [
                    {"id": "reduce", "text": "To reduce risk before committing more effort"},
                    {"id": "docs", "text": "To produce more documentation than waterfall"},
                ],
            },
            "outcomes": {
                "reduce": {
                    "feedback": "Right: risk reduction drives the cycle.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "docs": {
                    "feedback": "Careful: documentation is not the purpose.",
                    "remediation": "The cycle exists to decide and reduce risk; documents merely record the decisions.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "spiral-is-documentation",
                    "nextNodeId": None,
                },
            },
            "keywords": ["risk", "alternatives", "cycle"],
            "choiceExplanations": {
                "reduce": "Correct: risk first.",
                "docs": "Not quite: documents are a byproduct.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-se-t2.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-se-t2", **enc}, f, ensure_ascii=False)
    print("cos201-se-t2 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
