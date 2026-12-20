import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t8-class",
    "foundation": {
        "title": "Foundation: exam answers start from the concept, not the syntax",
        "explanation": "In an OOP exam question, first name the concept being tested: state, visibility, inheritance, polymorphism, exception handling, collections or file I/O. Then choose a small design that demonstrates it and trace the result. Correct reasoning makes the code easier to write and debug.",
        "sections": [
            {
                "kind": "formal",
                "title": "The four things to name",
                "content": "Which class owns each field, whether a method is public or private, which implementation runs, and what happens for invalid input.",
            },
            {
                "kind": "why",
                "title": "Precision over decoration",
                "content": "A short Account with a private balance and a validating deposit demonstrates encapsulation better than ten empty getters and setters.",
            },
        ],
        "keywords": ["OOP", "encapsulation", "inheritance", "polymorphism", "dynamic dispatch", "exception", "collection"],
    },
    "nodes": [
        {
            "id": "t8-class",
            "conceptId": "class-design",
            "title": "private final fields: hide state, fix it after construction",
            "explanation": "A class describes common structure; an object is one instance. `private` stops outside code from touching the field, and `final` means it is assigned once, in the constructor, and cannot be reassigned.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Dog example",
                    "content": "```java\nclass Dog {\n    private final String name;\n    Dog(String name) { this.name = name; }\n    public void bark() { System.out.println(name + \" says woof\"); }\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Why both modifiers?",
                    "content": "`private` is about who can see it; `final` is about whether it can change. They answer different questions.",
                },
            ],
            "example": "`new Dog(\"Rex\").bark()` prints `Rex says woof`.",
            "question": {
                "prompt": "In `private final String name;`, what does `final` guarantee?",
                "choices": [
                    {"id": "once", "text": "It cannot be reassigned after the constructor runs"},
                    {"id": "visible", "text": "It is visible to every class"},
                    {"id": "never", "text": "It can never be read"},
                ],
            },
            "outcomes": {
                "once": {
                    "feedback": "Right: one assignment, then locked.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-encapsulation",
                },
                "visible": {
                    "feedback": "Not quite: visibility is controlled by `private`, not `final`.",
                    "remediation": "`final` = assigned once; `private` = hidden from other classes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "final-means-visible",
                    "nextNodeId": "t8-class",
                    "reexplainNodeId": "t8-class-reexplain",
                },
                "never": {
                    "feedback": "Not quite: it can be read freely, just not reassigned.",
                    "remediation": "Reading is fine; a second assignment after construction does not compile.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "final-means-unreadable",
                    "nextNodeId": "t8-class",
                    "reexplainNodeId": "t8-class-reexplain",
                },
            },
            "keywords": ["class", "object", "private", "final", "constructor"],
            "choiceExplanations": {
                "once": "Correct: single assignment.",
                "visible": "Not quite: that is private's job.",
                "never": "Not quite: reads are allowed.",
            },
        },
        {
            "id": "t8-class-reexplain",
            "kind": "reexplain",
            "conceptId": "class-design",
            "title": "Breaking it down: one assignment, then locked",
            "explanation": "The constructor assigns name once. After that, any `name = ...` is a compile error. Visibility is a separate modifier.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two modifiers, two jobs",
                    "content": "`private` controls access; `final` controls reassignment.",
                },
            ],
            "example": "`dog.name = \"Max\";` fails: name is private and final.",
            "question": {
                "prompt": "Where may a `final` field be assigned?",
                "choices": [
                    {"id": "ctor", "text": "Once, in the constructor or at declaration"},
                    {"id": "anywhere", "text": "Anywhere in the class, any number of times"},
                ],
            },
            "outcomes": {
                "ctor": {
                    "feedback": "Right: exactly one assignment.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-encapsulation",
                },
                "anywhere": {
                    "feedback": "Not quite: later writes do not compile.",
                    "remediation": "final allows exactly one assignment.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "final-means-visible",
                    "nextNodeId": "t8-encapsulation",
                },
            },
            "keywords": ["final"],
            "choiceExplanations": {
                "ctor": "Correct: assigned once.",
                "anywhere": "Not quite: final forbids later writes.",
            },
        },
        {
            "id": "t8-encapsulation",
            "conceptId": "encapsulation",
            "title": "Encapsulation protects an invariant, not just getters",
            "explanation": "A private balance plus methods that preserve the rule (no negative balance) is encapsulation. Exposing every field with getters and setters gives no protection: any caller can set an invalid value.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Account",
                    "content": "```java\nclass Account {\n    private double balance;\n    public void deposit(double amount) {\n        if (amount <= 0)\n            throw new IllegalArgumentException(\"Amount must be positive\");\n        balance += amount;\n    }\n    public double getBalance() { return balance; }\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "The point",
                    "content": "The object controls its valid state transitions. Getters and setters are a mechanism, not the goal.",
                },
            ],
            "example": "`deposit(-5)` throws instead of making the balance negative.",
            "question": {
                "prompt": "What makes `Account` encapsulated?",
                "choices": [
                    {"id": "invariant", "text": "A private balance and a deposit method that refuses invalid amounts"},
                    {"id": "setters", "text": "A public balance field with getters and setters"},
                    {"id": "getters", "text": "Getters for every field and no other methods"},
                ],
            },
            "outcomes": {
                "invariant": {
                    "feedback": "Right: state is hidden and transitions are controlled.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-dispatch",
                },
                "setters": {
                    "feedback": "Not quite: a public field or setter lets any caller break the rule.",
                    "remediation": "Keep state private and expose operations that preserve the invariant.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-equals-getters",
                    "nextNodeId": "t8-encapsulation",
                    "reexplainNodeId": "t8-encapsulation-reexplain",
                },
                "getters": {
                    "feedback": "Not quite: getters alone do not protect the state.",
                    "remediation": "Encapsulation is about controlled transitions, not the number of accessors.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-equals-getters",
                    "nextNodeId": "t8-encapsulation",
                    "reexplainNodeId": "t8-encapsulation-reexplain",
                },
            },
            "keywords": ["encapsulation", "invariant", "private", "getter", "setter"],
            "choiceExplanations": {
                "invariant": "Correct: hidden state, guarded changes.",
                "setters": "Not quite: that exposes state.",
                "getters": "Not quite: accessors are not protection.",
            },
        },
        {
            "id": "t8-encapsulation-reexplain",
            "kind": "reexplain",
            "conceptId": "encapsulation",
            "title": "Breaking it down: what can go wrong from outside?",
            "explanation": "Ask: can outside code put the object into an invalid state? If a setter accepts any value, yes. If only validating operations touch the field, no.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Guard the rule",
                    "content": "The invariant belongs to the object, so the check belongs in the method that changes state.",
                },
            ],
            "example": "`withdraw(200)` on a balance of 100 must refuse, not go negative.",
            "question": {
                "prompt": "Which design best preserves \"balance never negative\"?",
                "choices": [
                    {"id": "guard", "text": "private balance; withdraw throws if amount > balance"},
                    {"id": "setter", "text": "public balance; callers set it directly"},
                ],
            },
            "outcomes": {
                "guard": {
                    "feedback": "Right: the object enforces its own rule.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-dispatch",
                },
                "setter": {
                    "feedback": "Not quite: a raw field cannot enforce anything.",
                    "remediation": "Hide the field and validate in the operation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-equals-getters",
                    "nextNodeId": "t8-dispatch",
                },
            },
            "keywords": ["invariant"],
            "choiceExplanations": {
                "guard": "Correct: controlled transition.",
                "setter": "Not quite: no protection.",
            },
        },
        {
            "id": "t8-dispatch",
            "conceptId": "polymorphism",
            "title": "The object decides which overridden method runs",
            "explanation": "With `Animal pet = new Cat();`, the declared type is Animal but the object is Cat. Overridden instance methods are chosen at run time from the object, so `pet.sound()` returns `meow`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Trace",
                    "content": "```java\nclass Animal { public String sound() { return \"sound\"; } }\nclass Cat extends Animal {\n    @Override public String sound() { return \"meow\"; }\n}\nAnimal pet = new Cat();\nSystem.out.println(pet.sound());   // meow\n```",
                },
                {
                    "kind": "why",
                    "title": "Compile vs run",
                    "content": "The compiler checks that Animal has sound(); the JVM runs Cat's version because the object is a Cat.",
                },
            ],
            "example": "Change the object to `new Animal()` and the output is `sound`.",
            "question": {
                "prompt": "What does `Animal pet = new Cat(); pet.sound();` print?",
                "choices": [
                    {"id": "meow", "text": "`meow`"},
                    {"id": "sound", "text": "`sound`"},
                    {"id": "error", "text": "A compile error"},
                ],
            },
            "outcomes": {
                "meow": {
                    "feedback": "Right: dynamic dispatch uses the object's type.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-exceptions",
                },
                "sound": {
                    "feedback": "Not quite: that is the declared type's version, not the object's.",
                    "remediation": "Dynamic dispatch follows the object, not the variable type.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "static-type-decides-method",
                    "nextNodeId": "t8-dispatch",
                    "reexplainNodeId": "t8-dispatch-reexplain",
                },
                "error": {
                    "feedback": "Not quite: Animal declares sound(), so the call compiles.",
                    "remediation": "The call is legal; only the implementation is chosen later.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "call-does-not-compile",
                    "nextNodeId": "t8-dispatch",
                    "reexplainNodeId": "t8-dispatch-reexplain",
                },
            },
            "keywords": ["inheritance", "override", "polymorphism", "dynamic dispatch"],
            "choiceExplanations": {
                "meow": "Correct: Cat's override runs.",
                "sound": "Not quite: the variable type is not the object type.",
                "error": "Not quite: sound() exists in Animal.",
            },
        },
        {
            "id": "t8-dispatch-reexplain",
            "kind": "reexplain",
            "conceptId": "polymorphism",
            "title": "Breaking it down: two types, one object",
            "explanation": "The variable type controls what you may call; the object type controls what runs. Both matter.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Check, then dispatch",
                    "content": "Compiler: does the declared type have the method? JVM: which override does the object provide?",
                },
            ],
            "example": "`Animal a = new Cat();` can call Animal methods; the Cat versions execute.",
            "question": {
                "prompt": "`Animal a = new Cat();` Can you call a method that exists only in Cat?",
                "choices": [
                    {"id": "no", "text": "No: the variable type Animal must declare it"},
                    {"id": "yes", "text": "Yes: the object is a Cat"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: the compiler checks the declared type first.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-exceptions",
                },
                "yes": {
                    "feedback": "Not quite: the object type does not widen the variable's API.",
                    "remediation": "Cast to Cat or declare the variable as Cat to call Cat-only methods.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "static-type-decides-method",
                    "nextNodeId": "t8-exceptions",
                },
            },
            "keywords": ["declared type", "object type"],
            "choiceExplanations": {
                "no": "Correct: compile-time check on the variable type.",
                "yes": "Not quite: that method is not in Animal.",
            },
        },
        {
            "id": "t8-exceptions",
            "conceptId": "exceptions",
            "title": "Throw for invalid input; catch where you can respond",
            "explanation": "Silently accepting a negative deposit creates invalid state. Throw a specific exception such as IllegalArgumentException. Catch only where the program can do something, like asking for a valid amount again.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Throw vs catch",
                    "content": "```java\nif (amount <= 0)\n    throw new IllegalArgumentException(\"Amount must be positive\");\n```\n```java\ntry { account.deposit(input); }\ncatch (IllegalArgumentException e) {\n    System.out.println(\"Enter a positive amount\");\n    input = readAgain();\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Where to catch",
                    "content": "A method that cannot fix the problem should let the exception travel to code that can.",
                },
            ],
            "example": "Catching and ignoring the exception hides the bug and leaves the caller without feedback.",
            "question": {
                "prompt": "What should `deposit(-5)` do?",
                "choices": [
                    {"id": "throw", "text": "Throw IllegalArgumentException and leave the balance unchanged"},
                    {"id": "accept", "text": "Accept it, making the balance negative"},
                    {"id": "ignore", "text": "Catch its own exception and do nothing"},
                ],
            },
            "outcomes": {
                "throw": {
                    "feedback": "Right: validate before mutating.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-collections",
                },
                "accept": {
                    "feedback": "Not quite: that breaks the invariant encapsulation exists to protect.",
                    "remediation": "Reject the amount before changing state.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "invalid-input-accepted",
                    "nextNodeId": "t8-exceptions",
                    "reexplainNodeId": "t8-exceptions-reexplain",
                },
                "ignore": {
                    "feedback": "Not quite: swallowing the error leaves the caller confused.",
                    "remediation": "Report the failure; handle it where it can be fixed.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "exception-swallowed",
                    "nextNodeId": "t8-exceptions",
                    "reexplainNodeId": "t8-exceptions-reexplain",
                },
            },
            "keywords": ["exception", "throw", "catch", "IllegalArgumentException"],
            "choiceExplanations": {
                "throw": "Correct: fail fast, change nothing.",
                "accept": "Not quite: invalid state.",
                "ignore": "Not quite: silent failure.",
            },
        },
        {
            "id": "t8-exceptions-reexplain",
            "kind": "reexplain",
            "conceptId": "exceptions",
            "title": "Breaking it down: validate before mutating",
            "explanation": "Check the input first, then change the field. If the check fails, throw so nothing is mutated and the caller learns why.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Order of operations",
                    "content": "Check -> throw or mutate. Never mutate -> check.",
                },
            ],
            "example": "`balance += amount` must come after the `amount > 0` test.",
            "question": {
                "prompt": "After `try { account.deposit(-5); } catch (IllegalArgumentException e) { ... }`, what happened to the balance?",
                "choices": [
                    {"id": "unchanged", "text": "It is unchanged"},
                    {"id": "negative", "text": "It decreased by 5"},
                ],
            },
            "outcomes": {
                "unchanged": {
                    "feedback": "Right: the throw happens before any mutation.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-collections",
                },
                "negative": {
                    "feedback": "Not quite: the invalid amount was rejected.",
                    "remediation": "The throw happens before `balance += amount`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "invalid-input-accepted",
                    "nextNodeId": "t8-collections",
                },
            },
            "keywords": ["validation"],
            "choiceExplanations": {
                "unchanged": "Correct: nothing mutated.",
                "negative": "Not quite: -5 was refused.",
            },
        },
        {
            "id": "t8-collections",
            "conceptId": "collections-choice",
            "title": "Pick a collection for its behaviour",
            "explanation": "List keeps order and allows duplicates; Set enforces uniqueness; Map looks up values by key. Generics such as `List<String>` let the compiler enforce the element type.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Three shapes",
                    "content": "`List<String> names = new ArrayList<>();` (ordered, duplicates) · `Set<String> ids = new HashSet<>();` (unique) · `Map<String, Integer> ages = new HashMap<>();` (key -> value).",
                },
                {
                    "kind": "why",
                    "title": "Generics",
                    "content": "With `List<String>`, adding an Integer fails at compile time instead of at run time.",
                },
            ],
            "example": "Scores by student name: `Map<String, Integer>`. Tags on a post: `Set<String>`.",
            "question": {
                "prompt": "Which collection guarantees no duplicate values?",
                "choices": [
                    {"id": "set", "text": "`Set`"},
                    {"id": "list", "text": "`List`"},
                    {"id": "map", "text": "`Map`"},
                ],
            },
            "outcomes": {
                "set": {
                    "feedback": "Right: a set holds each element at most once.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "list": {
                    "feedback": "Not quite: List allows duplicates and keeps order.",
                    "remediation": "Use Set when uniqueness is the requirement.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "list-for-uniqueness",
                    "nextNodeId": "t8-collections",
                    "reexplainNodeId": "t8-collections-reexplain",
                },
                "map": {
                    "feedback": "Not quite: Map is key-to-value lookup; it is not the plain collection of unique values.",
                    "remediation": "For unique elements, use Set.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "list-for-uniqueness",
                    "nextNodeId": "t8-collections",
                    "reexplainNodeId": "t8-collections-reexplain",
                },
            },
            "keywords": ["List", "Set", "Map", "generics"],
            "choiceExplanations": {
                "set": "Correct: uniqueness.",
                "list": "Not quite: duplicates allowed.",
                "map": "Not quite: that is key-value.",
            },
        },
        {
            "id": "t8-collections-reexplain",
            "kind": "reexplain",
            "conceptId": "collections-choice",
            "title": "Breaking it down: ask what the data needs",
            "explanation": "Need order and duplicates? List. Need uniqueness? Set. Need lookup by key? Map.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Behaviour first",
                    "content": "Choose by the operations you need, not by habit.",
                },
            ],
            "example": "Visited URLs without repeats: Set.",
            "question": {
                "prompt": "You store student IDs and must never store one twice. Which type?",
                "choices": [
                    {"id": "set", "text": "`Set<String>`"},
                    {"id": "list", "text": "`List<String>`"},
                ],
            },
            "outcomes": {
                "set": {
                    "feedback": "Right: duplicates are rejected.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "list": {
                    "feedback": "Not quite: List permits duplicates.",
                    "remediation": "Set rejects them.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "list-for-uniqueness",
                    "nextNodeId": None,
                },
            },
            "keywords": ["Set"],
            "choiceExplanations": {
                "set": "Correct: unique elements.",
                "list": "Not quite: duplicates allowed.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t8.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t8", **enc}, f, ensure_ascii=False)
    print("cos201-java-t8 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
