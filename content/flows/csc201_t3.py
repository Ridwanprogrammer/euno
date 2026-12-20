import json
from flowlib import payload

FLOW = {
    "version": 3,
    "startNodeId": "t3-box",
    "foundation": {
        "title": "A class diagram is a map of the concepts, not a screenshot of code",
        "explanation": "Before implementation, designers sketch the important things in the domain and how they connect. UML gives that sketch a standard notation, so a reader can tell an attribute from an operation, a link from an ownership, and a specialisation from a plain association.",
        "sections": [
            {
                "kind": "formal",
                "title": "What the notation is for",
                "content": r"A class diagram shows **static structure**: classes, their data and operations, and the relationships between them. It says nothing about the order in which events happen.",
            },
        ],
        "keywords": ["UML", "class diagram", "static structure"],
    },
    "nodes": [
        {
            "id": "t3-box",
            "conceptId": "class-box-notation",
            "title": "A class box answers two questions about a concept",
            "explanation": r"A class box has compartments for the class name, its attributes and its operations. A leading `-` marks a private attribute; a leading `+` marks a public operation.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Read the compartments",
                    "content": r"`- code: String` is a private attribute named `code` of type `String`. `+ enroll(student): void` is a public operation taking a student and returning nothing.",
                },
                {
                    "kind": "media",
                    "title": "One diagram, four relationships",
                    "content": """```mermaid
classDiagram
    class Student {
      -name: String
      +enroll(course)
    }
    class Course {
      -code: String
      -title: String
    }
    Student "*" --> "*" Course : takes
    class Department
    Department "1" o-- "0..*" Course : groups
    class Account
    class SavingsAccount
    Account <|-- SavingsAccount
```""",
                },
            ],
            "example": r"`Course` is the plan; `CSC215` is one object built from it.",
            "question": {
                "prompt": "In a class box, what does `- title: String` mean?",
                "choices": [
                    {"id": "private-attribute", "text": "A private attribute called `title` of type `String`"},
                    {"id": "public-op", "text": "A public operation called `title`"},
                    {"id": "return", "text": "A method returning a `String` named `title`"},
                ],
            },
            "outcomes": {
                "private-attribute": {
                    "feedback": "Right: minus means private, and the colon introduces the type.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-multiplicity",
                },
                "public-op": {
                    "feedback": "Not quite: a plus and parentheses would mark an operation.",
                    "remediation": "Look at the prefix and the punctuation: `- name: Type` is an attribute; `+ name(arg): Type` is an operation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "attribute-operation-confusion",
                    "nextNodeId": "t3-box",
                    "reexplainNodeId": "t3-box-focus",
                },
                "return": {
                    "feedback": "Not quite: there are no parentheses or parameter list here.",
                    "remediation": "A return type follows a colon after an operation's parentheses.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "attribute-operation-confusion",
                    "nextNodeId": "t3-box",
                    "reexplainNodeId": "t3-box-focus",
                },
            },
            "keywords": ["class box", "attribute", "operation", "visibility"],
            "choiceExplanations": {
                "private-attribute": "Correct: private attribute.",
                "public-op": "Not quite: an operation needs `+` and parentheses.",
                "return": "Not quite: no operation is shown here.",
            },
        },
        {
            "id": "t3-box-focus",
            "kind": "reexplain",
            "conceptId": "class-box-notation",
            "title": "The prefix and the parentheses settle it",
            "explanation": "Read three things in order: the sign gives visibility, the name gives the member, and parentheses tell you it is an operation rather than a stored value.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two examples",
                    "content": r"`- age: int` is a private attribute. `+ enroll(student): void` is a public operation.",
                },
            ],
            "example": r"`+ title: String` would be a public attribute, not an operation.",
            "question": {
                "prompt": "Which line shows a public operation?",
                "choices": [
                    {"id": "op", "text": "`+ enroll(student): void`"},
                    {"id": "attr", "text": "`- enroll: void`"},
                ],
            },
            "outcomes": {
                "op": {
                    "feedback": "Right: plus, name, parentheses, return type.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-multiplicity",
                },
                "attr": {
                    "feedback": "Careful: minus and no parentheses describe an attribute.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "attribute-operation-confusion",
                    "nextNodeId": "t3-multiplicity",
                },
            },
            "keywords": ["visibility", "operation"],
            "choiceExplanations": {
                "op": "Correct: a public operation.",
                "attr": "Not quite: that is a private attribute.",
            },
        },
        {
            "id": "t3-multiplicity",
            "conceptId": "multiplicity",
            "title": "Multiplicity encodes a rule about the domain",
            "explanation": r"The labels `1`, `0..1`, `*` and `1..*` at the ends of an association say how many objects may participate. They are constraints, not decoration.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Read both ends",
                    "content": r"A student taking many courses and a course having many students is written `*` at both ends: a many-to-many association.",
                },
            ],
            "example": r"`1..*` means at least one and possibly many at that end; `0..1` means optionally one.",
            "question": {
                "prompt": "A student may take many courses and a course has many students. What should the association show?",
                "choices": [
                    {"id": "many-many", "text": "`*` at both ends"},
                    {"id": "one-many", "text": "`1` at the student end and `*` at the course end"},
                    {"id": "inherit", "text": "A generalisation arrow instead of an association"},
                ],
            },
            "outcomes": {
                "many-many": {
                    "feedback": "Right: many on each side describes the rule accurately.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-diamond",
                },
                "one-many": {
                    "feedback": "Not quite: one student enrolling in many courses is only half the story.",
                    "remediation": "Read the rule from both directions before choosing the labels.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "multiplicity-one-direction",
                    "nextNodeId": "t3-multiplicity",
                },
                "inherit": {
                    "feedback": "Not quite: a student is not a kind of course.",
                    "remediation": "Generalisation is an is-a relationship; enrollment is a link between separate concepts.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "association-as-inheritance",
                    "nextNodeId": "t3-multiplicity",
                },
            },
            "keywords": ["multiplicity", "association", "constraint"],
            "choiceExplanations": {
                "many-many": "Correct: many-to-many.",
                "one-many": "Not quite: that captures only one direction.",
                "inherit": "Not quite: this is a link, not inheritance.",
            },
        },
        {
            "id": "t3-diamond",
            "conceptId": "whole-part",
            "title": "The diamond belongs to the whole",
            "explanation": r"Aggregation and composition are both has-a relationships. UML places a hollow diamond at the whole for aggregation and a filled diamond for composition.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Lifetime decides the symbol",
                    "content": "If parts can outlive the whole, use aggregation. If the whole controls their lifetime, use composition.",
                },
            ],
            "example": r"A `House` whose `Room` objects make no sense after demolition is composition; a `Team` whose `Player`s join other teams is usually a plain association.",
            "question": {
                "prompt": "Rooms cannot meaningfully exist after their House is removed. Which relationship fits?",
                "choices": [
                    {"id": "composition", "text": "Composition, with a filled diamond at `House`"},
                    {"id": "aggregation", "text": "Aggregation, with a hollow diamond at `House`"},
                    {"id": "plain", "text": "A plain association with no diamond"},
                ],
            },
            "outcomes": {
                "composition": {
                    "feedback": "Right: the rooms' lifetime is tied to the house.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-generalisation",
                },
                "aggregation": {
                    "feedback": "Not quite: aggregation allows the part to survive independently.",
                    "remediation": "Ask whether the part has a life outside the whole. Here it does not.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "whole-part-strength",
                    "nextNodeId": "t3-diamond",
                    "reexplainNodeId": "t3-diamond-focus",
                },
                "plain": {
                    "feedback": "Not quite: a lifetime dependency is stronger than a plain link.",
                    "remediation": "When the whole owns the parts, show composition with a filled diamond.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "whole-part-strength",
                    "nextNodeId": "t3-diamond",
                    "reexplainNodeId": "t3-diamond-focus",
                },
            },
            "keywords": ["aggregation", "composition", "whole-part", "lifetime"],
            "choiceExplanations": {
                "composition": "Correct: filled diamond at the whole.",
                "aggregation": "Not quite: hollow diamond means the part can outlive the whole.",
                "plain": "Not quite: lifetime coupling needs composition.",
            },
        },
        {
            "id": "t3-diamond-focus",
            "kind": "reexplain",
            "conceptId": "whole-part",
            "title": "Ask whether the part survives the whole",
            "explanation": "One question separates the two diamonds: if you delete the whole, does the part still make sense in this model? Yes means aggregation; no means composition.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two outcomes",
                    "content": "Players remain people after a team disbands, so a plain association or aggregation fits. Rooms do not remain in the model after the house is gone, so composition fits.",
                },
            ],
            "example": r"A `Question` that exists only inside one `ExamAttempt` is composition.",
            "question": {
                "prompt": "Players can join another team when their current team disbands. What fits best?",
                "choices": [
                    {"id": "plain", "text": "A plain association (or at most aggregation)"},
                    {"id": "composition", "text": "Composition, because the team holds them"},
                ],
            },
            "outcomes": {
                "plain": {
                    "feedback": "Right: holding a reference is not ownership of a lifetime.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-generalisation",
                },
                "composition": {
                    "feedback": "Careful: the players survive the team, so composition is too strong.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "whole-part-strength",
                    "nextNodeId": "t3-generalisation",
                },
            },
            "keywords": ["aggregation", "composition"],
            "choiceExplanations": {
                "plain": "Correct: no lifetime dependency.",
                "composition": "Not quite: composition would end the parts with the whole.",
            },
        },
        {
            "id": "t3-generalisation",
            "conceptId": "generalisation",
            "title": "The hollow triangle points at the more general class",
            "explanation": r"Generalisation is an is-a relationship. If `SavingsAccount` specialises `Account`, draw a hollow triangle from the child pointing toward `Account`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Do not confuse the arrows",
                    "content": "A hollow triangle means inheritance. A diamond means whole-part. A plain line with multiplicities means association.",
                },
            ],
            "example": r"`Dog` and `Cat` both generalise to `Animal`; the triangles point upward to `Animal`.",
            "question": {
                "prompt": "`SavingsAccount` specialises `Account`. How is that drawn?",
                "choices": [
                    {"id": "triangle", "text": "A hollow triangle from `SavingsAccount` to `Account`"},
                    {"id": "diamond", "text": "A filled diamond at `Account`"},
                    {"id": "line", "text": "A plain line with `*` at both ends"},
                ],
            },
            "outcomes": {
                "triangle": {
                    "feedback": "Right: is-a relationships use the hollow triangle.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t3-check",
                },
                "diamond": {
                    "feedback": "Not quite: a diamond describes ownership, not specialisation.",
                    "remediation": "The triangle points from the specific class to the general one.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "generalisation-symbol",
                    "nextNodeId": "t3-generalisation",
                },
                "line": {
                    "feedback": "Not quite: that describes a many-to-many association.",
                    "remediation": "An is-a relationship needs a generalisation arrow.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "generalisation-symbol",
                    "nextNodeId": "t3-generalisation",
                },
            },
            "keywords": ["generalisation", "inheritance", "is-a"],
            "choiceExplanations": {
                "triangle": "Correct: hollow triangle toward the parent.",
                "diamond": "Not quite: that is whole-part.",
                "line": "Not quite: that is an association.",
            },
        },
        {
            "id": "t3-check",
            "conceptId": "diagram-consistency",
            "title": "A good diagram can reveal gaps, not prove behaviour",
            "explanation": "Check that names come from the domain, multiplicities match real rules and relationship kinds match lifetimes, and that the code agrees with the picture. Behaviour still needs other evidence.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Four checks before trusting it",
                    "content": "Names should be domain concepts; multiplicities should be real constraints; relationship kinds should be justified; and the diagram should agree with the implementation.",
                },
            ],
            "example": r"If enrollment carries a date or grade, model it as an `Enrollment` class rather than hiding the data in a bare link.",
            "question": {
                "prompt": "Can a correct-looking class diagram prove the system behaves correctly?",
                "choices": [
                    {"id": "no", "text": "No: it models structure; behaviour needs other evidence"},
                    {"id": "yes", "text": "Yes: correct relationships imply correct behaviour"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: a structural model can reveal missing concepts, not execution behaviour.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "yes": {
                    "feedback": "Careful: structure and behaviour are different claims.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "diagram-proves-behaviour",
                    "nextNodeId": None,
                },
            },
            "keywords": ["consistency", "static model", "verification"],
            "choiceExplanations": {
                "no": "Correct: structure is not behaviour.",
                "yes": "Not quite: a diagram cannot prove execution behaviour.",
            },
        },
    ],
}

if __name__ == "__main__":
    out = payload("csc201-se-t3", FLOW, "assets/csc201-se-t3.notes.md")
    with open("csc201-se-t3.payload.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print("csc201-se-t3 OK:", out["total"], "chars |", len(out["notes"]), "notes |", len(FLOW["nodes"]), "nodes")
