import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t4-has-a",
    "foundation": {
        "title": "Foundation: “has-a” comes in two strengths",
        "explanation": "Aggregation and composition both mean one object holds another, but they differ in lifecycle: with aggregation the part survives independently, with composition the whole controls the part's existence. The choice is a domain decision, not a Java keyword.",
        "sections": [
            {
                "kind": "formal",
                "title": "No special syntax",
                "content": "Java has no `aggregation` or `composition` keyword. A field of another type is the mechanism; constructors, visibility and creation policy express the ownership rule.",
            },
            {
                "kind": "why",
                "title": "Why distinguish",
                "content": "The model tells readers whether removing the whole should remove the part, and it guides who is allowed to create and share the part.",
            },
        ],
        "keywords": ["aggregation", "composition", "has-a", "ownership", "lifecycle"],
    },
    "nodes": [
        {
            "id": "t4-has-a",
            "conceptId": "has-a-relationships",
            "title": "“Has-a” can mean different kinds of ownership",
            "explanation": "A university has students and an order has line items, but the lifecycle differs: a reorganized department does not delete students, while a line item exists only as part of its order.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two definitions",
                    "content": "**Aggregation** is a weak whole-part relationship: the part can exist independently of the whole. **Composition** is strong ownership: the part's lifecycle is controlled by its whole.",
                },
                {
                    "kind": "why",
                    "title": "Domain first",
                    "content": "These are domain-model decisions, not merely syntax choices.",
                },
            ],
            "example": "`Team` has `Player`s that can join other teams; `Order` has `LineItem`s that belong to it.",
            "question": {
                "prompt": "Which pair best matches composition?",
                "choices": [
                    {"id": "order", "text": "`Order` and its `LineItem`s"},
                    {"id": "team", "text": "`Team` and its `Player`s"},
                    {"id": "both", "text": "Both are composition"},
                ],
            },
            "outcomes": {
                "order": {
                    "feedback": "Right: line items exist as part of their order.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-aggregation",
                },
                "team": {
                    "feedback": "Not quite: players exist and move between teams independently.",
                    "remediation": "When the part survives the whole, the relationship is aggregation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-vs-aggregation",
                    "nextNodeId": "t4-has-a",
                    "reexplainNodeId": "t4-has-a-reexplain",
                },
                "both": {
                    "feedback": "Not quite: has-a is the umbrella term; the strength of ownership decides which kind.",
                    "remediation": "Compare lifecycles: line items die with the order, players do not.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "all-has-a-is-composition",
                    "nextNodeId": "t4-has-a",
                    "reexplainNodeId": "t4-has-a-reexplain",
                },
            },
            "keywords": ["has-a", "aggregation", "composition", "lifecycle"],
            "choiceExplanations": {
                "order": "Correct: strong ownership of the parts.",
                "team": "Not quite: players are independent.",
                "both": "Not quite: they differ in lifecycle.",
            },
        },
        {
            "id": "t4-has-a-reexplain",
            "kind": "reexplain",
            "conceptId": "has-a-relationships",
            "title": "Breaking it down: ask who owns the lifecycle",
            "explanation": "If the part still makes sense after the whole disappears, the relationship is aggregation. If the part is meaningless without the whole, it is composition.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Delete the whole",
                    "content": "Delete the team → players still exist. Delete the order → its line items have no purpose.",
                },
            ],
            "example": "A `Library` and its `Book`s: the books survive the library, so that is aggregation.",
            "question": {
                "prompt": "Delete the `Library` in the model: what happens to its `Book`s?",
                "choices": [
                    {"id": "survive", "text": "They still exist, so this is aggregation"},
                    {"id": "gone", "text": "They are destroyed, so this is composition"},
                ],
            },
            "outcomes": {
                "survive": {
                    "feedback": "Right: books outlive any one library.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-aggregation",
                },
                "gone": {
                    "feedback": "Careful: a book is not owned by a library the way a line item is owned by an order.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-vs-aggregation",
                    "nextNodeId": "t4-aggregation",
                },
            },
            "keywords": ["lifecycle", "aggregation"],
            "choiceExplanations": {
                "survive": "Correct: independent existence.",
                "gone": "Not quite: books are independent.",
            },
        },
        {
            "id": "t4-aggregation",
            "conceptId": "aggregation",
            "title": "Aggregation: the part lives on",
            "explanation": "In aggregation the whole references parts that exist independently and may be shared. Java needs no keyword: a field plus a constructor that receives the parts is enough.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "A team of players",
                    "content": "```java\nclass Team {\n    private final List<Player> players;\n    Team(List<Player> players) {\n        this.players = new ArrayList<>(players);\n    }\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Copy the structure, share the parts",
                    "content": "`new ArrayList<>(players)` protects the team's list from outside changes, but the `Player` objects themselves are still shared references.",
                },
            ],
            "example": "A player may leave one team and join another; the player object is owned by neither team.",
            "question": {
                "prompt": "The constructor copies the list. Does that also copy the `Player` objects?",
                "choices": [
                    {"id": "no", "text": "No: the list is copied but the elements are shared references"},
                    {"id": "yes", "text": "Yes: every element is cloned too"},
                    {"id": "irrelevant", "text": "It makes no difference either way"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: a new list holds the same player references.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-composition",
                },
                "yes": {
                    "feedback": "Not quite: `new ArrayList<>(players)` copies the container only.",
                    "remediation": "The copy protects the list structure; the `Player` objects are still shared.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "defensive-copy-deep",
                    "nextNodeId": "t4-aggregation",
                    "reexplainNodeId": "t4-aggregation-reexplain",
                },
                "irrelevant": {
                    "feedback": "Not quite: without the copy the caller could add or remove players from the team's list behind its back.",
                    "remediation": "Copying the list keeps the team's collection stable even if the caller mutates theirs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "defensive-copy-pointless",
                    "nextNodeId": "t4-aggregation",
                    "reexplainNodeId": "t4-aggregation-reexplain",
                },
            },
            "keywords": ["aggregation", "shared reference", "defensive copy"],
            "choiceExplanations": {
                "no": "Correct: shallow copy of the list.",
                "yes": "Not quite: elements are not cloned.",
                "irrelevant": "Not quite: the copy isolates the list structure.",
            },
        },
        {
            "id": "t4-aggregation-reexplain",
            "kind": "reexplain",
            "conceptId": "aggregation",
            "title": "Breaking it down: shallow copy, shared elements",
            "explanation": "A collection copy duplicates the container (the list of references), not the objects the references point to. Both lists then point at the same players.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Container versus contents",
                    "content": "New list = new shelf. Same books on it.",
                },
            ],
            "example": "After the copy, the caller's list and `players` are different lists containing the same `Player` references.",
            "question": {
                "prompt": "After `this.players = new ArrayList<>(players);`, changing a `Player` object through the caller's list is visible to the team, because…",
                "choices": [
                    {"id": "shared", "text": "the elements are shared references"},
                    {"id": "cloned", "text": "the elements were cloned"},
                ],
            },
            "outcomes": {
                "shared": {
                    "feedback": "Right: only the list was copied.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-composition",
                },
                "cloned": {
                    "feedback": "Careful: cloning elements would need explicit code; the constructor does not do it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "defensive-copy-deep",
                    "nextNodeId": "t4-composition",
                },
            },
            "keywords": ["shallow copy", "reference"],
            "choiceExplanations": {
                "shared": "Correct: same objects, new list.",
                "cloned": "Not quite: no cloning happens.",
            },
        },
        {
            "id": "t4-composition",
            "conceptId": "composition",
            "title": "Composition: the whole controls the part",
            "explanation": "In composition the whole creates and manages its parts. Code inside the whole decides when a part comes into existence.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "An order and its items",
                    "content": "```java\nclass Order {\n    private final List<LineItem> items = new ArrayList<>();\n    public void addItem(String name, int quantity) {\n        items.add(new LineItem(name, quantity));\n    }\n    private static class LineItem { /* fields and constructor */ }\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "The API tells the story",
                    "content": "There is no way to hand an existing `LineItem` to the order; only `addItem` creates one, inside the `Order`.",
                },
            ],
            "example": "A `LineItem` is created by its order and is never shared with another order.",
            "question": {
                "prompt": "Which detail most strongly signals composition in the `Order` example?",
                "choices": [
                    {"id": "creates", "text": "`Order` creates its own `LineItem`s and exposes no way to insert an existing one"},
                    {"id": "list", "text": "It uses an `ArrayList`"},
                    {"id": "private", "text": "The field is `private`"},
                ],
            },
            "outcomes": {
                "creates": {
                    "feedback": "Right: control over creation is what expresses ownership.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-choose",
                },
                "list": {
                    "feedback": "Not quite: the collection type says nothing about ownership.",
                    "remediation": "Aggregation could use an `ArrayList` too; who creates and shares the parts is the distinguishing signal.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-is-data-structure",
                    "nextNodeId": "t4-composition",
                    "reexplainNodeId": "t4-composition-reexplain",
                },
                "private": {
                    "feedback": "Not quite: privacy hides the field, but aggregation can also use private fields.",
                    "remediation": "The lifecycle control (creation and non-sharing) is what makes it composition.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-is-privacy",
                    "nextNodeId": "t4-composition",
                    "reexplainNodeId": "t4-composition-reexplain",
                },
            },
            "keywords": ["composition", "ownership", "creation"],
            "choiceExplanations": {
                "creates": "Correct: the whole controls creation.",
                "list": "Not quite: any relationship can use a list.",
                "private": "Not quite: privacy alone does not imply composition.",
            },
        },
        {
            "id": "t4-composition-reexplain",
            "kind": "reexplain",
            "conceptId": "composition",
            "title": "Breaking it down: who calls `new`?",
            "explanation": "Ownership is best read from object creation. If the whole creates the parts and never hands them out, it owns their lifecycle. If parts arrive from outside, the relationship is weaker.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Follow `new`",
                    "content": "`new LineItem(...)` inside `Order` → composition. `Team(List<Player> players)` receives ready-made players → aggregation.",
                },
            ],
            "example": "The `LineItem` constructor is private, so only `Order` can make one.",
            "question": {
                "prompt": "`Team` receives a ready-made list of players. That is…",
                "choices": [
                    {"id": "aggregation", "text": "aggregation: the parts come from outside"},
                    {"id": "composition", "text": "composition: the team holds them"},
                ],
            },
            "outcomes": {
                "aggregation": {
                    "feedback": "Right: the team does not control the players' creation.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-choose",
                },
                "composition": {
                    "feedback": "Careful: holding a reference is not the same as owning the lifecycle.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-vs-aggregation",
                    "nextNodeId": "t4-choose",
                },
            },
            "keywords": ["creation", "ownership"],
            "choiceExplanations": {
                "aggregation": "Correct: parts arrive from outside.",
                "composition": "Not quite: the team does not create the players.",
            },
        },
        {
            "id": "t4-choose",
            "conceptId": "choosing-relationship",
            "title": "Choose the relationship from the rules",
            "explanation": "Four questions decide: can the part exist without this whole, can it be shared among wholes, should it outlive the whole, and who constructs and changes it?",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Apply the questions",
                    "content": "`Car` and `Engine`: composition when the engine is treated as part of that car. `Library` and `Book`: aggregation or association, because books exist independently and move between libraries.",
                },
                {
                    "kind": "why",
                    "title": "Answers drive the design",
                    "content": "If the part is shared or survives the whole, do not let the whole create and hide it.",
                },
            ],
            "example": "A `Department` does not compose `Student`: a student can transfer and remains in the system.",
            "question": {
                "prompt": "A `Library` and its `Book`s: which relationship usually fits?",
                "choices": [
                    {"id": "aggregation", "text": "Aggregation: books exist independently and can move"},
                    {"id": "composition", "text": "Composition: the library creates and owns its books"},
                    {"id": "inheritance", "text": "Inheritance: a book is a library"},
                ],
            },
            "outcomes": {
                "aggregation": {
                    "feedback": "Right: the books outlive and can move between libraries.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-not-inheritance",
                },
                "composition": {
                    "feedback": "Not quite: books survive the library and are shared.",
                    "remediation": "When the part exists independently, the ownership is weak: aggregation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-vs-aggregation",
                    "nextNodeId": "t4-choose",
                    "reexplainNodeId": "t4-choose-reexplain",
                },
                "inheritance": {
                    "feedback": "Not quite: a book is not a kind of library.",
                    "remediation": "That is a has-a relationship, not an is-a relationship.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "has-a-is-a",
                    "nextNodeId": "t4-choose",
                    "reexplainNodeId": "t4-choose-reexplain",
                },
            },
            "keywords": ["aggregation", "composition", "design questions"],
            "choiceExplanations": {
                "aggregation": "Correct: independent parts.",
                "composition": "Not quite: books are not owned that tightly.",
                "inheritance": "Not quite: that is not an is-a.",
            },
        },
        {
            "id": "t4-choose-reexplain",
            "kind": "reexplain",
            "conceptId": "choosing-relationship",
            "title": "Breaking it down: walk the four questions",
            "explanation": "For each relationship answer: independent existence? shared? outlives the whole? who constructs it? The more answers point to independence, the more the relationship is aggregation.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Score it",
                    "content": "`Department`–`Student`: students exist without it, can transfer, outlive it → aggregation or association.",
                },
            ],
            "example": "`Order`–`LineItem`: no independent existence, not shared, created by the whole → composition.",
            "question": {
                "prompt": "`Car` and its `Engine`, where the engine is created with the car and never shared: that is…",
                "choices": [
                    {"id": "composition", "text": "Composition"},
                    {"id": "aggregation", "text": "Aggregation"},
                ],
            },
            "outcomes": {
                "composition": {
                    "feedback": "Right: the whole creates and owns the part.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t4-not-inheritance",
                },
                "aggregation": {
                    "feedback": "Careful: nothing here is shared or independent.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "composition-vs-aggregation",
                    "nextNodeId": "t4-not-inheritance",
                },
            },
            "keywords": ["ownership", "design questions"],
            "choiceExplanations": {
                "composition": "Correct: strong ownership.",
                "aggregation": "Not quite: the part is not independent here.",
            },
        },
        {
            "id": "t4-not-inheritance",
            "conceptId": "composition-vs-inheritance",
            "title": "Do not confuse composition with inheritance",
            "explanation": "Inheritance means “is-a”; composition means “has-a”. A `SavingsAccount` is an `Account`; a `Car` has an `Engine`. Using inheritance only to reuse code creates a false model and makes future changes harder.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The sentence test",
                    "content": "Say “X is a Y”: if it sounds false, do not extend. Say “X has a Y”: if true, use a field.",
                },
                {
                    "kind": "why",
                    "title": "False models cost later",
                    "content": "`class Car extends Engine` compiles and reuses code, but a car is not an engine.",
                },
            ],
            "example": "`Department` usually does not compose `Student`: it may associate with them without owning their existence.",
            "question": {
                "prompt": "A `Car` has an `Engine`. Which is the accurate model?",
                "choices": [
                    {"id": "field", "text": "`class Car { private Engine engine; }`"},
                    {"id": "extend", "text": "`class Car extends Engine`"},
                    {"id": "both", "text": "Both are equally accurate"},
                ],
            },
            "outcomes": {
                "field": {
                    "feedback": "Right: has-a is modelled with a field.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "extend": {
                    "feedback": "Not quite: a car is not a kind of engine.",
                    "remediation": "Inheritance is for true is-a relationships; a field models has-a.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "has-a-is-a",
                    "nextNodeId": "t4-not-inheritance",
                    "reexplainNodeId": "t4-not-inheritance-reexplain",
                },
                "both": {
                    "feedback": "Not quite: only one of them states the relationship truthfully.",
                    "remediation": "`extends` claims “is-a”, which is false here; the field claims “has-a”, which is true.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "has-a-is-a",
                    "nextNodeId": "t4-not-inheritance",
                    "reexplainNodeId": "t4-not-inheritance-reexplain",
                },
            },
            "keywords": ["inheritance", "composition", "is-a", "has-a"],
            "choiceExplanations": {
                "field": "Correct: has-a via a field.",
                "extend": "Not quite: a car is not an engine.",
                "both": "Not quite: the models mean different things.",
            },
        },
        {
            "id": "t4-not-inheritance-reexplain",
            "kind": "reexplain",
            "conceptId": "composition-vs-inheritance",
            "title": "Breaking it down: say the sentence out loud",
            "explanation": "“A car is an engine” is false, so `extends` is wrong. “A car has an engine” is true, so a field is right. Inheritance is for true subtype relationships.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "is-a versus has-a",
                    "content": "is-a → `extends`. has-a → field.",
                },
            ],
            "example": "`SavingsAccount` is an `Account` → extends. `Car` has an `Engine` → field.",
            "question": {
                "prompt": "“A student is a department” is false. So `Student` should…",
                "choices": [
                    {"id": "field", "text": "not extend `Department`; maybe hold a reference if needed"},
                    {"id": "extend", "text": "extend `Department` anyway for code reuse"},
                ],
            },
            "outcomes": {
                "field": {
                    "feedback": "Right: false is-a, so no inheritance.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "extend": {
                    "feedback": "Careful: reuse is not a reason for a false subtype.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "has-a-is-a",
                    "nextNodeId": None,
                },
            },
            "keywords": ["is-a", "has-a"],
            "choiceExplanations": {
                "field": "Correct: the is-a sentence fails.",
                "extend": "Not quite: reuse does not justify the model.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t4.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t4", **enc}, f, ensure_ascii=False)
    print("cos201-java-t4 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
