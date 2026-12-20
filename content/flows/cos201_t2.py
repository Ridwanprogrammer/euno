import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t2-class-object",
    "foundation": {
        "title": "Foundation: a class describes a kind of thing; an object is one instance",
        "explanation": "A class bundles fields (state) and methods (behaviour) into one definition. `new` creates an object, and each object has its own field values. Encapsulation decides which code may touch that state, and a constructor makes sure an object starts out valid.",
        "sections": [
            {
                "kind": "formal",
                "title": "Three ideas in one place",
                "content": "A **class** is the blueprint, an **object** is one instance built from it, and a **reference** variable stores where that instance lives. A constructor runs at creation time; private fields plus public methods control what the outside world can change.",
            },
            {
                "kind": "why",
                "title": "Why the protection matters",
                "content": "Without encapsulation any code could store an impossible value. With it, every change passes through a method that can check the class's rules first.",
            },
        ],
        "keywords": ["class", "object", "encapsulation", "constructor", "reference"],
    },
    "nodes": [
        {
            "id": "t2-class-object",
            "conceptId": "class-object",
            "title": "A class describes a kind; an object is one instance",
            "explanation": "A class such as `Student` declares the fields every student object has. `new Student()` allocates one object, and each object gets its own copy of those fields.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Declaring and creating",
                    "content": "```java\nclass Student {\n    String name;\n    int level;\n}\nStudent amina = new Student();\namina.name = \"Amina\";\n```\n`name` and `level` are fields; `new Student()` creates an instance.",
                },
                {
                    "kind": "why",
                    "title": "One blueprint, many objects",
                    "content": "Changing `amina.level` does not touch any other `Student` object: the class is shared, the field values are not.",
                },
            ],
            "example": "`Student a = new Student(); Student b = new Student();` creates two distinct objects.",
            "question": {
                "prompt": "After `Student a = new Student(); Student b = new Student(); a.level = 200;` what is `b.level`?",
                "choices": [
                    {"id": "zero", "text": "`0`"},
                    {"id": "twohundred", "text": "`200`, because both variables refer to the same student"},
                    {"id": "error", "text": "A compile error, because `level` was never assigned"},
                ],
            },
            "outcomes": {
                "zero": {
                    "feedback": "Right: two `new` calls made two objects, and `b`'s `level` is still its default 0.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-encapsulation",
                },
                "twohundred": {
                    "feedback": "Not quite: assigning through `a` cannot change `b`, because `a` and `b` point at different objects.",
                    "remediation": "Each `new` creates a separate object with its own fields; only an assignment like `b = a` would make them share one.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "objects-share-state",
                    "nextNodeId": "t2-class-object",
                    "reexplainNodeId": "t2-class-object-reexplain",
                },
                "error": {
                    "feedback": "Not quite: Java gives fields default values (`0`, `false`, `null`) before the constructor runs, so this compiles.",
                    "remediation": "An `int` field starts at 0, so `b.level` is 0 until you assign something else.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "fields-need-initialization",
                    "nextNodeId": "t2-class-object",
                    "reexplainNodeId": "t2-class-object-reexplain",
                },
            },
            "keywords": ["class", "object", "instance", "field", "new"],
            "choiceExplanations": {
                "zero": "Correct: separate objects, separate fields, default 0.",
                "twohundred": "Not quite: `a` and `b` are different objects.",
                "error": "Not quite: fields have defaults, so no error.",
            },
        },
        {
            "id": "t2-class-object-reexplain",
            "kind": "reexplain",
            "conceptId": "class-object",
            "title": "Breaking it down: each `new` builds a separate object",
            "explanation": "`new` is what creates an object. Two `new` calls create two objects, and each variable holds a reference to its own. Fields live inside an object, so they are separate too.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count the objects",
                    "content": "Two `new` calls → two objects. `Student c = a;` creates no object: `c` simply refers to the same one as `a`.",
                },
            ],
            "example": "`Student c = a; c.level = 300;` then `a.level` is 300: one object, two references.",
            "question": {
                "prompt": "After `Student c = a; c.level = 300;` what is `a.level`?",
                "choices": [
                    {"id": "threehundred", "text": "`300`"},
                    {"id": "zero", "text": "`0`"},
                ],
            },
            "outcomes": {
                "threehundred": {
                    "feedback": "Right: `c = a` copied the reference, so both names reach the same object.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-encapsulation",
                },
                "zero": {
                    "feedback": "Careful: no new object was created, so there is only one `level` and it changed.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "objects-share-state",
                    "nextNodeId": "t2-encapsulation",
                },
            },
            "keywords": ["reference", "alias", "object"],
            "choiceExplanations": {
                "threehundred": "Correct: one object, two references.",
                "zero": "Not quite: assignment copies the reference, not the object.",
            },
        },
        {
            "id": "t2-encapsulation",
            "conceptId": "encapsulation",
            "title": "Encapsulation protects an object's state",
            "explanation": "If any code can set `level` directly, invalid values slip in. Making the field `private` and exposing controlled methods lets the class enforce its own rules.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Private state, public operations",
                    "content": "```java\nclass Student {\n    private int level;\n    public void setLevel(int level) {\n        if (level < 100 || level > 500)\n            throw new IllegalArgumentException(\"Invalid level\");\n        this.level = level;\n    }\n    public int getLevel() { return level; }\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "A setter needs a reason",
                    "content": "A setter earns its place when it enforces a rule. A public field would offer the same convenience with none of the protection.",
                },
            ],
            "example": "`student.setLevel(900)` throws instead of storing 900.",
            "question": {
                "prompt": "Why make `level` private if `setLevel` is public?",
                "choices": [
                    {"id": "invariant", "text": "So every change goes through the setter, which can enforce the valid range"},
                    {"id": "performance", "text": "Private fields are faster to read"},
                    {"id": "unnecessary", "text": "It is unnecessary; a public field would enforce the same rule"},
                ],
            },
            "outcomes": {
                "invariant": {
                    "feedback": "Right: the setter is the gatekeeper, and the private field cannot be bypassed.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-constructors",
                },
                "performance": {
                    "feedback": "Not quite: access control is about correctness and design, not speed.",
                    "remediation": "The point of `private` is that the setter can reject bad values; performance is not the reason.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-for-performance",
                    "nextNodeId": "t2-encapsulation",
                    "reexplainNodeId": "t2-encapsulation-reexplain",
                },
                "unnecessary": {
                    "feedback": "Not quite: a public field lets any code store 900 with no check.",
                    "remediation": "Only code inside the class can see a private field, so the setter's check cannot be skipped.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-pointless",
                    "nextNodeId": "t2-encapsulation",
                    "reexplainNodeId": "t2-encapsulation-reexplain",
                },
            },
            "keywords": ["encapsulation", "private", "getter", "setter", "invariant"],
            "choiceExplanations": {
                "invariant": "Correct: controlled access preserves the rule.",
                "performance": "Not quite: it is about correctness, not speed.",
                "unnecessary": "Not quite: a public field bypasses the check.",
            },
        },
        {
            "id": "t2-encapsulation-reexplain",
            "kind": "reexplain",
            "conceptId": "encapsulation",
            "title": "Breaking it down: who is allowed to change the field?",
            "explanation": "`private` means only methods of the same class can touch the field. `public` methods are the interface the outside world uses. If the field were public, the outside world would have a second, unchecked door.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two doors",
                    "content": "Direct door (public field): no checks. Controlled door (setter): checks first, then assigns.",
                },
            ],
            "example": "With a public field, `student.level = -5;` compiles. With the setter, it throws.",
            "question": {
                "prompt": "`student.level = -5;` compiles only if `level` is…",
                "choices": [
                    {"id": "public", "text": "`public`"},
                    {"id": "private", "text": "`private`"},
                ],
            },
            "outcomes": {
                "public": {
                    "feedback": "Right: a public field is directly assignable from anywhere.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-constructors",
                },
                "private": {
                    "feedback": "Careful: `private` blocks outside access, so that line would not compile.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "encapsulation-pointless",
                    "nextNodeId": "t2-constructors",
                },
            },
            "keywords": ["private", "public"],
            "choiceExplanations": {
                "public": "Correct: only a public field allows direct assignment.",
                "private": "Not quite: private fields are hidden from other classes.",
            },
        },
        {
            "id": "t2-constructors",
            "conceptId": "constructors",
            "title": "A constructor establishes a valid starting state",
            "explanation": "A constructor runs when an object is created. It has the class name and no return type, and it should leave the object valid. `this.name = name` assigns the parameter to the field.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Initialise through the rules",
                    "content": "```java\npublic Student(String name, int level) {\n    this.name = name;\n    setLevel(level); // reuse the validation\n}\n```",
                },
                {
                    "kind": "notation",
                    "title": "Reading `this`",
                    "content": "In `this.name = name`, the left side is the field of the current object and the right side is the parameter.",
                },
            ],
            "example": "`new Student(\"Amina\", 900)` throws inside the constructor, so no invalid object escapes.",
            "question": {
                "prompt": "In `this.name = name;` inside a constructor, which side is the field?",
                "choices": [
                    {"id": "left", "text": "`this.name` on the left"},
                    {"id": "right", "text": "`name` on the right"},
                    {"id": "both", "text": "Both refer to the field"},
                ],
            },
            "outcomes": {
                "left": {
                    "feedback": "Right: `this.name` names the field; the bare `name` is the parameter.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-references",
                },
                "right": {
                    "feedback": "Not quite: the bare `name` is the parameter that shadows the field.",
                    "remediation": "`this` refers to the current object, so `this.name` is its field.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "this-shadowing",
                    "nextNodeId": "t2-constructors",
                    "reexplainNodeId": "t2-constructors-reexplain",
                },
                "both": {
                    "feedback": "Not quite: they are two different variables that happen to share a name.",
                    "remediation": "The parameter is local to the constructor; `this.name` is the object's field.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "this-shadowing",
                    "nextNodeId": "t2-constructors",
                    "reexplainNodeId": "t2-constructors-reexplain",
                },
            },
            "keywords": ["constructor", "this", "overloading", "initialization"],
            "choiceExplanations": {
                "left": "Correct: `this.name` is the field.",
                "right": "Not quite: the right side is the parameter.",
                "both": "Not quite: they are distinct variables.",
            },
        },
        {
            "id": "t2-constructors-reexplain",
            "kind": "reexplain",
            "conceptId": "constructors",
            "title": "Breaking it down: parameters shadow fields",
            "explanation": "Inside the constructor, the parameter name hides the field of the same name. Writing `this.` reaches the object's field; without it you only see the parameter.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Shadowing",
                    "content": "`name = name;` assigns the parameter to itself. `this.name = name;` copies the parameter into the field.",
                },
            ],
            "example": "`level = level;` does nothing; `this.level = level;` updates the object.",
            "question": {
                "prompt": "What does `level = level;` do inside a constructor?",
                "choices": [
                    {"id": "nothing", "text": "Nothing: it assigns the parameter to itself"},
                    {"id": "field", "text": "It updates the object's field"},
                ],
            },
            "outcomes": {
                "nothing": {
                    "feedback": "Right: without `this`, both sides are the parameter.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-references",
                },
                "field": {
                    "feedback": "Careful: the parameter shadows the field, so the field is untouched.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "this-shadowing",
                    "nextNodeId": "t2-references",
                },
            },
            "keywords": ["this", "shadowing", "parameter"],
            "choiceExplanations": {
                "nothing": "Correct: parameter = parameter.",
                "field": "Not quite: the field needs `this.`.",
            },
        },
        {
            "id": "t2-references",
            "conceptId": "references-identity",
            "title": "Object variables hold references",
            "explanation": "A variable of class type stores a reference to an object, not the object contents. Two variables can point at one object, and `null` points at nothing.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Aliasing in action",
                    "content": "```java\nStudent a = new Student(\"Amina\", 200);\nStudent b = a;      // same object\nb.setLevel(300);\nSystem.out.println(a.getLevel()); // 300\n```",
                },
                {
                    "kind": "why",
                    "title": "`null` is not an object",
                    "content": "Calling a method through a `null` reference throws `NullPointerException`.",
                },
            ],
            "example": "`b = null;` does not destroy the object while `a` still refers to it.",
            "question": {
                "prompt": "What is printed by the code in the section above?",
                "choices": [
                    {"id": "threehundred", "text": "`300`"},
                    {"id": "twohundred", "text": "`200`"},
                    {"id": "npe", "text": "A `NullPointerException`"},
                ],
            },
            "outcomes": {
                "threehundred": {
                    "feedback": "Right: `b = a` copied the reference, so the setter changed the one shared object.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-putting-together",
                },
                "twohundred": {
                    "feedback": "Not quite: `b = a` does not copy the object; both variables point to the same one.",
                    "remediation": "Changing the object through one reference is visible through every reference to it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "references-copy-object",
                    "nextNodeId": "t2-references",
                    "reexplainNodeId": "t2-references-reexplain",
                },
                "npe": {
                    "feedback": "Not quite: neither variable is null here; they both point to a real object.",
                    "remediation": "`b = a` makes them aliases of one object, so the call succeeds.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "null-on-alias",
                    "nextNodeId": "t2-references",
                    "reexplainNodeId": "t2-references-reexplain",
                },
            },
            "keywords": ["reference", "alias", "null", "NullPointerException"],
            "choiceExplanations": {
                "threehundred": "Correct: one object, two references.",
                "twohundred": "Not quite: the object was changed through `b`.",
                "npe": "Not quite: nothing is null.",
            },
        },
        {
            "id": "t2-references-reexplain",
            "kind": "reexplain",
            "conceptId": "references-identity",
            "title": "Breaking it down: follow the arrow, not a copy",
            "explanation": "Draw each variable as an arrow to an object. Assignment copies the arrow. Changing the object is visible through every arrow that points to it.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One box, two arrows",
                    "content": "`b = a` adds an arrow; it does not duplicate the box.",
                },
            ],
            "example": "After `b = null;`, `a` still points to the object.",
            "question": {
                "prompt": "After `Student b = a; b = null;` is `a` null?",
                "choices": [
                    {"id": "no", "text": "No: `a` still refers to the object"},
                    {"id": "yes", "text": "Yes: both variables become null"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: reassigning `b` does not affect `a`'s reference.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-putting-together",
                },
                "yes": {
                    "feedback": "Careful: variables are independent; `b = null` only changes `b`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "references-copy-object",
                    "nextNodeId": "t2-putting-together",
                },
            },
            "keywords": ["reference", "null"],
            "choiceExplanations": {
                "no": "Correct: `a` keeps its arrow.",
                "yes": "Not quite: assignment to `b` does not touch `a`.",
            },
        },
        {
            "id": "t2-putting-together",
            "conceptId": "using-objects",
            "title": "Use the public interface, not the internals",
            "explanation": "The caller creates an object and asks for changes through methods. The object decides whether the request is legal, so the caller never reaches into private fields.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "A small use",
                    "content": "```java\nStudent student = new Student(\"Amina\", 200);\nstudent.setLevel(300);\nSystem.out.println(student.getLevel());\n```",
                },
            ],
            "example": "If the caller asks for level 900, the setter rejects it and the state stays valid.",
            "question": {
                "prompt": "With the constructor and setter from this topic, what happens on `student.setLevel(900);`?",
                "choices": [
                    {"id": "throws", "text": "It throws `IllegalArgumentException` and `level` keeps its old value"},
                    {"id": "stores", "text": "`level` becomes 900"},
                    {"id": "ignored", "text": "The call is silently ignored"},
                ],
            },
            "outcomes": {
                "throws": {
                    "feedback": "Right: the check fails and `throw` exits before the assignment.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "stores": {
                    "feedback": "Not quite: 900 is outside the allowed range, so the assignment never runs.",
                    "remediation": "The setter checks the range first; only a valid value reaches `this.level = level;`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "setter-accepts-anything",
                    "nextNodeId": "t2-putting-together",
                    "reexplainNodeId": "t2-putting-together-reexplain",
                },
                "ignored": {
                    "feedback": "Not quite: the setter does not quietly drop bad input; it throws so the caller notices.",
                    "remediation": "Silent failure hides bugs; the exception reports the invalid request.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "setter-silently-ignores",
                    "nextNodeId": "t2-putting-together",
                    "reexplainNodeId": "t2-putting-together-reexplain",
                },
            },
            "keywords": ["getter", "setter", "client", "invariant"],
            "choiceExplanations": {
                "throws": "Correct: validation fails before assignment.",
                "stores": "Not quite: 900 is rejected.",
                "ignored": "Not quite: an exception is thrown.",
            },
        },
        {
            "id": "t2-putting-together-reexplain",
            "kind": "reexplain",
            "conceptId": "using-objects",
            "title": "Breaking it down: the setter is a gatekeeper",
            "explanation": "A call like `setLevel(900)` runs ordinary code: the check runs first, and `throw` stops the method before the assignment. Nothing is stored.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Order inside the setter",
                    "content": "1. Check the range. 2. Either throw, or assign.",
                },
            ],
            "example": "`setLevel(300)` passes the check and assigns; `setLevel(900)` throws and assigns nothing.",
            "question": {
                "prompt": "Inside `setLevel(900)`, does `this.level = level;` run?",
                "choices": [
                    {"id": "no", "text": "No: the throw runs first and exits the method"},
                    {"id": "yes", "text": "Yes, and then the exception is thrown"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: `throw` exits immediately, so the assignment is skipped.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "yes": {
                    "feedback": "Careful: the throw happens before the assignment line.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "setter-accepts-anything",
                    "nextNodeId": None,
                },
            },
            "keywords": ["setter", "throw"],
            "choiceExplanations": {
                "no": "Correct: throw exits the method.",
                "yes": "Not quite: the assignment is after the check.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t2.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t2", **enc}, f, ensure_ascii=False)
    print("cos201-java-t2 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
