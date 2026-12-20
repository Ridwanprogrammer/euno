import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t1-identifiers",
    "foundation": {
        "title": "Foundation: a program names values and decides what runs next",
        "explanation": "A Java program stores values in variables, each with a declared type, and uses control flow to choose which instruction runs. Java is statically typed: the compiler checks those types before anything runs, which catches many mistakes early but cannot prove the program correct.",
        "sections": [
            {
                "kind": "formal",
                "title": "The three pieces",
                "content": "A **variable** names a value. A **type** says what kind of value it is and which operations are legal. **Control flow** (if, loops) decides what executes next.",
            },
            {
                "kind": "notation",
                "title": "Case matters",
                "content": "Java is case-sensitive: `score` and `Score` are different identifiers. `String` is a class (text), while `int`, `double`, `boolean` and `char` are primitive types.",
            },
        ],
        "keywords": ["variable", "type", "control flow", "static typing", "primitive"],
    },
    "nodes": [
        {
            "id": "t1-identifiers",
            "conceptId": "identifiers-keywords",
            "title": "Identifiers name things; keywords are reserved",
            "explanation": "An identifier may contain letters, digits, `_` and `$`, but cannot start with a digit. Keywords such as `class`, `int`, `if`, `return` and `new` cannot be used as names.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Rules and style",
                    "content": "Legal: `totalCredits`, `_count`, `$value`, `score2`. Illegal: `2fast` (starts with a digit), `class` (keyword), `total credits` (space).",
                },
                {
                    "kind": "why",
                    "title": "Names are documentation",
                    "content": "Prefer `totalCredits` to `x`: the compiler only cares about legality, but readers care about meaning.",
                },
            ],
            "example": "`int score2 = 10;` is legal; `int 2score = 10;` is a compile-time error.",
            "question": {
                "prompt": "Which of these is a valid Java identifier?",
                "choices": [
                    {"id": "valid", "text": "`totalCredits`"},
                    {"id": "digit", "text": "`2fast`"},
                    {"id": "keyword", "text": "`class`"},
                ],
            },
            "outcomes": {
                "valid": {
                    "feedback": "Right: letters only at the start, then letters or digits.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-primitives",
                },
                "digit": {
                    "feedback": "Not quite: an identifier cannot begin with a digit.",
                    "remediation": "Start with a letter, `_` or `$`; digits are allowed only after the first character.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "identifier-starts-with-digit",
                    "nextNodeId": "t1-identifiers",
                    "reexplainNodeId": "t1-identifiers-reexplain",
                },
                "keyword": {
                    "feedback": "Not quite: `class` is a reserved keyword.",
                    "remediation": "Keywords are part of the language and cannot be reused as names.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "keyword-as-identifier",
                    "nextNodeId": "t1-identifiers",
                    "reexplainNodeId": "t1-identifiers-reexplain",
                },
            },
            "keywords": ["identifier", "keyword", "case-sensitive"],
            "choiceExplanations": {
                "valid": "Correct: legal and readable.",
                "digit": "Not quite: cannot start with a digit.",
                "keyword": "Not quite: `class` is reserved.",
            },
        },
        {
            "id": "t1-identifiers-reexplain",
            "kind": "reexplain",
            "conceptId": "identifiers-keywords",
            "title": "Breaking it down: first character, then the rest",
            "explanation": "Check the first character first: it must be a letter, `_` or `$`. After that, letters, digits, `_` and `$` are allowed. Separately, check it is not a keyword.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two tests",
                    "content": "1. Is the first character legal? 2. Is the whole word a keyword? `2fast` fails test 1; `class` fails test 2.",
                },
            ],
            "example": "`fast2` passes both tests; `2fast` fails the first.",
            "question": {
                "prompt": "Which identifier is legal?",
                "choices": [
                    {"id": "legal", "text": "`_score2`"},
                    {"id": "illegal", "text": "`score-2`"},
                ],
            },
            "outcomes": {
                "legal": {
                    "feedback": "Right: starts with `_`, then letters and digits.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-primitives",
                },
                "illegal": {
                    "feedback": "Careful: `-` is not allowed in identifiers (it is the subtraction operator).",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "identifier-starts-with-digit",
                    "nextNodeId": "t1-primitives",
                },
            },
            "keywords": ["identifier"],
            "choiceExplanations": {
                "legal": "Correct: legal characters only.",
                "illegal": "Not quite: the hyphen is an operator.",
            },
        },
        {
            "id": "t1-primitives",
            "conceptId": "primitives-variables",
            "title": "Every variable has a declared type",
            "explanation": "Java has integer types (`byte`, `short`, `int`, `long`), floating-point types (`float`, `double`), `char` and `boolean`. `String` is a class, not a primitive.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Declaration and assignment",
                    "content": "`int credits = 18;` declares an `int` named `credits` and stores 18. `credits = credits + 1;` reads the old value, adds one, stores the result back.",
                },
                {
                    "kind": "why",
                    "title": "Quotes carry meaning",
                    "content": "`char grade = 'A';` uses single quotes for one character. `String name = \"Ada\";` uses double quotes for text. A type restricts which values a variable may hold.",
                },
            ],
            "example": "`double average = 4.25;` and `boolean passed = true;` are valid declarations of different types.",
            "question": {
                "prompt": "Which declaration correctly stores the text `Ada`?",
                "choices": [
                    {"id": "string", "text": "`String name = \"Ada\";`"},
                    {"id": "char", "text": "`char name = \"Ada\";`"},
                    {"id": "int", "text": "`int name = \"Ada\";`"},
                ],
            },
            "outcomes": {
                "string": {
                    "feedback": "Right: `String` holds text and double quotes make a string literal.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-expressions",
                },
                "char": {
                    "feedback": "Not quite: `char` holds exactly one character and uses single quotes.",
                    "remediation": "Use `String` for text and double quotes: `String name = \"Ada\";`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "char-holds-text",
                    "nextNodeId": "t1-primitives",
                    "reexplainNodeId": "t1-primitives-reexplain",
                },
                "int": {
                    "feedback": "Not quite: `int` holds integers, not text.",
                    "remediation": "The type must match the value: text needs `String`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "type-mismatch",
                    "nextNodeId": "t1-primitives",
                    "reexplainNodeId": "t1-primitives-reexplain",
                },
            },
            "keywords": ["int", "double", "boolean", "char", "String", "declaration"],
            "choiceExplanations": {
                "string": "Correct: right type, right quotes.",
                "char": "Not quite: `char` is one character in single quotes.",
                "int": "Not quite: an `int` cannot hold text.",
            },
        },
        {
            "id": "t1-primitives-reexplain",
            "kind": "reexplain",
            "conceptId": "primitives-variables",
            "title": "Breaking it down: match the value to the type",
            "explanation": "Decide what the value is first: a whole number, a decimal, a truth value, one character, or text. Then choose the type and the correct literal syntax.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Literal syntax",
                    "content": "Integers: `42`. Decimals: `3.14`. Booleans: `true`. One character: `'A'` (single quotes). Text: `\"Ada\"` (double quotes).",
                },
            ],
            "example": "`char letter = 'B';` versus `String word = \"B\";`: both hold B, but different types.",
            "question": {
                "prompt": "Which is valid for a single character?",
                "choices": [
                    {"id": "char", "text": "`char c = 'x';`"},
                    {"id": "string", "text": "`char c = \"x\";`"},
                ],
            },
            "outcomes": {
                "char": {
                    "feedback": "Right: single quotes for `char`.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-expressions",
                },
                "string": {
                    "feedback": "Careful: double quotes make a `String`, which does not fit in a `char`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "char-holds-text",
                    "nextNodeId": "t1-expressions",
                },
            },
            "keywords": ["char", "String", "literal"],
            "choiceExplanations": {
                "char": "Correct: single quotes.",
                "string": "Not quite: double quotes are for `String`.",
            },
        },
        {
            "id": "t1-expressions",
            "conceptId": "expressions-operators",
            "title": "Operators compute; integer division truncates",
            "explanation": "Arithmetic uses `+ - * / %`. If both operands are integers, division keeps only the integer part. Comparisons produce booleans, and `&&`/`||` short-circuit.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two common traps",
                    "content": "`7 / 2` is `3` (integer division), while `7.0 / 2` is `3.5`. For strings, `==` compares references; `.equals()` compares contents.",
                },
                {
                    "kind": "why",
                    "title": "Short-circuiting",
                    "content": "In `a != 0 && 10 / a > 1`, the second part is skipped when `a == 0`, avoiding division by zero.",
                },
            ],
            "example": "`int avg = 7 / 2;` stores 3, not 4 and not 3.5.",
            "question": {
                "prompt": "In Java, what is the value of `7 / 2`?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "threefive", "text": "3.5"},
                    {"id": "four", "text": "4"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": "Right: integer division truncates toward zero.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-if",
                },
                "threefive": {
                    "feedback": "Not quite: `7.0 / 2` is 3.5, but both operands here are `int`.",
                    "remediation": "Make at least one operand floating point to get a fractional result.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "int-division-fraction",
                    "nextNodeId": "t1-expressions",
                    "reexplainNodeId": "t1-expressions-reexplain",
                },
                "four": {
                    "feedback": "Not quite: integer division truncates, it does not round up.",
                    "remediation": "`7 / 2` keeps the integer part: 3.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "int-division-rounds",
                    "nextNodeId": "t1-expressions",
                    "reexplainNodeId": "t1-expressions-reexplain",
                },
            },
            "keywords": ["operator", "integer division", "remainder", "short-circuit", "equals"],
            "choiceExplanations": {
                "three": "Correct: 7/2 truncates to 3.",
                "threefive": "Not quite: 7.0/2 would be 3.5.",
                "four": "Not quite: it truncates, not rounds.",
            },
        },
        {
            "id": "t1-expressions-reexplain",
            "kind": "reexplain",
            "conceptId": "expressions-operators",
            "title": "Breaking it down: int divided by int is int",
            "explanation": "The result type of `/` depends on the operands. Two integers give an integer result with the fractional part discarded; if either operand is a `double`, the result is a `double`.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Change one operand",
                    "content": "`7 / 2` → 3. `7.0 / 2` → 3.5. `7 / 2.0` → 3.5.",
                },
            ],
            "example": "`int x = 9 / 4;` stores 2, while `double y = 9 / 4.0;` stores 2.25.",
            "question": {
                "prompt": "What is `9 / 4.0`?",
                "choices": [
                    {"id": "two", "text": "2"},
                    {"id": "twofive", "text": "2.25"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": "Careful: the operand 4.0 is a double, so the division is floating point.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "int-division-fraction",
                    "nextNodeId": "t1-if",
                },
                "twofive": {
                    "feedback": "Right: a double operand makes the result a double.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-if",
                },
            },
            "keywords": ["integer division", "double"],
            "choiceExplanations": {
                "two": "Not quite: one operand is a double.",
                "twofive": "Correct: 9/4.0 = 2.25.",
            },
        },
        {
            "id": "t1-if",
            "conceptId": "if-statements",
            "title": "A condition chooses a branch",
            "explanation": "An `if` statement runs its block when the condition is true, and `else` runs otherwise. The condition must be a boolean; use `else if` or `switch` for several exclusive cases.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Trace one value",
                    "content": "`if (score >= 50) { ... } else { ... }` with `score = 49` takes the `else` branch, because `49 >= 50` is false.",
                },
                {
                    "kind": "why",
                    "title": "Only one branch runs",
                    "content": "In an `if/else`, exactly one of the two blocks executes, never both.",
                },
            ],
            "example": "`score = 72` prints `Pass`; `score = 49` prints `Try again`.",
            "question": {
                "prompt": "With `score = 49`, which branch of `if (score >= 50) { Pass } else { Try again }` runs?",
                "choices": [
                    {"id": "else", "text": "The `else` branch"},
                    {"id": "if", "text": "The `if` branch"},
                    {"id": "both", "text": "Both branches"},
                ],
            },
            "outcomes": {
                "else": {
                    "feedback": "Right: 49 is not at least 50.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-loops",
                },
                "if": {
                    "feedback": "Not quite: 49 >= 50 is false.",
                    "remediation": "Evaluate the condition first, then choose exactly one branch.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "if-condition-evaluated-wrong",
                    "nextNodeId": "t1-if",
                    "reexplainNodeId": "t1-if-reexplain",
                },
                "both": {
                    "feedback": "Not quite: if/else runs exactly one block.",
                    "remediation": "The branches are alternatives: if the condition is false, only `else` runs.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "both-branches-run",
                    "nextNodeId": "t1-if",
                    "reexplainNodeId": "t1-if-reexplain",
                },
            },
            "keywords": ["if", "else", "condition", "boolean"],
            "choiceExplanations": {
                "else": "Correct: the condition is false.",
                "if": "Not quite: 49 is less than 50.",
                "both": "Not quite: only one branch runs.",
            },
        },
        {
            "id": "t1-if-reexplain",
            "kind": "reexplain",
            "conceptId": "if-statements",
            "title": "Breaking it down: evaluate the condition to true or false",
            "explanation": "Replace the variables with their values and compute the boolean. Then follow the matching arrow: true goes into the `if` block, false into `else`.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One comparison",
                    "content": "`score = 49`: `49 >= 50` is false → `else`.",
                },
            ],
            "example": "`score = 50`: `50 >= 50` is true → `if`.",
            "question": {
                "prompt": "With `score = 50`, which branch runs?",
                "choices": [
                    {"id": "if", "text": "The `if` branch"},
                    {"id": "else", "text": "The `else` branch"},
                ],
            },
            "outcomes": {
                "if": {
                    "feedback": "Right: `>=` includes equality.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t1-loops",
                },
                "else": {
                    "feedback": "Careful: `>=` means greater than or equal, so 50 passes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "if-condition-evaluated-wrong",
                    "nextNodeId": "t1-loops",
                },
            },
            "keywords": ["if", "comparison"],
            "choiceExplanations": {
                "if": "Correct: 50 >= 50.",
                "else": "Not quite: equality satisfies >=.",
            },
        },
        {
            "id": "t1-loops",
            "conceptId": "loops",
            "title": "Loops repeat until a condition changes",
            "explanation": "A `while` loop repeats while its condition is true; a `for` loop puts initialization, condition and update together. The update must move the state toward making the condition false, or the loop never ends.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Trace the sum",
                    "content": "```java\nint sum = 0;\nfor (int i = 1; i <= 5; i++) { sum += i; }\n```\ni takes 1,2,3,4,5 and sum becomes 1+2+3+4+5 = 15; at i = 6 the condition fails.",
                },
            ],
            "example": "The same total with a while loop: `int i = 1; while (i <= 5) { sum += i; i++; }`.",
            "question": {
                "prompt": "After `for (int i = 1; i <= 5; i++) sum += i;` (starting from `sum = 0`), what is `sum`?",
                "choices": [
                    {"id": "fifteen", "text": "15"},
                    {"id": "ten", "text": "10"},
                    {"id": "twentyone", "text": "21"},
                ],
            },
            "outcomes": {
                "fifteen": {
                    "feedback": "Right: 1+2+3+4+5 = 15.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "ten": {
                    "feedback": "Not quite: that is 1+2+3+4, stopping one iteration early.",
                    "remediation": "The condition `i <= 5` includes 5, so the loop body runs for i = 5 too.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "loop-off-by-one",
                    "nextNodeId": "t1-loops",
                    "reexplainNodeId": "t1-loops-reexplain",
                },
                "twentyone": {
                    "feedback": "Not quite: that is 1+…+6, one iteration too many.",
                    "remediation": "The loop stops when i becomes 6 because `6 <= 5` is false; the body does not run then.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "loop-off-by-one",
                    "nextNodeId": "t1-loops",
                    "reexplainNodeId": "t1-loops-reexplain",
                },
            },
            "keywords": ["for", "while", "iteration", "loop condition"],
            "choiceExplanations": {
                "fifteen": "Correct: 1+2+3+4+5.",
                "ten": "Not quite: i = 5 is included.",
                "twentyone": "Not quite: i = 6 is excluded.",
            },
        },
        {
            "id": "t1-loops-reexplain",
            "kind": "reexplain",
            "conceptId": "loops",
            "title": "Breaking it down: write the iteration table",
            "explanation": "List i and sum for each pass. The condition is checked before each pass; the update happens after the body.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Rows of the trace",
                    "content": "i=1 sum=1; i=2 sum=3; i=3 sum=6; i=4 sum=10; i=5 sum=15; i=6 → stop.",
                },
            ],
            "example": "For `i <= 3`, the sum 1+2+3 = 6.",
            "question": {
                "prompt": "For `sum = 0; for (int i = 1; i <= 3; i++) sum += i;`, what is `sum`?",
                "choices": [
                    {"id": "six", "text": "6"},
                    {"id": "three", "text": "3"},
                ],
            },
            "outcomes": {
                "six": {
                    "feedback": "Right: 1+2+3 = 6.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "three": {
                    "feedback": "Careful: the body runs three times and sum accumulates, not just the last i.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "loop-off-by-one",
                    "nextNodeId": None,
                },
            },
            "keywords": ["loop trace"],
            "choiceExplanations": {
                "six": "Correct: 1+2+3.",
                "three": "Not quite: sum is cumulative.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t1.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t1", **enc}, f, ensure_ascii=False)
    print("cos201-java-t1 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
