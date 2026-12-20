import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t5-coupling",
    "foundation": {
        "title": "Foundation: design is judged by how safely it can change",
        "explanation": "Software changes because users' needs, rules and environments change. A design is valuable when a small, expected change can be made without breaking unrelated parts. Coupling asks how many other parts must know about a component; cohesion asks whether a component's work belongs together. SOLID and GRASP are named guidelines for applying those two ideas.",
        "sections": [
            {
                "kind": "formal",
                "title": "Two measures of design",
                "content": "**Coupling** is dependence between modules; lower coupling is generally better. **Cohesion** is how closely a module's responsibilities fit together; higher cohesion is generally better.",
            },
            {
                "kind": "why",
                "title": "Principles are tools, not slogans",
                "content": "Each principle addresses a likely change or testing problem. Maximum abstraction is not the goal: for a small stable feature an extra interface may add more complexity than it removes.",
            },
        ],
        "keywords": ["coupling", "cohesion", "SOLID", "GRASP", "responsibility"],
    },
    "nodes": [
        {
            "id": "t5-coupling",
            "conceptId": "coupling-cohesion",
            "title": "Coupling is dependence; cohesion is belonging",
            "explanation": "Coupling describes how dependent modules are on one another. Cohesion describes how closely a module's responsibilities fit together. Lower coupling and stronger cohesion generally make systems easier to understand and change.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two questions to ask",
                    "content": "**Coupling**: how many other parts must know about this component? **Cohesion**: does this component's work belong together?",
                },
                {
                    "kind": "why",
                    "title": "Boundaries reduce shared knowledge",
                    "content": "Interfaces and clear boundaries limit what one module must know about another.",
                },
            ],
            "example": "A page that embeds SQL for a database detail is coupled to it: changing the schema forces edits in every page.",
            "question": {
                "prompt": "Changing one database detail forces edits across every page. What does this most directly show?",
                "choices": [
                    {"id": "tight", "text": "Tight coupling"},
                    {"id": "low-cohesion", "text": "Low cohesion"},
                    {"id": "high-cohesion", "text": "High cohesion"},
                ],
            },
            "outcomes": {
                "tight": {
                    "feedback": "Right: many modules depend on the same detail, so a change ripples.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-solid",
                },
                "low-cohesion": {
                    "feedback": "Not quite: cohesion is about responsibilities inside one module, not knowledge shared across modules.",
                    "remediation": "When a change to one detail forces edits in many places, the problem is dependence between modules: coupling.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-coupling-with-cohesion",
                    "nextNodeId": "t5-coupling",
                    "reexplainNodeId": "t5-coupling-reexplain",
                },
                "high-cohesion": {
                    "feedback": "Not quite: high cohesion is desirable, and it would not force edits across pages.",
                    "remediation": "The symptom is shared knowledge spread across modules, which is tight coupling.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-coupling-with-cohesion",
                    "nextNodeId": "t5-coupling",
                    "reexplainNodeId": "t5-coupling-reexplain",
                },
            },
            "keywords": ["coupling", "cohesion", "module boundary"],
            "choiceExplanations": {
                "tight": "Correct: the database detail is known everywhere.",
                "low-cohesion": "Not quite: that would be unrelated jobs inside one module.",
                "high-cohesion": "Not quite: high cohesion is a good property, not this symptom.",
            },
        },
        {
            "id": "t5-coupling-reexplain",
            "kind": "reexplain",
            "conceptId": "coupling-cohesion",
            "title": "Breaking it down: name the symptom",
            "explanation": "Ask the two questions separately. Does one module know too much about another? That is coupling. Are unrelated jobs packed into one module? That is cohesion.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Separate the axes",
                    "content": "A database detail leaking into pages: coupling. String helpers, date formatting and network calls in one utility class: cohesion.",
                },
            ],
            "example": "Moving all SQL into one repository class lowers coupling for the pages that no longer know it.",
            "question": {
                "prompt": "A utility class contains string helpers, date formatting and network calls. Which quality is low?",
                "choices": [
                    {"id": "cohesion", "text": "Cohesion"},
                    {"id": "coupling", "text": "Coupling"},
                ],
            },
            "outcomes": {
                "cohesion": {
                    "feedback": "Right: the responsibilities do not belong together.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-solid",
                },
                "coupling": {
                    "feedback": "Careful: the problem is inside one module, not between modules.",
                    "remediation": "Cohesion measures whether a module's responsibilities fit together; unrelated jobs in one class is low cohesion.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-coupling-with-cohesion",
                    "nextNodeId": "t5-solid",
                },
            },
            "keywords": ["cohesion", "coupling"],
            "choiceExplanations": {
                "cohesion": "Correct: unrelated responsibilities in one unit.",
                "coupling": "Not quite: coupling is dependence between modules.",
            },
        },
        {
            "id": "t5-solid",
            "conceptId": "solid-srp-ocp",
            "title": "One reason to change; extend without rewriting",
            "explanation": "The Single Responsibility Principle says a class should have one coherent responsibility, or one main reason to change. It does not mean one class per method. The Open-Closed Principle says stable code should be open to extension but closed to repeated modification.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "SRP and OCP",
                    "content": "SRP: do not bundle unrelated policies. OCP: a payment workflow with a `PaymentMethod` interface gains a new method by adding an implementation, not by editing its conditional logic.",
                },
                {
                    "kind": "why",
                    "title": "Different complaints",
                    "content": "SRP complains about reasons to change inside one class; OCP complains about editing stable code to add a variant.",
                },
            ],
            "example": "Adding `CryptoPayment implements PaymentMethod` should not require touching the checkout loop.",
            "question": {
                "prompt": "A payment workflow edits its if/else chain for every new payment type. Which principle most directly guides you to a `PaymentMethod` interface?",
                "choices": [
                    {"id": "ocp", "text": "Open-Closed Principle"},
                    {"id": "srp", "text": "Single Responsibility Principle"},
                    {"id": "lsp", "text": "Liskov Substitution Principle"},
                ],
            },
            "outcomes": {
                "ocp": {
                    "feedback": "Right: extend by adding an implementation, not by editing the workflow.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-lsp",
                },
                "srp": {
                    "feedback": "Not quite: SRP is about one reason to change per class.",
                    "remediation": "The symptom is that stable workflow code is modified for each extension, which is what OCP addresses.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-srp-with-ocp",
                    "nextNodeId": "t5-solid",
                    "reexplainNodeId": "t5-solid-reexplain",
                },
                "lsp": {
                    "feedback": "Not quite: LSP concerns subtypes honoring a parent's contract.",
                    "remediation": "No substitution is at issue here; adding a payment type should not edit the workflow, which is OCP.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-lsp-with-ocp",
                    "nextNodeId": "t5-solid",
                    "reexplainNodeId": "t5-solid-reexplain",
                },
            },
            "keywords": ["single responsibility", "open-closed", "interface"],
            "choiceExplanations": {
                "ocp": "Correct: extension without modification.",
                "srp": "Not quite: that is about reasons to change.",
                "lsp": "Not quite: that is about subtype contracts.",
            },
        },
        {
            "id": "t5-solid-reexplain",
            "kind": "reexplain",
            "conceptId": "solid-srp-ocp",
            "title": "Breaking it down: count reasons to change, then extensions",
            "explanation": "First ask what forces edits inside this class: unrelated policies mean SRP is the issue. Then ask whether adding a variant requires editing stable code: if yes, OCP is the issue.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Method count is irrelevant",
                    "content": "SRP is about reasons to change, not the number of methods: one method can mix config reading, sockets and HTML rendering.",
                },
            ],
            "example": "A class with one method that reads config, opens a socket and renders HTML has several unrelated reasons to change.",
            "question": {
                "prompt": "A class has one public method, but that method reads config, opens sockets and renders HTML. Does SRP object?",
                "choices": [
                    {"id": "yes", "text": "Yes: it has several unrelated reasons to change"},
                    {"id": "no", "text": "No: SRP only counts methods, and there is one"},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": "Right: one method can still mix unrelated responsibilities.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-lsp",
                },
                "no": {
                    "feedback": "Careful: SRP is not a method-count rule.",
                    "remediation": "Ask what changes would force edits: config, network and rendering are different reasons, so the responsibility is not single.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "srp-counts-methods",
                    "nextNodeId": "t5-lsp",
                },
            },
            "keywords": ["single responsibility", "reason to change"],
            "choiceExplanations": {
                "yes": "Correct: several forces for change.",
                "no": "Not quite: the method count is the wrong measure.",
            },
        },
        {
            "id": "t5-lsp",
            "conceptId": "liskov-substitution",
            "title": "A subtype must keep the parent's promises",
            "explanation": "A subtype should be usable wherever its parent type is expected without breaking promised behaviour. Inheritance must preserve the contract, not just reuse fields.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The substitution test",
                    "content": "If code holds an `Account` and calls `withdraw`, every `Account` subtype must honor what `withdraw` promises.",
                },
                {
                    "kind": "why",
                    "title": "Reuse is not the point",
                    "content": "Sharing fields is convenient, but behaviour is the contract the caller relies on.",
                },
            ],
            "example": "`SavingsAccount` overriding withdrawal so ordinary withdrawals fail unexpectedly can break code that only knows `Account`.",
            "question": {
                "prompt": "`SavingsAccount extends Account` but overrides `withdraw` to fail for ordinary withdrawals that `Account` promises to allow. Which principle is violated?",
                "choices": [
                    {"id": "lsp", "text": "Liskov Substitution Principle"},
                    {"id": "isp", "text": "Interface Segregation Principle"},
                    {"id": "dip", "text": "Dependency Inversion Principle"},
                ],
            },
            "outcomes": {
                "lsp": {
                    "feedback": "Right: the subtype broke the parent's promised behaviour.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-dip",
                },
                "isp": {
                    "feedback": "Not quite: ISP is about clients depending on methods they do not use.",
                    "remediation": "The broken promise here is between subtype and supertype, which is LSP.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-isp-with-lsp",
                    "nextNodeId": "t5-lsp",
                    "reexplainNodeId": "t5-lsp-reexplain",
                },
                "dip": {
                    "feedback": "Not quite: DIP is about depending on abstractions rather than concrete details.",
                    "remediation": "No dependency direction is at issue; the subtype failed to honor the parent's contract.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-dip-with-lsp",
                    "nextNodeId": "t5-lsp",
                    "reexplainNodeId": "t5-lsp-reexplain",
                },
            },
            "keywords": ["Liskov substitution", "contract", "subtype"],
            "choiceExplanations": {
                "lsp": "Correct: promised behaviour was weakened.",
                "isp": "Not quite: no unused-method dependency here.",
                "dip": "Not quite: that is about abstraction direction.",
            },
        },
        {
            "id": "t5-lsp-reexplain",
            "kind": "reexplain",
            "conceptId": "liskov-substitution",
            "title": "Breaking it down: can the subtype stand in?",
            "explanation": "Take a method that accepts the parent type. Substitute each subtype mentally and check every promise the parent makes. Adding behaviour is fine; removing or weakening promised behaviour is not.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Add is fine, weaken is not",
                    "content": "A subtype may add methods. It may not reject inputs the parent accepts or fail operations the parent promises.",
                },
            ],
            "example": "A `Square extends Rectangle` that ignores `setWidth` breaks the promise that width changes.",
            "question": {
                "prompt": "A subtype adds an extra method. Is LSP violated?",
                "choices": [
                    {"id": "no", "text": "No: LSP breaks only when promised behaviour is broken"},
                    {"id": "yes", "text": "Yes: subtypes may not add methods"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: extension is allowed; weakening the contract is not.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-dip",
                },
                "yes": {
                    "feedback": "Careful: LSP is about the parent's contract, not about forbidding additions.",
                    "remediation": "Subtypes routinely add methods; LSP only objects when code written for the parent misbehaves.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "lsp-forbids-extension",
                    "nextNodeId": "t5-dip",
                },
            },
            "keywords": ["LSP", "subtype contract"],
            "choiceExplanations": {
                "no": "Correct: additions are fine.",
                "yes": "Not quite: additions do not violate substitutes.",
            },
        },
        {
            "id": "t5-dip",
            "conceptId": "dependency-inversion",
            "title": "Policy depends on abstractions, not details",
            "explanation": "High-level policy should depend on abstractions rather than concrete low-level details. A report service can depend on a `Repository` interface instead of constructing a specific database connection; dependency injection supplies the implementation.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The direction flips",
                    "content": "Both the policy and the detail depend on the interface, inverting the usual top-down dependence.",
                },
                {
                    "kind": "why",
                    "title": "Testability follows",
                    "content": "With an injected interface, a test can substitute a fake repository without a database.",
                },
            ],
            "example": "`ReportService(Repository repo)` can receive `SqlRepository` in production and `InMemoryRepository` in tests.",
            "question": {
                "prompt": "A report service constructs a concrete database connection internally. Which refactor best follows Dependency Inversion?",
                "choices": [
                    {"id": "inject", "text": "Depend on a `Repository` interface and inject an implementation"},
                    {"id": "methods", "text": "Add every database method to the service"},
                    {"id": "extend", "text": "Make the service extend the database class"},
                ],
            },
            "outcomes": {
                "inject": {
                    "feedback": "Right: policy names the abstraction; the implementation is supplied.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-grasp",
                },
                "methods": {
                    "feedback": "Not quite: that increases the service's dependence on database details.",
                    "remediation": "DIP moves policy away from details; expose the operations it needs as an interface and inject a concrete implementation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dip-means-more-details",
                    "nextNodeId": "t5-dip",
                    "reexplainNodeId": "t5-dip-reexplain",
                },
                "extend": {
                    "feedback": "Not quite: inheriting from the detail keeps policy tied to it.",
                    "remediation": "Depend on an abstraction instead, and let a caller or framework pass in the concrete class.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dip-means-inherit-detail",
                    "nextNodeId": "t5-dip",
                    "reexplainNodeId": "t5-dip-reexplain",
                },
            },
            "keywords": ["dependency inversion", "dependency injection", "interface"],
            "choiceExplanations": {
                "inject": "Correct: depend on the abstraction.",
                "methods": "Not quite: that deepens detail dependence.",
                "extend": "Not quite: that ties policy to the detail.",
            },
        },
        {
            "id": "t5-dip-reexplain",
            "kind": "reexplain",
            "conceptId": "dependency-inversion",
            "title": "Breaking it down: who constructs the concrete object?",
            "explanation": "The policy class should name only the interface. Something at the edge (a caller, a framework, a composition root) chooses and constructs the concrete implementation and passes it in.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Separate use from construction",
                    "content": "Using an abstraction and constructing a detail are different jobs; only the second needs to know the concrete class.",
                },
            ],
            "example": "`new ReportService(new SqlRepository())` in `main`, while `ReportService` only knows `Repository`.",
            "question": {
                "prompt": "A service depends on an interface. Who should construct the concrete implementation?",
                "choices": [
                    {"id": "caller", "text": "A caller or framework injects it"},
                    {"id": "service", "text": "The service itself must instantiate it"},
                ],
            },
            "outcomes": {
                "caller": {
                    "feedback": "Right: construction belongs at the edge.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-grasp",
                },
                "service": {
                    "feedback": "Careful: if the service constructs the detail, it still depends on it.",
                    "remediation": "Inject the implementation from outside; the service should mention only the interface.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dip-service-instantiates",
                    "nextNodeId": "t5-grasp",
                },
            },
            "keywords": ["dependency injection", "composition root"],
            "choiceExplanations": {
                "caller": "Correct: injection from outside.",
                "service": "Not quite: that keeps the detail dependence.",
            },
        },
        {
            "id": "t5-grasp",
            "conceptId": "grasp",
            "title": "GRASP assigns responsibilities deliberately",
            "explanation": "GRASP offers principles for deciding which class should do what: Information Expert (assign responsibility to the object with the needed information), Controller (give a system operation to a suitable coordinator), Low Coupling and High Cohesion (guide boundaries), and Polymorphism (vary behaviour by type without a growing chain of conditionals).",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Information Expert",
                    "content": "A `Course` knows its enrolled students, so it can answer the enrollment count itself.",
                },
                {
                    "kind": "why",
                    "title": "Controller coordinates",
                    "content": "A registration service coordinates course and student objects without owning every detail.",
                },
            ],
            "example": "Instead of a `CourseManager` reaching into `Course` fields, let `Course` answer `enrollmentCount()`.",
            "question": {
                "prompt": "A `Course` object knows its enrolled students. Which GRASP principle assigns the enrollment-count responsibility to `Course`?",
                "choices": [
                    {"id": "expert", "text": "Information Expert"},
                    {"id": "controller", "text": "Controller"},
                    {"id": "polymorphism", "text": "Polymorphism"},
                ],
            },
            "outcomes": {
                "expert": {
                    "feedback": "Right: the object with the information does the work.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "controller": {
                    "feedback": "Not quite: Controller assigns a system operation to a coordinator.",
                    "remediation": "This question is about which object already holds the data, which is Information Expert.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-controller-with-expert",
                    "nextNodeId": None,
                    "reexplainNodeId": "t5-grasp-reexplain",
                },
                "polymorphism": {
                    "feedback": "Not quite: Polymorphism lets behaviour vary by type.",
                    "remediation": "No type variation is involved in counting enrollment; the deciding factor is who has the data.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-polymorphism-with-expert",
                    "nextNodeId": None,
                    "reexplainNodeId": "t5-grasp-reexplain",
                },
            },
            "keywords": ["GRASP", "information expert", "controller", "polymorphism"],
            "choiceExplanations": {
                "expert": "Correct: data and responsibility together.",
                "controller": "Not quite: no system operation is being coordinated.",
                "polymorphism": "Not quite: no type-based variation here.",
            },
        },
        {
            "id": "t5-grasp-reexplain",
            "kind": "reexplain",
            "conceptId": "grasp",
            "title": "Breaking it down: who already has the data?",
            "explanation": "For a responsibility, list the information it needs, then find the object that already stores it. That object is the expert. A controller only coordinates operations that span several objects.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Follow the data",
                    "content": "If `Order` holds the line items, it can compute the total without exposing them to anyone else.",
                },
            ],
            "example": "A `Cart` that holds its items computes `itemCount()` itself.",
            "question": {
                "prompt": "Who should compute an `Order` total when `Order` holds its line items?",
                "choices": [
                    {"id": "order", "text": "The `Order` itself"},
                    {"id": "service", "text": "A separate service that holds no order data"},
                ],
            },
            "outcomes": {
                "order": {
                    "feedback": "Right: the expert owns the data.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "service": {
                    "feedback": "Careful: the service would have to pull the items out of `Order`.",
                    "remediation": "Assign the responsibility to the object with the necessary information: `Order`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-controller-with-expert",
                    "nextNodeId": None,
                },
            },
            "keywords": ["information expert"],
            "choiceExplanations": {
                "order": "Correct: data owner computes.",
                "service": "Not quite: it lacks the data.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-se-t5.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-se-t5", **enc}, f, ensure_ascii=False)
    print("cos201-se-t5 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
