import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t6-choose",
    "foundation": {
        "title": "Foundation: pick the container from how you use the data",
        "explanation": "Java's Collections Framework separates interfaces (List, Set, Map, Queue) from implementations (ArrayList, HashSet, HashMap…). The interface describes behaviour; the implementation decides performance and ordering. Generics record the element type so the compiler can check it.",
        "sections": [
            {
                "kind": "formal",
                "title": "Four shapes",
                "content": "`List`: sequence, duplicates allowed. `Set`: unique elements. `Map`: key → value. `Queue`: items awaiting processing.",
            },
            {
                "kind": "why",
                "title": "Declare the interface",
                "content": "`List<String> courses = new ArrayList<>();` keeps code independent of the implementation: switching to `LinkedList` touches one line.",
            },
        ],
        "keywords": ["List", "Set", "Map", "Queue", "generics", "ArrayList", "hashCode"],
    },
    "nodes": [
        {
            "id": "t6-choose",
            "conceptId": "collection-choice",
            "title": "Choose the collection by how you use the data",
            "explanation": "A list of courses, a unique set of student IDs, a map from course code to course: these are different jobs. The interface names the behaviour you need.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Four shapes",
                    "content": "`List` keeps sequence and allows duplicates. `Set` keeps unique elements by equality. `Map` associates unique keys with values. `Queue` represents items awaiting processing.",
                },
                {
                    "kind": "why",
                    "title": "Interface versus implementation",
                    "content": "`List` describes behaviour; `ArrayList` or `LinkedList` decide performance and ordering details.",
                },
            ],
            "example": "Exam questions in order that may repeat → `List`. Unique course codes → `Set`. Look up a course by code → `Map`.",
            "question": {
                "prompt": "Which structure keeps a collection of unique student IDs?",
                "choices": [
                    {"id": "set", "text": "`Set`"},
                    {"id": "list", "text": "`List`"},
                    {"id": "map", "text": "`Map`"},
                ],
            },
            "outcomes": {
                "set": {
                    "feedback": "Right: a `Set` keeps each element once.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-lists",
                },
                "list": {
                    "feedback": "Not quite: a `List` happily stores duplicates.",
                    "remediation": "Uniqueness is exactly what the `Set` interface guarantees.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "list-for-unique",
                    "nextNodeId": "t6-choose",
                    "reexplainNodeId": "t6-choose-reexplain",
                },
                "map": {
                    "feedback": "Not quite: a `Map` is for key → value lookup; its keys are unique, but it is not the plain container for unique elements.",
                    "remediation": "When you only need unique elements, use `Set`; choose `Map` when each key has an associated value.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "map-for-unique-elements",
                    "nextNodeId": "t6-choose",
                    "reexplainNodeId": "t6-choose-reexplain",
                },
            },
            "keywords": ["List", "Set", "Map", "Queue", "interface"],
            "choiceExplanations": {
                "set": "Correct: uniqueness is a Set's job.",
                "list": "Not quite: lists allow duplicates.",
                "map": "Not quite: that is for key-value pairs.",
            },
        },
        {
            "id": "t6-choose-reexplain",
            "kind": "reexplain",
            "conceptId": "collection-choice",
            "title": "Breaking it down: say the job in a sentence",
            "explanation": "“Keep these in order, repeats allowed” → List. “Keep each one once” → Set. “Look something up by key” → Map. “Process in arrival order” → Queue.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Job → interface",
                    "content": "ordered with repeats → `List`; unique → `Set`; key → value → `Map`; pending work → `Queue`.",
                },
            ],
            "example": "An attendance record by student ID: “look up by ID” → `Map`.",
            "question": {
                "prompt": "“Remember each course code once, order does not matter” → which interface?",
                "choices": [
                    {"id": "set", "text": "`Set`"},
                    {"id": "list", "text": "`List`"},
                ],
            },
            "outcomes": {
                "set": {
                    "feedback": "Right: unique elements, no duplicates.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-lists",
                },
                "list": {
                    "feedback": "Careful: a `List` would keep repeated codes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "list-for-unique",
                    "nextNodeId": "t6-lists",
                },
            },
            "keywords": ["Set", "uniqueness"],
            "choiceExplanations": {
                "set": "Correct: uniqueness.",
                "list": "Not quite: duplicates are allowed in a list.",
            },
        },
        {
            "id": "t6-lists",
            "conceptId": "lists",
            "title": "ArrayList versus LinkedList",
            "explanation": "`ArrayList` is a resizable array: fast indexed access, but shifting on insert or remove near the front. `LinkedList` is linked nodes: cheap insert or remove when the position is known, slow arbitrary index. Choosing by habit does not make a program faster.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Work through the interface",
                    "content": "```java\nList<String> courses = new ArrayList<>();\ncourses.add(\"CSC215\");\ncourses.add(\"MTH201\");\nSystem.out.println(courses.get(0));\n```",
                },
                {
                    "kind": "why",
                    "title": "Declare the interface",
                    "content": "`List<String> courses` depends on the behaviour, not on the implementation.",
                },
            ],
            "example": "`courses.get(1000)` walks the chain on a `LinkedList`, but jumps straight there on an `ArrayList`.",
            "question": {
                "prompt": "Which operation is `ArrayList` clearly better at?",
                "choices": [
                    {"id": "index", "text": "`get(i)` by index"},
                    {"id": "frontinsert", "text": "Inserting at the front repeatedly"},
                    {"id": "identical", "text": "None: the two are identical in performance"},
                ],
            },
            "outcomes": {
                "index": {
                    "feedback": "Right: array indexing is direct.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-sets-maps",
                },
                "frontinsert": {
                    "feedback": "Not quite: front insertion shifts the whole array.",
                    "remediation": "`LinkedList` relinks nodes at the front cheaply; `ArrayList` must move elements.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "arraylist-better-everywhere",
                    "nextNodeId": "t6-lists",
                    "reexplainNodeId": "t6-lists-reexplain",
                },
                "identical": {
                    "feedback": "Not quite: they use different data structures, so costs differ.",
                    "remediation": "The interface is the same, but the implementation determines performance.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "collections-identical",
                    "nextNodeId": "t6-lists",
                    "reexplainNodeId": "t6-lists-reexplain",
                },
            },
            "keywords": ["ArrayList", "LinkedList", "indexed access"],
            "choiceExplanations": {
                "index": "Correct: array indexing is O(1).",
                "frontinsert": "Not quite: shifting makes that expensive.",
                "identical": "Not quite: implementations differ.",
            },
        },
        {
            "id": "t6-lists-reexplain",
            "kind": "reexplain",
            "conceptId": "lists",
            "title": "Breaking it down: array versus links",
            "explanation": "`ArrayList` is an array: index arithmetic gives $O(1)$ access, but insert or remove shifts elements, $O(n)$. `LinkedList` is a chain: reaching index $i$ costs $O(n)$, but relinking at a known node is $O(1)$.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Complexity picture",
                    "content": "`ArrayList`: get $O(1)$, insert at front $O(n)$. `LinkedList`: get $O(n)$, insert at a known node $O(1)$.",
                },
            ],
            "example": "A queue with many removals at the head favours `LinkedList` (or better, `ArrayDeque`).",
            "question": {
                "prompt": "For many removals at the front of a long list, which is usually better?",
                "choices": [
                    {"id": "linked", "text": "`LinkedList`"},
                    {"id": "array", "text": "`ArrayList`"},
                ],
            },
            "outcomes": {
                "linked": {
                    "feedback": "Right: no shifting of the remaining elements.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-sets-maps",
                },
                "array": {
                    "feedback": "Careful: removing at the front shifts every remaining element.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "arraylist-better-everywhere",
                    "nextNodeId": "t6-sets-maps",
                },
            },
            "keywords": ["complexity", "ArrayList", "LinkedList"],
            "choiceExplanations": {
                "linked": "Correct: relinking beats shifting.",
                "array": "Not quite: front removal is the array's weak spot.",
            },
        },
        {
            "id": "t6-sets-maps",
            "conceptId": "sets-maps-hashing",
            "title": "Sets and maps use equality and hashing",
            "explanation": "`HashSet` and `HashMap` use hash codes to find candidates and `equals` to confirm. If two objects are equal they must have the same `hashCode`; overriding one without the other breaks lookups.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The contract",
                    "content": "$a.equals(b) \\Rightarrow a.hashCode() == b.hashCode()$. The reverse is not required: unequal objects may share a hash code.",
                },
                {
                    "kind": "notation",
                    "title": "Map basics",
                    "content": "```java\nMap<String, Integer> creditsByCourse = new HashMap<>();\ncreditsByCourse.put(\"CSC215\", 3);\nint credits = creditsByCourse.get(\"CSC215\");\n```\nUse `containsKey` or `getOrDefault` when a key may be absent.",
                },
            ],
            "example": "`creditsByCourse.get(\"XYZ\")` returns `null`, which unboxes badly into an `int`.",
            "question": {
                "prompt": "You override `equals` but not `hashCode`. What can go wrong in a `HashMap`?",
                "choices": [
                    {"id": "lookup", "text": "Equal keys may land in different buckets, so lookups miss"},
                    {"id": "nothing", "text": "Nothing: `equals` is enough"},
                    {"id": "compile", "text": "It does not compile"},
                ],
            },
            "outcomes": {
                "lookup": {
                    "feedback": "Right: the hash picks the bucket before `equals` is consulted.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-generics",
                },
                "nothing": {
                    "feedback": "Not quite: the map finds the bucket by hash first.",
                    "remediation": "Equal objects must share a hash code or they are never compared.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "equals-without-hashcode",
                    "nextNodeId": "t6-sets-maps",
                    "reexplainNodeId": "t6-sets-maps-reexplain",
                },
                "compile": {
                    "feedback": "Not quite: it compiles; the failure is silent at runtime.",
                    "remediation": "Nothing enforces the contract, which is why missed lookups are the symptom.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "override-pair-compile-error",
                    "nextNodeId": "t6-sets-maps",
                    "reexplainNodeId": "t6-sets-maps-reexplain",
                },
            },
            "keywords": ["HashSet", "HashMap", "equals", "hashCode", "containsKey"],
            "choiceExplanations": {
                "lookup": "Correct: hash mismatch breaks lookup.",
                "nothing": "Not quite: hashing happens first.",
                "compile": "Not quite: it compiles.",
            },
        },
        {
            "id": "t6-sets-maps-reexplain",
            "kind": "reexplain",
            "conceptId": "sets-maps-hashing",
            "title": "Breaking it down: hash first, then equals",
            "explanation": "A hash map computes the key's hash to pick a bucket, then scans that bucket with `equals`. Two equal keys with different hashes never meet in the same bucket.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The contract",
                    "content": "equals → same hashCode. Not the other way round.",
                },
            ],
            "example": "Two `Student` objects with the same ID are equal; if their hash codes differ, a `HashMap` treats them as different keys.",
            "question": {
                "prompt": "Two objects are `equals`. Their hash codes…",
                "choices": [
                    {"id": "same", "text": "must be the same"},
                    {"id": "any", "text": "may be anything"},
                ],
            },
            "outcomes": {
                "same": {
                    "feedback": "Right: that is the contract hashed collections rely on.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-generics",
                },
                "any": {
                    "feedback": "Careful: equal objects with different hashes break lookup.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "equals-without-hashcode",
                    "nextNodeId": "t6-generics",
                },
            },
            "keywords": ["equals", "hashCode"],
            "choiceExplanations": {
                "same": "Correct: equal → same hash.",
                "any": "Not quite: the contract forbids that.",
            },
        },
        {
            "id": "t6-generics",
            "conceptId": "generics",
            "title": "Generics make the element type explicit",
            "explanation": "`List<String>` declares what the collection stores. The compiler rejects an `Integer` and returns `String` without a cast: a runtime surprise becomes a compile-time check.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Type parameter",
                    "content": "```java\nList<String> names = new ArrayList<>();\nnames.add(\"Ada\");\nString first = names.get(0); // no cast\n```",
                },
                {
                    "kind": "why",
                    "title": "Reference types only",
                    "content": "Generic types work with reference types, not primitives: use wrappers such as `Integer` instead of `int`. Autoboxing converts between them in many contexts.",
                },
            ],
            "example": "`List<int>` is illegal; `List<Integer>` is correct.",
            "question": {
                "prompt": "Which declaration is legal?",
                "choices": [
                    {"id": "integer", "text": "`List<Integer> scores = new ArrayList<>();`"},
                    {"id": "int", "text": "`List<int> scores = new ArrayList<>();`"},
                    {"id": "mismatch", "text": "`List<String> scores = new ArrayList<Integer>();`"},
                ],
            },
            "outcomes": {
                "integer": {
                    "feedback": "Right: `Integer` is a reference type and fits the type parameter.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-iterate",
                },
                "int": {
                    "feedback": "Not quite: type parameters cannot be primitives.",
                    "remediation": "Use `Integer`; autoboxing converts `int` values as needed.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "generics-allow-primitives",
                    "nextNodeId": "t6-generics",
                    "reexplainNodeId": "t6-generics-reexplain",
                },
                "mismatch": {
                    "feedback": "Not quite: the two type arguments disagree.",
                    "remediation": "`new ArrayList<Integer>()` cannot be assigned to `List<String>`; the compiler checks both sides.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "generics-are-advisory",
                    "nextNodeId": "t6-generics",
                    "reexplainNodeId": "t6-generics-reexplain",
                },
            },
            "keywords": ["generics", "type parameter", "wrapper", "autoboxing"],
            "choiceExplanations": {
                "integer": "Correct: reference type.",
                "int": "Not quite: primitives are not allowed.",
                "mismatch": "Not quite: the type arguments conflict.",
            },
        },
        {
            "id": "t6-generics-reexplain",
            "kind": "reexplain",
            "conceptId": "generics",
            "title": "Breaking it down: one type, checked everywhere",
            "explanation": "The type parameter is fixed at the declaration and enforced on every `add` and `get`. Without it everything is `Object`, so you must cast and risk `ClassCastException`.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "With and without",
                    "content": "Raw `List`: add anything, get returns `Object`, cast required. `List<String>`: only `String` goes in, `String` comes out.",
                },
            ],
            "example": "```java\nList raw = new ArrayList();\nraw.add(42);\nString s = (String) raw.get(0); // ClassCastException at runtime\n```",
            "question": {
                "prompt": "What does `List<String>` reject at compile time?",
                "choices": [
                    {"id": "integer", "text": "`names.add(42);`"},
                    {"id": "string", "text": "`names.add(\"Ada\");`"},
                ],
            },
            "outcomes": {
                "integer": {
                    "feedback": "Right: `42` is an `Integer`, not a `String`.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t6-iterate",
                },
                "string": {
                    "feedback": "Careful: a `String` is exactly what the list accepts.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "generics-are-advisory",
                    "nextNodeId": "t6-iterate",
                },
            },
            "keywords": ["generics", "type safety"],
            "choiceExplanations": {
                "integer": "Correct: wrong element type.",
                "string": "Not quite: strings are allowed.",
            },
        },
        {
            "id": "t6-iterate",
            "conceptId": "iteration",
            "title": "Iterate safely",
            "explanation": "An enhanced for loop visits each element. To remove during traversal, use an `Iterator`: structurally modifying many standard collections inside an enhanced for triggers `ConcurrentModificationException`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Read and remove",
                    "content": "```java\nfor (String course : courses) {\n    System.out.println(course);\n}\nIterator<String> it = courses.iterator();\nwhile (it.hasNext()) {\n    if (it.next().equals(\"MTH201\")) it.remove();\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Why the exception",
                    "content": "The for-each hides an iterator; removing through the list instead of the iterator makes the iterator detect an unexpected change.",
                },
            ],
            "example": "`courses.remove(course)` inside the for-each may throw `ConcurrentModificationException`.",
            "question": {
                "prompt": "You must delete some courses while looping. Which approach is safe?",
                "choices": [
                    {"id": "iterator", "text": "Use an `Iterator` and call `it.remove()`"},
                    {"id": "foreach", "text": "Call `courses.remove(course)` inside the enhanced for loop"},
                    {"id": "catch", "text": "Catch and ignore `ConcurrentModificationException`"},
                ],
            },
            "outcomes": {
                "iterator": {
                    "feedback": "Right: the iterator stays consistent with the collection.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "foreach": {
                    "feedback": "Not quite: the hidden iterator detects the structural change.",
                    "remediation": "Remove through the iterator, or use `removeIf`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "remove-during-foreach-safe",
                    "nextNodeId": "t6-iterate",
                    "reexplainNodeId": "t6-iterate-reexplain",
                },
                "catch": {
                    "feedback": "Not quite: ignoring it leaves the traversal in an inconsistent state.",
                    "remediation": "The exception signals a real bug; change how you remove instead of hiding it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ignore-cme",
                    "nextNodeId": "t6-iterate",
                    "reexplainNodeId": "t6-iterate-reexplain",
                },
            },
            "keywords": ["for-each", "Iterator", "ConcurrentModificationException", "removeIf"],
            "choiceExplanations": {
                "iterator": "Correct: the iterator owns the removal.",
                "foreach": "Not quite: that is the unsafe pattern.",
                "catch": "Not quite: hiding the exception does not fix it.",
            },
        },
        {
            "id": "t6-iterate-reexplain",
            "kind": "reexplain",
            "conceptId": "iteration",
            "title": "Breaking it down: the loop owns an iterator",
            "explanation": "The enhanced for loop is shorthand over an `Iterator`. Structural changes made directly on the collection bump a modification counter, and the iterator checks it on the next step. `it.remove()` updates both consistently.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Who changes the list",
                    "content": "`list.remove` → the iterator sees the counter change → throws. `it.remove` → the iterator updates the counter → fine.",
                },
            ],
            "example": "For a `List`, `courses.removeIf(c -> c.startsWith(\"MTH\"))` is a safe one-liner.",
            "question": {
                "prompt": "Inside an enhanced for over `courses`, which line is risky?",
                "choices": [
                    {"id": "list", "text": "`courses.remove(c);`"},
                    {"id": "get", "text": "`courses.get(0);`"},
                ],
            },
            "outcomes": {
                "list": {
                    "feedback": "Right: that is the structural change the iterator detects.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "get": {
                    "feedback": "Careful: reading during traversal is fine.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "cme-on-read",
                    "nextNodeId": None,
                },
            },
            "keywords": ["iterator", "ConcurrentModificationException"],
            "choiceExplanations": {
                "list": "Correct: direct removal is unsafe.",
                "get": "Not quite: reads do not trigger the exception.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t6.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t6", **enc}, f, ensure_ascii=False)
    print("cos201-java-t6 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
