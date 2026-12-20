import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t7-classes",
    "foundation": {
        "title": "Foundation: objects bundle state and behaviour",
        "explanation": "A class is a blueprint that defines fields and methods; an object is an instance of it with identity, state and behaviour. Objects communicate by sending messages, which in practice are method calls. Four pillars structure object-oriented design: encapsulation, abstraction, inheritance and polymorphism.",
        "sections": [
            {
                "kind": "formal",
                "title": "The four pillars",
                "content": "**Encapsulation** hides data behind safe operations. **Abstraction** exposes the idea and hides the implementation. **Inheritance** builds a new type from an existing one. **Polymorphism** gives one interface many implementations.",
            },
            {
                "kind": "notation",
                "title": "Java specifics",
                "content": "Java allows single inheritance of classes but multiple inheritance of interfaces, which avoids the diamond problem for classes.",
            },
        ],
        "keywords": ["class", "object", "encapsulation", "abstraction", "inheritance", "polymorphism"],
    },
    "nodes": [
        {
            "id": "t7-classes",
            "conceptId": "classes-objects",
            "title": "A class is a blueprint; an object is an instance",
            "explanation": "A class defines attributes (fields) and behaviours (methods). An object is an instance created from it. Each object has identity (unique even when another object holds the same data), state (its field values) and behaviour (what its methods do).",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Creating instances",
                    "content": "`Student s1 = new Student();` creates one object. Running `new` twice creates two objects, each with its own state.",
                },
                {
                    "kind": "why",
                    "title": "The car analogy",
                    "content": "The class is the blueprint of a car; the objects are the actual cars built from it.",
                },
            ],
            "example": "```java\nStudent s1 = new Student();\nStudent s2 = new Student();\ns1.name = \"Kabir\";\n```\nOnly `s1` has that name; `s2` has its own field values.",
            "question": {
                "prompt": "After `Student s1 = new Student(); Student s2 = new Student();`, what exists?",
                "choices": [
                    {"id": "two", "text": "Two objects, each with its own state"},
                    {"id": "one", "text": "One object shared by both variables"},
                    {"id": "classes", "text": "Two classes"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": "Right: each `new` allocates a separate instance.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-messages",
                },
                "one": {
                    "feedback": "Not quite: the variables refer to different instances.",
                    "remediation": "Every `new Student()` creates a fresh object; assigning to `s1` does not change `s2`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "objects-are-shared",
                    "nextNodeId": "t7-classes",
                    "reexplainNodeId": "t7-classes-reexplain",
                },
                "classes": {
                    "feedback": "Not quite: `Student` is one class; the `new` expressions create instances of it.",
                    "remediation": "A class is the template; objects are instances. Two `new` calls mean two objects of the same class.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "instances-are-classes",
                    "nextNodeId": "t7-classes",
                    "reexplainNodeId": "t7-classes-reexplain",
                },
            },
            "keywords": ["class", "object", "instance", "identity", "state", "behaviour"],
            "choiceExplanations": {
                "two": "Correct: two independent instances.",
                "one": "Not quite: no sharing is implied by `new`.",
                "classes": "Not quite: the class is defined once.",
            },
        },
        {
            "id": "t7-classes-reexplain",
            "kind": "reexplain",
            "conceptId": "classes-objects",
            "title": "Breaking it down: blueprint versus building",
            "explanation": "The class is code: it describes fields and methods. Field storage belongs to each object, so two objects can hold different values at the same time. Identity is what makes them distinct even when their values match.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One blueprint, many instances",
                    "content": "`Student` declares `name`; each `Student` object stores its own `name`.",
                },
            ],
            "example": "Two students named Ada are still two objects: equal state, different identity.",
            "question": {
                "prompt": "Does a class hold the field values for all its objects in one place?",
                "choices": [
                    {"id": "no", "text": "No: the class is a blueprint; each object holds its own state"},
                    {"id": "yes", "text": "Yes: there is one shared set of field values"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: instance fields live with each object.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-messages",
                },
                "yes": {
                    "feedback": "Careful: that would make all objects identical.",
                    "remediation": "Only static fields are shared; ordinary fields belong to each instance.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "objects-are-shared",
                    "nextNodeId": "t7-messages",
                },
            },
            "keywords": ["instance fields", "identity"],
            "choiceExplanations": {
                "no": "Correct: per-object state.",
                "yes": "Not quite: that confuses instances with the class.",
            },
        },
        {
            "id": "t7-messages",
            "conceptId": "message-passing-encapsulation",
            "title": "Objects talk by messages; encapsulation guards state",
            "explanation": "Objects communicate by sending messages, which in practice are method calls. In `calc.add(5, 3)`, `calc` is the receiver, `add` is the method, and the result is the reply. Encapsulation wraps data and methods in one unit and restricts direct access: private fields with public getters and setters.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two habits",
                    "content": "Declare fields `private`; expose `public` operations that preserve the object's invariants.",
                },
                {
                    "kind": "why",
                    "title": "Why a setter beats a public field",
                    "content": "`setAge` can reject a negative age; a public `age` lets callers put the object into an invalid state behind its back.",
                },
            ],
            "example": "```java\npublic void setAge(int age) {\n    if (age > 0) this.age = age;\n    else System.out.println(\"Age must be positive!\");\n}\n```",
            "question": {
                "prompt": "Why is `private int age` with a validating `setAge` better than `public int age`?",
                "choices": [
                    {"id": "invariant", "text": "Callers cannot put the object into an invalid state"},
                    {"id": "faster", "text": "Private fields are faster"},
                    {"id": "direct", "text": "It lets callers read and write the field directly"},
                ],
            },
            "outcomes": {
                "invariant": {
                    "feedback": "Right: validation lives with the data.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-abstraction",
                },
                "faster": {
                    "feedback": "Not quite: encapsulation is about control, not speed.",
                    "remediation": "The benefit is that access goes through code that can validate, keeping the object consistent.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-is-performance",
                    "nextNodeId": "t7-messages",
                    "reexplainNodeId": "t7-messages-reexplain",
                },
                "direct": {
                    "feedback": "Not quite: private prevents direct access.",
                    "remediation": "Callers must use public operations, which is exactly what allows validation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-still-direct-access",
                    "nextNodeId": "t7-messages",
                    "reexplainNodeId": "t7-messages-reexplain",
                },
            },
            "keywords": ["message passing", "receiver", "encapsulation", "getter", "setter"],
            "choiceExplanations": {
                "invariant": "Correct: controlled access.",
                "faster": "Not quite: performance is not the point.",
                "direct": "Not quite: direct access is what is removed.",
            },
        },
        {
            "id": "t7-messages-reexplain",
            "kind": "reexplain",
            "conceptId": "message-passing-encapsulation",
            "title": "Breaking it down: receiver, method, reply",
            "explanation": "Read a call as a sentence: the receiver is who is addressed, the method is what is asked, the arguments are the details, and the return value is the reply.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Label the call",
                    "content": "In `calc.add(5, 3)`, `calc` is the receiver and `add` is the method.",
                },
            ],
            "example": "`printer.print(\"hi\")`: receiver `printer`, method `print`, argument `\"hi\"`.",
            "question": {
                "prompt": "In `calc.add(5, 3)`, what is `calc`?",
                "choices": [
                    {"id": "receiver", "text": "The receiver"},
                    {"id": "method", "text": "The method"},
                ],
            },
            "outcomes": {
                "receiver": {
                    "feedback": "Right: `calc` receives the message.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-abstraction",
                },
                "method": {
                    "feedback": "Careful: `add` is the method.",
                    "remediation": "The receiver is the object before the dot; the method is the name after it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-receiver-with-method",
                    "nextNodeId": "t7-abstraction",
                },
            },
            "keywords": ["receiver", "method call"],
            "choiceExplanations": {
                "receiver": "Correct: the object addressed.",
                "method": "Not quite: that is `add`.",
            },
        },
        {
            "id": "t7-abstraction",
            "conceptId": "abstraction",
            "title": "Abstraction shows the idea, hides the how",
            "explanation": "Abstraction focuses on what an object does, not how. Encapsulation hides data; abstraction hides implementation. In Java, abstract classes and interfaces express it, and dynamic dispatch lets the actual object choose the method.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Same call, different classes",
                    "content": "```java\nAnimal a1 = new Dog();\nAnimal a2 = new Cat();\na1.sound(); // Woof\na2.sound(); // Meow\n```\nThe object's real type picks the method.",
                },
                {
                    "kind": "why",
                    "title": "Everyday analogy",
                    "content": "You drive with pedals and a wheel without knowing how fuel injection works.",
                },
            ],
            "example": "`Animal` promises `sound()`; `Dog` and `Cat` supply their own implementations.",
            "question": {
                "prompt": "Which statement best distinguishes abstraction from encapsulation?",
                "choices": [
                    {"id": "distinct", "text": "Encapsulation hides data; abstraction exposes what something does while hiding how"},
                    {"id": "synonyms", "text": "They are the same thing"},
                    {"id": "private", "text": "Abstraction just means fields are private"},
                ],
            },
            "outcomes": {
                "distinct": {
                    "feedback": "Right: data hiding versus implementation hiding.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-inheritance",
                },
                "synonyms": {
                    "feedback": "Not quite: they hide different things.",
                    "remediation": "Encapsulation guards data behind operations; abstraction presents an essential interface over an implementation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "abstraction-equals-encapsulation",
                    "nextNodeId": "t7-abstraction",
                    "reexplainNodeId": "t7-abstraction-reexplain",
                },
                "private": {
                    "feedback": "Not quite: private fields are encapsulation.",
                    "remediation": "Abstraction is about what an interface promises, such as `sound()`, regardless of the animal behind it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "abstraction-is-private-fields",
                    "nextNodeId": "t7-abstraction",
                    "reexplainNodeId": "t7-abstraction-reexplain",
                },
            },
            "keywords": ["abstraction", "abstract class", "interface", "dynamic dispatch"],
            "choiceExplanations": {
                "distinct": "Correct: different kinds of hiding.",
                "synonyms": "Not quite: they are related but distinct.",
                "private": "Not quite: that describes encapsulation.",
            },
        },
        {
            "id": "t7-abstraction-reexplain",
            "kind": "reexplain",
            "conceptId": "abstraction",
            "title": "Breaking it down: which type chose the method?",
            "explanation": "With `Animal a = new Dog();`, there are two types: the reference type (`Animal`, known at compile time) and the object type (`Dog`, known at run time). For overridden methods, dispatch follows the object type.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Reference versus object",
                    "content": "The reference type limits what can be called; the object type decides which override runs.",
                },
            ],
            "example": "`a.sleep()` can run `Animal`'s inherited code if `Dog` does not override it.",
            "question": {
                "prompt": "`Animal a = new Dog(); a.sound();` prints Woof. Did the declared reference type choose the method?",
                "choices": [
                    {"id": "no", "text": "No: the runtime object type Dog did"},
                    {"id": "yes", "text": "Yes: `a` is declared Animal"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: dispatch uses the object's runtime type.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-inheritance",
                },
                "yes": {
                    "feedback": "Careful: that would print Animal's version.",
                    "remediation": "The reference type only controls what the compiler allows; overriding is resolved from the actual object.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dispatch-uses-reference-type",
                    "nextNodeId": "t7-inheritance",
                },
            },
            "keywords": ["dynamic dispatch", "reference type", "object type"],
            "choiceExplanations": {
                "no": "Correct: runtime type wins.",
                "yes": "Not quite: the declared type does not pick the override.",
            },
        },
        {
            "id": "t7-inheritance",
            "conceptId": "inheritance",
            "title": "Inheritance reuses and promises an is-a relation",
            "explanation": "A subclass acquires the fields and methods of its superclass. Types include single (one parent, one child), multiple (many parents), multilevel (a chain), hierarchical (one parent, many children) and hybrid (a combination). Java allows only single inheritance of classes; multiple inheritance comes through interfaces.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The diamond problem",
                    "content": "If `D` inherits from `B` and `C`, both inheriting `A`, which `A.method()` does `D` get? C++ requires explicit disambiguation (`obj.B::methodA()`); Java avoids it by allowing multiple interface inheritance only.",
                },
                {
                    "kind": "notation",
                    "title": "Shapes",
                    "content": "Single: `class B extends A`. Multilevel: A → B → C. Hierarchical: `Dog` and `Cat` both extend `Animal`.",
                },
            ],
            "example": "```java\nclass Dog extends Animal { }\nclass Cat extends Animal { }\n```\nOne parent, many children: hierarchical inheritance.",
            "question": {
                "prompt": "Why does Java allow multiple inheritance of interfaces but not of classes?",
                "choices": [
                    {"id": "diamond", "text": "To avoid the diamond problem of choosing an inherited implementation"},
                    {"id": "nomethods", "text": "Because interfaces cannot declare methods"},
                    {"id": "noextends", "text": "Because classes cannot be extended at all"},
                ],
            },
            "outcomes": {
                "diamond": {
                    "feedback": "Right: no ambiguity about which implementation wins.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-polymorphism",
                },
                "nomethods": {
                    "feedback": "Not quite: interfaces do declare methods.",
                    "remediation": "The restriction is about ambiguous inherited implementations, not about whether methods can be declared.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "interfaces-have-no-methods",
                    "nextNodeId": "t7-inheritance",
                    "reexplainNodeId": "t7-inheritance-reexplain",
                },
                "noextends": {
                    "feedback": "Not quite: classes do extend other classes, one at a time.",
                    "remediation": "`class B extends A` is ordinary single inheritance; multiple class parents are what Java forbids.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "classes-cannot-extend",
                    "nextNodeId": "t7-inheritance",
                    "reexplainNodeId": "t7-inheritance-reexplain",
                },
            },
            "keywords": ["inheritance", "extends", "diamond problem", "interface"],
            "choiceExplanations": {
                "diamond": "Correct: avoiding ambiguity.",
                "nomethods": "Not quite: interfaces declare methods.",
                "noextends": "Not quite: single inheritance exists.",
            },
        },
        {
            "id": "t7-inheritance-reexplain",
            "kind": "reexplain",
            "conceptId": "inheritance",
            "title": "Breaking it down: count parents and children",
            "explanation": "Name the shape by the pattern of arrows: one parent with one child is single; a chain is multilevel; one parent with many children is hierarchical; many parents is multiple, which Java classes cannot express.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Shape from the diagram",
                    "content": "`Animal` ← `Dog` and `Animal` ← `Cat`: one parent, two children.",
                },
            ],
            "example": "A → B → C is multilevel, not single.",
            "question": {
                "prompt": "`Dog extends Animal` and `Cat extends Animal`. Which inheritance type is this?",
                "choices": [
                    {"id": "hierarchical", "text": "Hierarchical"},
                    {"id": "multiple", "text": "Multiple"},
                ],
            },
            "outcomes": {
                "hierarchical": {
                    "feedback": "Right: one parent, many children.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-polymorphism",
                },
                "multiple": {
                    "feedback": "Careful: each subclass has only one parent.",
                    "remediation": "Multiple inheritance would mean a class with several parents; here the parent has several children.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-hierarchical-with-multiple",
                    "nextNodeId": "t7-polymorphism",
                },
            },
            "keywords": ["hierarchical inheritance"],
            "choiceExplanations": {
                "hierarchical": "Correct: one parent, many children.",
                "multiple": "Not quite: that is many parents for one child.",
            },
        },
        {
            "id": "t7-polymorphism",
            "conceptId": "polymorphism",
            "title": "Polymorphism: one interface, many implementations",
            "explanation": "Compile-time polymorphism is overloading: the same method name with different parameter lists, chosen from the arguments. Run-time polymorphism is overriding: a subclass replaces a superclass method, and the version that runs depends on the actual object type, not the reference type.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Dispatch in one line",
                    "content": "```java\nAnimal a = new Dog();\na.sound(); // runs Dog's version\n```",
                },
                {
                    "kind": "why",
                    "title": "Two mechanisms",
                    "content": "Overloading is resolved by the compiler from static types; overriding is resolved at run time from the object.",
                },
            ],
            "example": "`add(int, int)` and `add(double, double)` are overloads; `Dog.sound()` overrides `Animal.sound()`.",
            "question": {
                "prompt": "`Animal a = new Dog(); a.sound();` Which version of `sound` runs?",
                "choices": [
                    {"id": "dog", "text": "Dog's, because dispatch uses the object's runtime type"},
                    {"id": "animal", "text": "Animal's, because the reference type is Animal"},
                    {"id": "error", "text": "Neither: it is a compile error"},
                ],
            },
            "outcomes": {
                "dog": {
                    "feedback": "Right: the runtime object decides the override.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "animal": {
                    "feedback": "Not quite: the reference type does not choose the override.",
                    "remediation": "For overridden methods, dispatch follows the actual object type: `Dog`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "dispatch-uses-reference-type",
                    "nextNodeId": None,
                    "reexplainNodeId": "t7-polymorphism-reexplain",
                },
                "error": {
                    "feedback": "Not quite: a Dog is an Animal, so the assignment is legal.",
                    "remediation": "Upcasting is implicit; `a` can call methods declared on Animal, and `Dog` supplies the override.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "upcast-is-compile-error",
                    "nextNodeId": None,
                    "reexplainNodeId": "t7-polymorphism-reexplain",
                },
            },
            "keywords": ["polymorphism", "overloading", "overriding", "dispatch"],
            "choiceExplanations": {
                "dog": "Correct: runtime dispatch.",
                "animal": "Not quite: reference type does not decide.",
                "error": "Not quite: upcasting is legal.",
            },
        },
        {
            "id": "t7-polymorphism-reexplain",
            "kind": "reexplain",
            "conceptId": "polymorphism",
            "title": "Breaking it down: arguments or object?",
            "explanation": "Ask what varies. If the parameter list differs, the compiler picks from the arguments: overloading. If the object differs but the signature is identical, the runtime picks from the object: overriding.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two questions",
                    "content": "Same name, different parameters → overloading. Same name and parameters, different class → overriding.",
                },
            ],
            "example": "`print(int)` and `print(String)` are overloads.",
            "question": {
                "prompt": "Same method name with different parameter lists: which polymorphism is that?",
                "choices": [
                    {"id": "overload", "text": "Overloading, compile-time"},
                    {"id": "override", "text": "Overriding, run-time"},
                ],
            },
            "outcomes": {
                "overload": {
                    "feedback": "Right: the compiler chooses from the arguments.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "override": {
                    "feedback": "Careful: overriding keeps the same signature in a subclass.",
                    "remediation": "Different parameter lists mean overloads, resolved at compile time.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "confuses-overload-with-override",
                    "nextNodeId": None,
                },
            },
            "keywords": ["overloading", "overriding"],
            "choiceExplanations": {
                "overload": "Correct: same name, different parameters.",
                "override": "Not quite: that requires the same signature.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-se-t7.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-se-t7", **enc}, f, ensure_ascii=False)
    print("cos201-se-t7 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
