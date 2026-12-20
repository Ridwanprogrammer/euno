import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t14-declare",
    "foundation": {
        "title": "Foundation: one variable names a whole block of elements",
        "explanation": "An array is a contiguous collection of variables of the same type, referenced through one variable. The element type is the base type. The size is fixed at creation, indices run from 0 to length - 1, and every array object has a public field `length`.",
        "sections": [
            {
                "kind": "formal",
                "title": "Create and index",
                "content": "`int[] grades = new int[10];` creates 10 `int` cells indexed 0 to 9, and `grades.length` is 10.",
            },
            {
                "kind": "why",
                "title": "Why arrays",
                "content": "Thirty grades in thirty variables means thirty declarations and no loop. One array plus a loop handles any size.",
            },
        ],
        "keywords": ["array", "base type", "index", "length", "reference"],
    },
    "nodes": [
        {
            "id": "t14-declare",
            "conceptId": "array-basics",
            "title": "An array of size n has indices 0 through n - 1",
            "explanation": "`new int[10]` allocates 10 cells. The first index is 0, so the last valid index is 9. `grades[10]` compiles because the compiler cannot prove the index, but it fails at run time with `ArrayIndexOutOfBoundsException`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The off-by-one",
                    "content": "For `int[] a = new int[n]`: valid indices are `0 ... n - 1`, and `a.length` is `n`.",
                },
                {
                    "kind": "why",
                    "title": "Run time, not compile time",
                    "content": "The index is an `int` expression; only at run time does the JVM check it against the array's length.",
                },
            ],
            "example": "`int[] grades = new int[10]; grades[9] = 100;` is fine, but `grades[10] = 100;` throws.",
            "question": {
                "prompt": "Which statement about `int[] grades = new int[10];` is true?",
                "choices": [
                    {"id": "right", "text": "`grades.length` is 10 and the last index is 9"},
                    {"id": "offbyone", "text": "`grades.length` is 10 and the last index is 10"},
                    {"id": "len", "text": "`grades.length` is 9 and the last index is 9"},
                ],
            },
            "outcomes": {
                "right": {
                    "feedback": "Right: length counts cells, the last label is one less.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-loop",
                },
                "offbyone": {
                    "feedback": "Not quite: indices start at 0, so 10 is one past the end.",
                    "remediation": "Size 10 means indices 0 to 9; `grades[10]` throws ArrayIndexOutOfBoundsException.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "index-equals-length",
                    "nextNodeId": "t14-declare",
                    "reexplainNodeId": "t14-declare-reexplain",
                },
                "len": {
                    "feedback": "Not quite: length counts the cells, it is not the last index.",
                    "remediation": "10 cells are labelled 0 to 9, so length is 10.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "length-is-last-index",
                    "nextNodeId": "t14-declare",
                    "reexplainNodeId": "t14-declare-reexplain",
                },
            },
            "keywords": ["index", "length", "ArrayIndexOutOfBoundsException"],
            "choiceExplanations": {
                "right": "Correct: 10 cells, last index 9.",
                "offbyone": "Not quite: index 10 does not exist.",
                "len": "Not quite: length is the count, not the last label.",
            },
        },
        {
            "id": "t14-declare-reexplain",
            "kind": "reexplain",
            "conceptId": "array-basics",
            "title": "Breaking it down: length counts cells, index labels them",
            "explanation": "length is a count (10); indices are labels (0 to 9). The difference between the count and the last label is exactly 1.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count vs label",
                    "content": "Three cells are labelled 0, 1, 2: length 3, last index 2.",
                },
            ],
            "example": "An array of length 7 has indices 0 to 6.",
            "question": {
                "prompt": "For an array of length 7, what is the last index?",
                "choices": [
                    {"id": "six", "text": "6"},
                    {"id": "seven", "text": "7"},
                ],
            },
            "outcomes": {
                "six": {
                    "feedback": "Right: length - 1.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-loop",
                },
                "seven": {
                    "feedback": "Not quite: 7 would be the length.",
                    "remediation": "Seven cells are labelled 0 to 6: last index = length - 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "index-equals-length",
                    "nextNodeId": "t14-loop",
                },
            },
            "keywords": ["length", "last index"],
            "choiceExplanations": {
                "six": "Correct: 7 - 1.",
                "seven": "Not quite: that is the length.",
            },
        },
        {
            "id": "t14-loop",
            "conceptId": "array-traversal",
            "title": "Loop with i < a.length, never i <= a.length",
            "explanation": "The loop variable visits every valid index when the condition is `i < a.length`. With `i <= a.length` the final pass uses index `a.length`, which does not exist.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The safe traversal",
                    "content": "```java\nfor (int i = 0; i < grades.length; i++)\n    grades[i] = 2 * i;\n```",
                },
                {
                    "kind": "why",
                    "title": "Use length, not a literal",
                    "content": "`grades.length` stays correct if the array size changes; a hard-coded 10 silently breaks.",
                },
            ],
            "example": "`for (int i = 0; i <= grades.length; i++)` throws on the pass where i = 10.",
            "question": {
                "prompt": "What happens with `for (int i = 0; i <= grades.length; i++) grades[i] = 0;` on a 10-element array?",
                "choices": [
                    {"id": "oob", "text": "It throws ArrayIndexOutOfBoundsException when i reaches 10"},
                    {"id": "ok", "text": "It fills all ten elements correctly"},
                    {"id": "skip", "text": "It skips the last element"},
                ],
            },
            "outcomes": {
                "oob": {
                    "feedback": "Right: the pass i == 10 accesses grades[10], which does not exist.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-initializer",
                },
                "ok": {
                    "feedback": "Not quite: the final pass is out of bounds.",
                    "remediation": "Use `i < grades.length` so the last pass uses index 9.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "loop-le-instead-of-lt",
                    "nextNodeId": "t14-loop",
                    "reexplainNodeId": "t14-loop-reexplain",
                },
                "skip": {
                    "feedback": "Not quite: `<=` runs one pass too many, it does not skip anything.",
                    "remediation": "The extra pass is the problem: index 10 is out of bounds.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "loop-le-instead-of-lt",
                    "nextNodeId": "t14-loop",
                    "reexplainNodeId": "t14-loop-reexplain",
                },
            },
            "keywords": ["for loop", "traversal", "length"],
            "choiceExplanations": {
                "oob": "Correct: one pass too many.",
                "ok": "Not quite: i = 10 is invalid.",
                "skip": "Not quite: it overruns instead.",
            },
        },
        {
            "id": "t14-loop-reexplain",
            "kind": "reexplain",
            "conceptId": "array-traversal",
            "title": "Breaking it down: the condition is checked before the body",
            "explanation": "At i = 10 the test `10 < 10` is false, so the body never runs with `i < length`. With `<=`, `10 <= 10` is true and the body runs with an invalid index.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Check, then run",
                    "content": "i = 9: 9 < 10 true, body runs. i = 10: 10 < 10 false, loop ends.",
                },
            ],
            "example": "The last body execution with `i < 10` uses i = 9.",
            "question": {
                "prompt": "With `i < a.length` and a.length = 10, what is the last i that runs the body?",
                "choices": [
                    {"id": "nine", "text": "9"},
                    {"id": "ten", "text": "10"},
                ],
            },
            "outcomes": {
                "nine": {
                    "feedback": "Right: 9 < 10 passes, 10 < 10 fails.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-initializer",
                },
                "ten": {
                    "feedback": "Not quite: 10 < 10 is false.",
                    "remediation": "The condition is tested before each pass; the last true test is 9 < 10.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "loop-le-instead-of-lt",
                    "nextNodeId": "t14-initializer",
                },
            },
            "keywords": ["loop condition"],
            "choiceExplanations": {
                "nine": "Correct: last valid index.",
                "ten": "Not quite: it fails the test.",
            },
        },
        {
            "id": "t14-initializer",
            "conceptId": "array-initializer",
            "title": "An initializer list computes the length",
            "explanation": "`int[] prime = {2, 3, 5, 7};` creates and fills the array without `new`. The compiler counts the elements: length 4, last index 3.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two forms",
                    "content": "`int[] a = new int[4];` (empty, then fill) versus `int[] a = {2, 3, 5, 7};` (filled at creation).",
                },
                {
                    "kind": "notation",
                    "title": "Objects too",
                    "content": "`String[] names = {\"Ada\", \"Alan\"};` works the same way.",
                },
            ],
            "example": "`char[] letterGrade = {'A', 'B', 'C', 'D', 'F'};` has length 5.",
            "question": {
                "prompt": "What is `prime.length` for `int[] prime = {2, 3, 5, 7};`?",
                "choices": [
                    {"id": "four", "text": "4"},
                    {"id": "three", "text": "3"},
                    {"id": "seven", "text": "7"},
                ],
            },
            "outcomes": {
                "four": {
                    "feedback": "Right: four elements were listed.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-params",
                },
                "three": {
                    "feedback": "Not quite: 3 is the last index; length counts elements.",
                    "remediation": "Four elements are listed, so length is 4.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "length-is-last-index",
                    "nextNodeId": "t14-initializer",
                    "reexplainNodeId": "t14-initializer-reexplain",
                },
                "seven": {
                    "feedback": "Not quite: 7 is a value stored in the array, not its size.",
                    "remediation": "Count the elements, not the values: {2, 3, 5, 7} has 4.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "value-as-length",
                    "nextNodeId": "t14-initializer",
                    "reexplainNodeId": "t14-initializer-reexplain",
                },
            },
            "keywords": ["initializer list", "array creation"],
            "choiceExplanations": {
                "four": "Correct: 4 elements.",
                "three": "Not quite: that is the last index.",
                "seven": "Not quite: that is an element value.",
            },
        },
        {
            "id": "t14-initializer-reexplain",
            "kind": "reexplain",
            "conceptId": "array-initializer",
            "title": "Breaking it down: count the commas plus one",
            "explanation": "Each element is separated by a comma; with k elements there are k - 1 commas. The last index is one less than the count.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count, then subtract",
                    "content": "`{10, 20, 30}`: 3 elements, indices 0, 1, 2.",
                },
            ],
            "example": "Two commas means three elements.",
            "question": {
                "prompt": "For `int[] b = {10, 20, 30};`, what are `b.length` and the last index?",
                "choices": [
                    {"id": "right", "text": "3 and 2"},
                    {"id": "wrong", "text": "2 and 3"},
                ],
            },
            "outcomes": {
                "right": {
                    "feedback": "Right: three elements, last index 2.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-params",
                },
                "wrong": {
                    "feedback": "Not quite: you swapped the count and the last label.",
                    "remediation": "Length 3 means indices 0, 1, 2.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "length-is-last-index",
                    "nextNodeId": "t14-params",
                },
            },
            "keywords": ["length", "last index"],
            "choiceExplanations": {
                "right": "Correct: 3 elements, last index 2.",
                "wrong": "Not quite: reversed.",
            },
        },
        {
            "id": "t14-params",
            "conceptId": "array-parameters",
            "title": "Passing an array copies the reference, not the elements",
            "explanation": "Java passes the array reference by value. The method receives a copy of the reference, but it points to the same array object, so element updates are visible to the caller. Reassigning the parameter itself is not.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Element versus parameter",
                    "content": "```java\nstatic void doubleArray(int[] a) {\n    for (int i = 0; i < a.length; i++)\n        a[i] = a[i] * 2;   // caller sees this\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Reassignment is local",
                    "content": "`a = new int[5];` inside the method only changes the local copy of the reference; the caller's variable still points to the old array.",
                },
            ],
            "example": "After `doubleArray(grades)`, `grades[0]` is doubled.",
            "question": {
                "prompt": "What does `doubleArray(grades)` change in the caller?",
                "choices": [
                    {"id": "elements", "text": "The elements of grades, because both references point to the same array"},
                    {"id": "none", "text": "Nothing, because Java copies the array"},
                    {"id": "var", "text": "Only the caller's variable, which is reassigned"},
                ],
            },
            "outcomes": {
                "elements": {
                    "feedback": "Right: one array object, two references to it.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-vector",
                },
                "none": {
                    "feedback": "Not quite: the reference is copied, but the array object is shared.",
                    "remediation": "Draw two arrows to one object: writes through either arrow change the same cells.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "array-passed-by-copy",
                    "nextNodeId": "t14-params",
                    "reexplainNodeId": "t14-params-reexplain",
                },
                "var": {
                    "feedback": "Not quite: the parameter is the copy that gets reassigned, not the caller's variable.",
                    "remediation": "`a = new int[...]` inside the method does not touch the caller's reference.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "reassign-parameter-affects-caller",
                    "nextNodeId": "t14-params",
                    "reexplainNodeId": "t14-params-reexplain",
                },
            },
            "keywords": ["pass by value", "reference", "array parameter"],
            "choiceExplanations": {
                "elements": "Correct: shared array object.",
                "none": "Not quite: only the reference is copied.",
                "var": "Not quite: reassignment stays local.",
            },
        },
        {
            "id": "t14-params-reexplain",
            "kind": "reexplain",
            "conceptId": "array-parameters",
            "title": "Breaking it down: two references, one object",
            "explanation": "A variable holds a reference (an address). Passing copies the address. Both addresses lead to the same cells, but assigning a new address to the parameter only repoints one copy.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Address in, address out",
                    "content": "`a[i] = 99` follows the address and writes the cell; `a = new int[3]` changes only which address `a` holds.",
                },
            ],
            "example": "After the method, the caller's reference is unchanged but its cells may differ.",
            "question": {
                "prompt": "Inside a method, `a[0] = 99;` runs. Does the caller see it?",
                "choices": [
                    {"id": "yes", "text": "Yes: the element is changed through the shared reference"},
                    {"id": "no", "text": "No: the method got a copy of the array"},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": "Right: same object, so same cells.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t14-vector",
                },
                "no": {
                    "feedback": "Not quite: only the reference was copied, not the array.",
                    "remediation": "The copy points to the same object, so element writes are visible.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "array-passed-by-copy",
                    "nextNodeId": "t14-vector",
                },
            },
            "keywords": ["reference", "shared object"],
            "choiceExplanations": {
                "yes": "Correct: shared cells.",
                "no": "Not quite: references are copied, objects are not.",
            },
        },
        {
            "id": "t14-vector",
            "conceptId": "vector-dynamic",
            "title": "Vector: size is stored elements, capacity is allocated cells",
            "explanation": "A plain array cannot grow. `java.util.Vector` can: `size()` counts stored elements, `capacity()` counts allocated cells. When full, it grows (usually doubling), so capacity can exceed size.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Array vs Vector",
                    "content": "access `b[i]` vs `v.get(i)`; update `b[i] = x` vs `v.set(i, x)`; size `b.length` vs `v.size()`; capacity fixed vs `v.capacity()`.",
                },
                {
                    "kind": "why",
                    "title": "Wrapping",
                    "content": "Vector's base type is `Object`, so primitives must be wrapped (`Integer`, `Double`) and cast back out.",
                },
            ],
            "example": "```java\nVector v = new Vector(4);\nv.add(new Integer(0)); v.add(new Integer(1)); v.add(new Integer(2));\n// size() = 3, capacity() = 4\n```",
            "question": {
                "prompt": "After adding 3 elements to `new Vector(4)`, what are `size()` and `capacity()`?",
                "choices": [
                    {"id": "right", "text": "size 3, capacity 4"},
                    {"id": "swap", "text": "size 4, capacity 3"},
                    {"id": "same", "text": "size 3, capacity 3"},
                ],
            },
            "outcomes": {
                "right": {
                    "feedback": "Right: three stored in four allocated.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "swap": {
                    "feedback": "Not quite: capacity is the allocation and does not shrink when elements are added.",
                    "remediation": "Elements fill cells: 3 stored in 4 allocated.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "size-capacity-confused",
                    "nextNodeId": "t14-vector",
                    "reexplainNodeId": "t14-vector-reexplain",
                },
                "same": {
                    "feedback": "Not quite: capacity starts at 4 and only grows when full.",
                    "remediation": "Capacity changes on growth, not on each add.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "size-capacity-confused",
                    "nextNodeId": "t14-vector",
                    "reexplainNodeId": "t14-vector-reexplain",
                },
            },
            "keywords": ["Vector", "size", "capacity", "ArrayList"],
            "choiceExplanations": {
                "right": "Correct: 3 used, 4 allocated.",
                "swap": "Not quite: swapped.",
                "same": "Not quite: capacity stays 4.",
            },
        },
        {
            "id": "t14-vector-reexplain",
            "kind": "reexplain",
            "conceptId": "vector-dynamic",
            "title": "Breaking it down: seats versus passengers",
            "explanation": "Capacity is how many seats the vector has; size is how many are occupied. Adding a passenger does not add a seat until the bus is full.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Growth",
                    "content": "When size would exceed capacity, the vector allocates more cells (often double) and copies the elements.",
                },
            ],
            "example": "Capacity 8, size 5: three seats free.",
            "question": {
                "prompt": "A Vector has capacity 8 and holds 5 elements. How many more can it hold before growing?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "five", "text": "5"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": "Right: 8 - 5 = 3.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "five": {
                    "feedback": "Not quite: that is the current size, not the free space.",
                    "remediation": "Free space is capacity - size = 8 - 5 = 3.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "size-capacity-confused",
                    "nextNodeId": None,
                },
            },
            "keywords": ["size", "capacity"],
            "choiceExplanations": {
                "three": "Correct: free = capacity - size.",
                "five": "Not quite: that is size.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t14.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t14", **enc}, f, ensure_ascii=False)
    print("cos201-java-t14 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
