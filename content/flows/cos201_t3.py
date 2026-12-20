import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t3-inheritance",
    "foundation": {
        "title": "Foundation: a subtype shares a contract but can behave differently",
        "explanation": "Inheritance models an “is-a” relationship: if `SavingsAccount extends Account`, every savings account is an account. Polymorphism lets code written against `Account` call behaviour that the actual object supplies at runtime.",
        "sections": [
            {
                "kind": "formal",
                "title": "Subtype and dispatch",
                "content": "`Account a = new SavingsAccount();` declares the variable as `Account` but the object is a `SavingsAccount`. For overridden instance methods, Java runs the object's version, not the variable's.",
            },
            {
                "kind": "why",
                "title": "Design, not just syntax",
                "content": "The relationship should be a true subtype: the child must keep the parent's promises. Otherwise composition (“has-a”) may fit better.",
            },
        ],
        "keywords": ["inheritance", "subtype", "override", "polymorphism", "dynamic dispatch"],
    },
    "nodes": [
        {
            "id": "t3-inheritance",
            "conceptId": "inheritance",
            "title": "`extends` creates a subtype",
            "explanation": "`SavingsAccount extends Account` means every savings account is an account. The subclass reuses accessible members, can add behaviour, and can override inherited methods.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Reuse and extend",
                    "content": "```java\nclass Account {\n    protected double balance;\n    public void deposit(double amount) { balance += amount; }\n}\nclass SavingsAccount extends Account {\n    public void addInterest() { deposit(balance * 0.05); }\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "The is-a test",
                    "content": "Every `SavingsAccount` can be used where an `Account` is expected; the reverse is not true.",
                },
            ],
            "example": "A `SavingsAccount` object has both `deposit` and `addInterest`.",
            "question": {
                "prompt": "If `SavingsAccount extends Account`, which statement is true?",
                "choices": [
                    {"id": "subtype", "text": "Every `SavingsAccount` is an `Account`"},
                    {"id": "reverse", "text": "Every `Account` is a `SavingsAccount`"},
                    {"id": "unrelated", "text": "The two classes share no methods"},
                ],
            },
            "outcomes": {
                "subtype": {
                    "feedback": "Right: the subclass is a more specific kind of the superclass.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-override",
                },
                "reverse": {
                    "feedback": "Not quite: `extends` points one way; a plain account need not be a savings account.",
                    "remediation": "The subclass is the specialised type, so it fits where the parent is expected, not the other way round.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "extends-reverses-is-a",
                    "nextNodeId": "t3-inheritance",
                    "reexplainNodeId": "t3-inheritance-reexplain",
                },
                "unrelated": {
                    "feedback": "Not quite: a subclass inherits the accessible fields and methods of its superclass.",
                    "remediation": "`SavingsAccount` gets `deposit` and `balance` from `Account` for free.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inheritance-no-sharing",
                    "nextNodeId": "t3-inheritance",
                    "reexplainNodeId": "t3-inheritance-reexplain",
                },
            },
            "keywords": ["extends", "subclass", "superclass", "is-a"],
            "choiceExplanations": {
                "subtype": "Correct: savings account is an account.",
                "reverse": "Not quite: that is the wrong direction.",
                "unrelated": "Not quite: members are inherited.",
            },
        },
        {
            "id": "t3-inheritance-reexplain",
            "kind": "reexplain",
            "conceptId": "inheritance",
            "title": "Breaking it down: the arrow points one way",
            "explanation": "`extends` places the subclass below the superclass as a more specific kind. So a savings account is an account, but a plain account is not necessarily a savings account.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The substitution test",
                    "content": "Wherever an `Account` is required, a `SavingsAccount` works. Where a `SavingsAccount` is required, an `Account` may not.",
                },
            ],
            "example": "`Account a = new SavingsAccount();` compiles; `SavingsAccount s = new Account();` does not.",
            "question": {
                "prompt": "Which assignment compiles?",
                "choices": [
                    {"id": "up", "text": "`Account a = new SavingsAccount();`"},
                    {"id": "down", "text": "`SavingsAccount s = new Account();`"},
                ],
            },
            "outcomes": {
                "up": {
                    "feedback": "Right: a subtype object fits in the parent type.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-override",
                },
                "down": {
                    "feedback": "Careful: an `Account` object is not guaranteed to be a `SavingsAccount`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "extends-reverses-is-a",
                    "nextNodeId": "t3-override",
                },
            },
            "keywords": ["subtype", "assignment"],
            "choiceExplanations": {
                "up": "Correct: subtype to supertype.",
                "down": "Not quite: the direction is wrong.",
            },
        },
        {
            "id": "t3-override",
            "conceptId": "overriding",
            "title": "Override with a matching signature",
            "explanation": "An override replaces an inherited instance method that has the same signature. `@Override` asks the compiler to check that a matching superclass method exists. Java allows one direct superclass, but many interfaces.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "`@Override` catches typos",
                    "content": "```java\nclass SavingsAccount extends Account {\n    @Override\n    public void withdraw(double amount) { /* savings rules */ }\n}\n```\nIf `withdraw` were misspelled, `@Override` would turn a silent new method into a compile error.",
                },
                {
                    "kind": "why",
                    "title": "Access matters",
                    "content": "Private superclass fields are not directly accessible in subclasses; use a controlled method or a suitable `protected` design. Avoid `protected` merely for convenience, since it couples subclasses to the internal representation.",
                },
            ],
            "example": "A class can `extend` one class but `implement` many interfaces.",
            "question": {
                "prompt": "What does `@Override` do?",
                "choices": [
                    {"id": "checks", "text": "Asks the compiler to check that a matching superclass method exists"},
                    {"id": "magic", "text": "Makes the method an override even with a different signature"},
                    {"id": "required", "text": "Is required for any override to compile"},
                ],
            },
            "outcomes": {
                "checks": {
                    "feedback": "Right: it is a compile-time safety net, not a switch.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-polymorphism",
                },
                "magic": {
                    "feedback": "Not quite: the annotation changes nothing about dispatch; it only verifies.",
                    "remediation": "The signature must genuinely match the inherited method; `@Override` just reports when it does not.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "override-annotation-magic",
                    "nextNodeId": "t3-override",
                    "reexplainNodeId": "t3-override-reexplain",
                },
                "required": {
                    "feedback": "Not quite: overriding works without the annotation, you just lose the check.",
                    "remediation": "`@Override` is optional; its value is catching a mismatched signature early.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "override-annotation-required",
                    "nextNodeId": "t3-override",
                    "reexplainNodeId": "t3-override-reexplain",
                },
            },
            "keywords": ["override", "@Override", "signature", "superclass"],
            "choiceExplanations": {
                "checks": "Correct: it is a compiler check.",
                "magic": "Not quite: dispatch does not depend on the annotation.",
                "required": "Not quite: it is optional.",
            },
        },
        {
            "id": "t3-override-reexplain",
            "kind": "reexplain",
            "conceptId": "overriding",
            "title": "Breaking it down: same name, same parameters",
            "explanation": "An override must match the inherited method's name and parameter types, and it must be accessible. A different parameter list is an overload, not an override.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Spot the non-override",
                    "content": "Parent: `withdraw(double)`. Child `withdraw(double)` overrides; child `withdraw(int)` overloads.",
                },
            ],
            "example": "With `@Override` on `withdraw(int)`, the compiler complains because the parent declares `withdraw(double)`.",
            "question": {
                "prompt": "The parent has `withdraw(double)`. Which child method truly overrides it?",
                "choices": [
                    {"id": "double", "text": "`withdraw(double)`"},
                    {"id": "int", "text": "`withdraw(int)`"},
                ],
            },
            "outcomes": {
                "double": {
                    "feedback": "Right: the parameter types match exactly.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-polymorphism",
                },
                "int": {
                    "feedback": "Careful: `int` and `double` are different parameter types, so that is an overload.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "override-vs-overload",
                    "nextNodeId": "t3-polymorphism",
                },
            },
            "keywords": ["override", "overload", "signature"],
            "choiceExplanations": {
                "double": "Correct: identical signature.",
                "int": "Not quite: different parameter type.",
            },
        },
        {
            "id": "t3-polymorphism",
            "conceptId": "polymorphism",
            "title": "Polymorphism selects behaviour at runtime",
            "explanation": "The declared type controls what you may call; the actual object controls which override runs. This is dynamic dispatch.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Declared type versus actual object",
                    "content": "```java\nAccount account = new SavingsAccount();\naccount.withdraw(100); // runs SavingsAccount.withdraw\n```",
                },
                {
                    "kind": "why",
                    "title": "Why it helps",
                    "content": "A collection can hold different subtypes and call their common operations without a long chain of type checks.",
                },
            ],
            "example": "`List<Account> accounts` can hold savings and checking accounts; each responds to `withdraw` in its own way.",
            "question": {
                "prompt": "`Account account = new SavingsAccount(); account.withdraw(100);` which `withdraw` runs?",
                "choices": [
                    {"id": "savings", "text": "`SavingsAccount`'s override"},
                    {"id": "account", "text": "`Account`'s version, because the variable is `Account`"},
                    {"id": "neither", "text": "Neither: it does not compile"},
                ],
            },
            "outcomes": {
                "savings": {
                    "feedback": "Right: dispatch follows the object, not the variable.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-lsp",
                },
                "account": {
                    "feedback": "Not quite: the variable type only decides that the call is legal.",
                    "remediation": "For overridden instance methods, Java dispatches on the actual object at runtime.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dispatch-by-declared-type",
                    "nextNodeId": "t3-polymorphism",
                    "reexplainNodeId": "t3-polymorphism-reexplain",
                },
                "neither": {
                    "feedback": "Not quite: `Account` declares `withdraw`, so the call compiles.",
                    "remediation": "Compilation uses the declared type; execution uses the object's override.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "polymorphism-compile-error",
                    "nextNodeId": "t3-polymorphism",
                    "reexplainNodeId": "t3-polymorphism-reexplain",
                },
            },
            "keywords": ["polymorphism", "dynamic dispatch", "runtime"],
            "choiceExplanations": {
                "savings": "Correct: the object decides.",
                "account": "Not quite: the variable type only gates compilation.",
                "neither": "Not quite: the method is declared on `Account`.",
            },
        },
        {
            "id": "t3-polymorphism-reexplain",
            "kind": "reexplain",
            "conceptId": "polymorphism",
            "title": "Breaking it down: two questions, two answers",
            "explanation": "First ask whether the declared type has the method: that decides compilation. Then ask what the object is: that decides which override executes.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two steps",
                    "content": "Compile time: `Account` has `withdraw`. Run time: the object is a `SavingsAccount`, so its override runs.",
                },
            ],
            "example": "If `Account` had no `withdraw`, the call would not compile even with a savings object.",
            "question": {
                "prompt": "`SavingsAccount s = new SavingsAccount(); s.withdraw(50);` which version runs?",
                "choices": [
                    {"id": "savings", "text": "The `SavingsAccount` override"},
                    {"id": "account", "text": "The `Account` version"},
                ],
            },
            "outcomes": {
                "savings": {
                    "feedback": "Right: the actual object is a `SavingsAccount`.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-lsp",
                },
                "account": {
                    "feedback": "Careful: even with an explicit subclass variable, the object's override runs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dispatch-by-declared-type",
                    "nextNodeId": "t3-lsp",
                },
            },
            "keywords": ["dynamic dispatch"],
            "choiceExplanations": {
                "savings": "Correct: the object wins.",
                "account": "Not quite: dispatch is by object.",
            },
        },
        {
            "id": "t3-lsp",
            "conceptId": "lsp",
            "title": "A subtype must keep the parent's contract",
            "explanation": "The Liskov Substitution Principle says a subtype should be usable wherever its parent is expected without breaking promised behaviour. A subtype that silently does something unrelated violates the contract even if it compiles.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Promise versus implementation",
                    "content": "If `Account.withdraw` promises that a valid withdrawal reduces the balance, an override that increases it breaks every caller written against `Account`.",
                },
                {
                    "kind": "why",
                    "title": "Choose the relationship deliberately",
                    "content": "If one object merely owns or uses another, composition may be more accurate than inheritance.",
                },
            ],
            "example": "Code written for `Account` should keep working when handed a `SavingsAccount`.",
            "question": {
                "prompt": "A subclass overrides `withdraw` so that it *adds* money. What is the problem?",
                "choices": [
                    {"id": "contract", "text": "It violates the parent's contract, so callers relying on it break"},
                    {"id": "none", "text": "Nothing: an override may do anything"},
                    {"id": "compile", "text": "It will not compile"},
                ],
            },
            "outcomes": {
                "contract": {
                    "feedback": "Right: the override must still honour what the parent promised.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-abstract-interface",
                },
                "none": {
                    "feedback": "Not quite: compiling does not make a subtype valid.",
                    "remediation": "Anywhere an `Account` works, the subtype must also work; changing the meaning of `withdraw` breaks that.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "override-no-contract",
                    "nextNodeId": "t3-lsp",
                    "reexplainNodeId": "t3-lsp-reexplain",
                },
                "compile": {
                    "feedback": "Not quite: the signature matches, so it compiles.",
                    "remediation": "The compiler cannot check the promise; LSP is a design obligation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "lsp-compiler-enforced",
                    "nextNodeId": "t3-lsp",
                    "reexplainNodeId": "t3-lsp-reexplain",
                },
            },
            "keywords": ["Liskov", "contract", "substitutability"],
            "choiceExplanations": {
                "contract": "Correct: behaviour must remain compatible.",
                "none": "Not quite: overrides still owe the parent's behaviour.",
                "compile": "Not quite: it compiles fine.",
            },
        },
        {
            "id": "t3-lsp-reexplain",
            "kind": "reexplain",
            "conceptId": "lsp",
            "title": "Breaking it down: what did the parent promise?",
            "explanation": "Write the parent's promise in plain words, then check whether the override keeps it for every valid input. If a caller could notice the difference, the subtype is not substitutable.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The substitution test",
                    "content": "Anywhere an `Account` works, a `SavingsAccount` must also work.",
                },
            ],
            "example": "A `Square extends Rectangle` whose `setWidth` also changes height breaks the rectangle promise that width and height change independently.",
            "question": {
                "prompt": "`Rectangle` promises `setWidth` changes only the width. `Square` changes both. Which principle does `Square` break?",
                "choices": [
                    {"id": "lsp", "text": "The Liskov Substitution Principle"},
                    {"id": "none", "text": "None: a square is a rectangle"},
                ],
            },
            "outcomes": {
                "lsp": {
                    "feedback": "Right: a caller treating the square as a rectangle sees unexpected behaviour.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-abstract-interface",
                },
                "none": {
                    "feedback": "Careful: the is-a claim is true mathematically, but the promised behaviour is not kept.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "override-no-contract",
                    "nextNodeId": "t3-abstract-interface",
                },
            },
            "keywords": ["Liskov", "substitution"],
            "choiceExplanations": {
                "lsp": "Correct: the contract is broken.",
                "none": "Not quite: substitutability fails.",
            },
        },
        {
            "id": "t3-abstract-interface",
            "conceptId": "abstract-interfaces",
            "title": "Abstract classes and interfaces split contract from implementation",
            "explanation": "An abstract class can hold shared state and implementation but cannot be instantiated; it leaves some methods to subclasses. An interface defines a contract any class can implement, and a class can implement several.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Both shapes",
                    "content": "```java\ninterface Payable {\n    double amountDue();\n}\nabstract class Account implements Payable {\n    protected double balance;\n    abstract void withdraw(double amount);\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Which one to use",
                    "content": "Use an abstract class for shared state and partial implementation; use an interface for a capability shared by unrelated classes.",
                },
            ],
            "example": "Code depending on `Payable` works with any implementation that provides `amountDue()`.",
            "question": {
                "prompt": "Given `abstract class Account`, which line is illegal?",
                "choices": [
                    {"id": "instantiate", "text": "`new Account();`"},
                    {"id": "subclass", "text": "`class SavingsAccount extends Account { ... }`"},
                    {"id": "reference", "text": "`Account a = new SavingsAccount();`"},
                ],
            },
            "outcomes": {
                "instantiate": {
                    "feedback": "Right: abstract classes cannot be instantiated directly.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "subclass": {
                    "feedback": "Not quite: extending is exactly what abstract classes are for.",
                    "remediation": "Only `new` on the abstract type itself is forbidden.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "abstract-cannot-extend",
                    "nextNodeId": "t3-abstract-interface",
                    "reexplainNodeId": "t3-abstract-interface-reexplain",
                },
                "reference": {
                    "feedback": "Not quite: a variable of an abstract type may refer to a concrete subclass object.",
                    "remediation": "The restriction is on creating the abstract object, not on declaring the type.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "abstract-no-reference",
                    "nextNodeId": "t3-abstract-interface",
                    "reexplainNodeId": "t3-abstract-interface-reexplain",
                },
            },
            "keywords": ["abstract class", "interface", "implements", "contract"],
            "choiceExplanations": {
                "instantiate": "Correct: that line is illegal.",
                "subclass": "Not quite: that is legal.",
                "reference": "Not quite: that is legal.",
            },
        },
        {
            "id": "t3-abstract-interface-reexplain",
            "kind": "reexplain",
            "conceptId": "abstract-interfaces",
            "title": "Breaking it down: abstract type, concrete object",
            "explanation": "You cannot create an object of an abstract type, but you can declare a variable of that type and assign a concrete subclass instance. Interfaces work the same way as variable types.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Declare versus create",
                    "content": "`Account a;` is a declaration. `a = new SavingsAccount();` creates a concrete object.",
                },
            ],
            "example": "`Payable p = new Invoice();` works if `Invoice implements Payable`.",
            "question": {
                "prompt": "If `SavingsAccount` is concrete and `Account` is abstract, which is legal?",
                "choices": [
                    {"id": "legal", "text": "`Account a = new SavingsAccount();`"},
                    {"id": "illegal", "text": "`Account a = new Account();`"},
                ],
            },
            "outcomes": {
                "legal": {
                    "feedback": "Right: the variable is abstract, the object is concrete.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "illegal": {
                    "feedback": "Careful: `new Account()` is exactly the forbidden case.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "abstract-no-reference",
                    "nextNodeId": None,
                },
            },
            "keywords": ["abstract", "instantiation"],
            "choiceExplanations": {
                "legal": "Correct: abstract type, concrete object.",
                "illegal": "Not quite: abstract types cannot be instantiated.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t3.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t3", **enc}, f, ensure_ascii=False)
    print("cos201-java-t3 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
