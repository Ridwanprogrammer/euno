import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t11-string-index",
    "foundation": {
        "title": "Foundation: text is an object with positions",
        "explanation": "A `String` is a sequence of characters, and it is an object of Java's built-in `String` class, indexed from 0. Methods read and transform it, `+` concatenates it, `==` compares references while `equals` compares contents, and strings are immutable. Console input arrives as text, so numbers must be parsed.",
        "sections": [
            {
                "kind": "formal",
                "title": "A string is an object",
                "content": "`\"A\"` is a `String`; `'A'` is a `char`. `String s = \"text\";` needs no `new`, but `String s = new String(\"text\");` is also legal.",
            },
            {
                "kind": "notation",
                "title": "Index from 0",
                "content": "For `\"Salaam\"`: S=0, a=1, l=2, a=3, a=4, m=5. The last index is `length() - 1`.",
            },
        ],
        "keywords": ["String", "charAt", "length", "substring", "concatenation", "equals", "immutable", "parseInt", "BufferedReader"],
    },
    "nodes": [
        {
            "id": "t11-string-index",
            "conceptId": "string-indexing",
            "title": "Index from 0: charAt, length, substring",
            "explanation": "A `String` is a sequence of characters indexed from 0. `charAt(i)` returns the character at i; `length()` returns the count. `substring(start)` runs to the end; `substring(start, end)` runs from start up to but not including end.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The methods",
                    "content": "`char charAt(int index)`, `int length()`, `substring(int start)`, `substring(int start, int end)` (end exclusive).",
                },
                {
                    "kind": "why",
                    "title": "Mind the last index",
                    "content": "Valid indices are 0 through `length() - 1`; `charAt(length())` throws an exception.",
                },
            ],
            "example": "For `\"Salaam Shabaab\"`: `charAt(5)` is `'m'`, `length()` is 14, `substring(7)` is `\"Shabaab\"`, `substring(0, 6)` is `\"Salaam\"`.",
            "question": {
                "prompt": "What is `\"Salaam Shabaab\".substring(0, 6)`?",
                "choices": [
                    {"id": "salaam", "text": "`\"Salaam\"`"},
                    {"id": "salaamspace", "text": "`\"Salaam \"` (with the space)"},
                    {"id": "alaam", "text": "`\"alaam\"`"},
                ],
            },
            "outcomes": {
                "salaam": {
                    "feedback": "Right: indices 0-5 are kept; 6 is excluded.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-concat",
                },
                "salaamspace": {
                    "feedback": "Not quite: that would include index 6, the space.",
                    "remediation": "The end index is exclusive: `substring(0, 6)` keeps 0 through 5.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "substring-end-inclusive",
                    "nextNodeId": "t11-string-index",
                    "reexplainNodeId": "t11-string-index-reexplain",
                },
                "alaam": {
                    "feedback": "Not quite: the start index is inclusive, so index 0 (`S`) is kept.",
                    "remediation": "`substring(start, end)` keeps start but not end.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "substring-start-exclusive",
                    "nextNodeId": "t11-string-index",
                    "reexplainNodeId": "t11-string-index-reexplain",
                },
            },
            "keywords": ["charAt", "length", "substring", "index"],
            "choiceExplanations": {
                "salaam": "Correct: six characters, 0-5.",
                "salaamspace": "Not quite: end is exclusive.",
                "alaam": "Not quite: start is inclusive.",
            },
        },
        {
            "id": "t11-string-index-reexplain",
            "kind": "reexplain",
            "conceptId": "string-indexing",
            "title": "Breaking it down: count positions, end is a fence post",
            "explanation": "Write the indices under the characters. `substring(start, end)` keeps indices start, start+1, ..., end-1: exactly end - start characters.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count characters",
                    "content": "`substring(0, 6)` has 6 - 0 = 6 characters: indices 0, 1, 2, 3, 4, 5.",
                },
            ],
            "example": "`\"ABCDE\"`: A=0 B=1 C=2 D=3 E=4. `substring(1, 3)` keeps B and C.",
            "question": {
                "prompt": "What is `\"ABCDE\".substring(1, 3)`?",
                "choices": [
                    {"id": "bc", "text": "`\"BC\"`"},
                    {"id": "bcd", "text": "`\"BCD\"`"},
                ],
            },
            "outcomes": {
                "bc": {
                    "feedback": "Right: indices 1 and 2.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-concat",
                },
                "bcd": {
                    "feedback": "Not quite: index 3 is excluded.",
                    "remediation": "Stop one position before the end index.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "substring-end-inclusive",
                    "nextNodeId": "t11-concat",
                },
            },
            "keywords": ["substring", "index"],
            "choiceExplanations": {
                "bc": "Correct: 3 - 1 = 2 characters.",
                "bcd": "Not quite: that includes index 3.",
            },
        },
        {
            "id": "t11-concat",
            "conceptId": "concatenation",
            "title": "Concatenation converts, left to right",
            "explanation": "`+` joins strings. If one operand is a string, the other is converted automatically: `\"ICS\" + 102` is `\"ICS102\"`. Because `+` is evaluated left to right, `\"Sum = \" + 5 + 6` prints `Sum = 56`, not `Sum = 11`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The trap",
                    "content": """```java
System.out.println("Sum = " + 5 + 6);   // Sum = 56  (left to right)
System.out.println("Sum = " + (5 + 6)); // Sum = 11
```""",
                },
                {
                    "kind": "why",
                    "title": "Once it is a string, it stays a string",
                    "content": "`\"Sum = \" + 5` is already text, so the next `+ 6` appends.",
                },
            ],
            "example": "`\"ICS\" + 102` is `\"ICS102\"`: the int is converted to text.",
            "question": {
                "prompt": "What does `System.out.println(\"Sum = \" + 5 + 6);` print?",
                "choices": [
                    {"id": "fiftysix", "text": "`Sum = 56`"},
                    {"id": "eleven", "text": "`Sum = 11`"},
                ],
            },
            "outcomes": {
                "fiftysix": {
                    "feedback": "Right: left to right, the ints are appended as text.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-compare",
                },
                "eleven": {
                    "feedback": "Not quite: 5 + 6 would be 11 only if they were added before touching the string.",
                    "remediation": "Use parentheses: `\"Sum = \" + (5 + 6)`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "concat-then-add",
                    "nextNodeId": "t11-concat",
                    "reexplainNodeId": "t11-concat-reexplain",
                },
            },
            "keywords": ["concatenation", "left to right", "parentheses"],
            "choiceExplanations": {
                "fiftysix": "Correct: append 5 then 6.",
                "eleven": "Not quite: addition never happens first.",
            },
        },
        {
            "id": "t11-concat-reexplain",
            "kind": "reexplain",
            "conceptId": "concatenation",
            "title": "Breaking it down: when does it become text?",
            "explanation": "Evaluate left to right. `\"Sum = \" + 5` is already a string; the next `+ 6` appends the character 6. Parentheses force the numeric addition first.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Grouping matters",
                    "content": "`a + b + c` groups as `(a + b) + c`. Make the numeric part a group of its own.",
                },
            ],
            "example": "`\"Total: \" + (2 + 3)` gives `Total: 5`; without parentheses, `Total: 23`.",
            "question": {
                "prompt": "Which expression prints `Sum = 11`?",
                "choices": [
                    {"id": "parens", "text": "`\"Sum = \" + (5 + 6)`"},
                    {"id": "plain", "text": "`\"Sum = \" + 5 + 6`"},
                ],
            },
            "outcomes": {
                "parens": {
                    "feedback": "Right: the parentheses add first.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-compare",
                },
                "plain": {
                    "feedback": "Not quite: that prints `Sum = 56`.",
                    "remediation": "Group the numeric part: `(5 + 6)`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "concat-then-add",
                    "nextNodeId": "t11-compare",
                },
            },
            "keywords": ["concatenation", "precedence"],
            "choiceExplanations": {
                "parens": "Correct: addition first.",
                "plain": "Not quite: that is the trap.",
            },
        },
        {
            "id": "t11-compare",
            "conceptId": "string-comparison",
            "title": "== compares references; equals compares contents",
            "explanation": "For strings, `==` compares object references, not contents. Use `equals` (case-sensitive), `equalsIgnoreCase`, or `compareTo` (negative, zero or positive in Unicode order).",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The methods",
                    "content": "`equals(s)`: same characters, case-sensitive. `equalsIgnoreCase(s)`: ignores case. `compareTo(s)`: negative/zero/positive for less/equal/greater.",
                },
                {
                    "kind": "why",
                    "title": "Why == lies",
                    "content": "Two strings with the same text can be different objects, so their references differ.",
                },
            ],
            "example": "`\"Salaam\".equals(\"SALAAM\")` is false; `equalsIgnoreCase` is true.",
            "question": {
                "prompt": "`String a = new String(\"x\"); String b = new String(\"x\");` What is `a == b`?",
                "choices": [
                    {"id": "false", "text": "`false`"},
                    {"id": "true", "text": "`true`"},
                ],
            },
            "outcomes": {
                "false": {
                    "feedback": "Right: they are different objects with equal contents.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-immutable",
                },
                "true": {
                    "feedback": "Not quite: `==` compares references, and `new` makes two objects.",
                    "remediation": "Use `equals` for contents: `a.equals(b)` is true.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "string-eq-content",
                    "nextNodeId": "t11-compare",
                    "reexplainNodeId": "t11-compare-reexplain",
                },
            },
            "keywords": ["equals", "==", "compareTo", "equalsIgnoreCase"],
            "choiceExplanations": {
                "false": "Correct: different references.",
                "true": "Not quite: contents are equal, references are not.",
            },
        },
        {
            "id": "t11-compare-reexplain",
            "kind": "reexplain",
            "conceptId": "string-comparison",
            "title": "Breaking it down: what do == and equals each compare?",
            "explanation": "`==` asks: same object? `equals` asks: same contents? Two `new String(\"x\")` objects are different objects with equal contents.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two questions",
                    "content": "Identity: `a == b`. Equality of contents: `a.equals(b)`.",
                },
            ],
            "example": "`a` and `b` above: `a == b` false, `a.equals(b)` true.",
            "question": {
                "prompt": "For `a` and `b` above, what is `a.equals(b)`?",
                "choices": [
                    {"id": "true", "text": "`true`"},
                    {"id": "false", "text": "`false`"},
                ],
            },
            "outcomes": {
                "true": {
                    "feedback": "Right: both hold the characters x.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-immutable",
                },
                "false": {
                    "feedback": "Not quite: `equals` compares contents, which are the same.",
                    "remediation": "`equals` is the content test; `==` is the reference test.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "equals-is-reference",
                    "nextNodeId": "t11-immutable",
                },
            },
            "keywords": ["equals", "=="],
            "choiceExplanations": {
                "true": "Correct: same characters.",
                "false": "Not quite: that is what == gives.",
            },
        },
        {
            "id": "t11-immutable",
            "conceptId": "immutability",
            "title": "Strings are immutable; methods return new strings",
            "explanation": "Once created, a string's content cannot change. Methods that look like they modify it actually create and return a new one; the old one becomes garbage. `toUpperCase`, `trim`, `substring` and `replace` all return new strings. `indexOf` returns the first position or -1; `lastIndexOf` returns the last.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Assign the result",
                    "content": """```java
String greeting = "Salaam Shabaab";
greeting = greeting.substring(0, 6);   // a new object is assigned
```""",
                },
                {
                    "kind": "why",
                    "title": "Why it matters",
                    "content": "`greeting.toUpperCase();` on its own changes nothing: the new string is discarded.",
                },
            ],
            "example": "`\" Salaam \".trim()` is `\"Salaam\"`, but the original literal is untouched.",
            "question": {
                "prompt": "After `String s = \"abc\"; s.toUpperCase();` what is `s`?",
                "choices": [
                    {"id": "abc", "text": "`\"abc\"`"},
                    {"id": "ABC", "text": "`\"ABC\"`"},
                ],
            },
            "outcomes": {
                "abc": {
                    "feedback": "Right: the returned string was thrown away.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-input",
                },
                "ABC": {
                    "feedback": "Not quite: strings do not change in place.",
                    "remediation": "Assign the result: `s = s.toUpperCase();`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "string-mutates",
                    "nextNodeId": "t11-immutable",
                    "reexplainNodeId": "t11-immutable-reexplain",
                },
            },
            "keywords": ["immutable", "toUpperCase", "trim", "indexOf", "lastIndexOf"],
            "choiceExplanations": {
                "abc": "Correct: no assignment, no change.",
                "ABC": "Not quite: the method returned a new string.",
            },
        },
        {
            "id": "t11-immutable-reexplain",
            "kind": "reexplain",
            "conceptId": "immutability",
            "title": "Breaking it down: the method returns a value",
            "explanation": "A call without assignment throws the returned string away. The variable keeps pointing at the original object until you assign a new one to it.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Call vs assign",
                    "content": "`s.toUpperCase();` computes and discards. `s = s.toUpperCase();` keeps it.",
                },
            ],
            "example": "`trim` and `replace` behave the same way.",
            "question": {
                "prompt": "How do you keep the uppercase version of `s`?",
                "choices": [
                    {"id": "assign", "text": "`s = s.toUpperCase();`"},
                    {"id": "call", "text": "`s.toUpperCase();`"},
                ],
            },
            "outcomes": {
                "assign": {
                    "feedback": "Right: assign the returned string.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t11-input",
                },
                "call": {
                    "feedback": "Not quite: the result is discarded.",
                    "remediation": "Assign it: `s = s.toUpperCase();`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "string-mutates",
                    "nextNodeId": "t11-input",
                },
            },
            "keywords": ["immutable", "assignment"],
            "choiceExplanations": {
                "assign": "Correct: keep the result.",
                "call": "Not quite: no effect.",
            },
        },
        {
            "id": "t11-input",
            "conceptId": "console-input",
            "title": "Console input: read a line, then parse",
            "explanation": "`System.in` is the standard input stream but reads raw bytes. Wrap it in a `BufferedReader`: `new BufferedReader(new InputStreamReader(System.in))`. `readLine()` returns a line as a `String`. There is no direct method to read numbers: parse with the wrapper class matching the primitive (`Integer.parseInt`, `Double.parseDouble`, ...). Input can fail, so `IOException` must be caught or declared.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The idiom",
                    "content": """```java
BufferedReader stdin = new BufferedReader(new InputStreamReader(System.in));
int num1 = Integer.parseInt(stdin.readLine());
int num2 = Integer.parseInt(stdin.readLine());
System.out.println("Sum = " + (num1 + num2));
```""",
                },
                {
                    "kind": "notation",
                    "title": "Wrapper classes",
                    "content": "`int` -> `Integer`, `double` -> `Double`, `char` -> `Character`. Each provides constants and parsing methods.",
                },
            ],
            "example": "Typing `4` and `5` gives `Sum = 9`.",
            "question": {
                "prompt": "`int n = Integer.parseInt(stdin.readLine());` and the user types `abc`. What happens?",
                "choices": [
                    {"id": "nfe", "text": "`NumberFormatException` is thrown"},
                    {"id": "zero", "text": "`n` becomes 0"},
                    {"id": "skip", "text": "The line is skipped and the next one is read"},
                ],
            },
            "outcomes": {
                "nfe": {
                    "feedback": "Right: parsing non-numeric text fails loudly.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "zero": {
                    "feedback": "Not quite: `parseInt` does not default to 0.",
                    "remediation": "Catch `NumberFormatException` if bad input is possible.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "parse-defaults-zero",
                    "nextNodeId": "t11-input",
                    "reexplainNodeId": "t11-input-reexplain",
                },
                "skip": {
                    "feedback": "Not quite: the exception stops the call; nothing is skipped silently.",
                    "remediation": "Handle the exception explicitly to recover.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "parse-skips",
                    "nextNodeId": "t11-input",
                    "reexplainNodeId": "t11-input-reexplain",
                },
            },
            "keywords": ["BufferedReader", "readLine", "parseInt", "IOException", "wrapper"],
            "choiceExplanations": {
                "nfe": "Correct: invalid number text.",
                "zero": "Not quite: no default value.",
                "skip": "Not quite: the exception is not silent.",
            },
        },
        {
            "id": "t11-input-reexplain",
            "kind": "reexplain",
            "conceptId": "console-input",
            "title": "Breaking it down: match the wrapper to the primitive",
            "explanation": "`Integer.parseInt` handles ints, `Double.parseDouble` handles decimals, `Character` handles one char. Read the line as text first, then convert with the right wrapper.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One method per type",
                    "content": "`Integer.parseInt(\"42\")` -> 42. `Double.parseDouble(\"3.5\")` -> 3.5.",
                },
            ],
            "example": "`Integer.parseInt(\"3.5\")` fails: that text is not an int.",
            "question": {
                "prompt": "Which call converts `\"3.5\"` to a double?",
                "choices": [
                    {"id": "doubled", "text": "`Double.parseDouble(\"3.5\")`"},
                    {"id": "integerd", "text": "`Integer.parseInt(\"3.5\")`"},
                ],
            },
            "outcomes": {
                "doubled": {
                    "feedback": "Right: `Double` parses decimal text.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "integerd": {
                    "feedback": "Not quite: `3.5` is not an integer literal.",
                    "remediation": "Use the wrapper that matches the number type.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "parse-wrong-wrapper",
                    "nextNodeId": None,
                },
            },
            "keywords": ["parseDouble", "parseInt"],
            "choiceExplanations": {
                "doubled": "Correct: double for decimal text.",
                "integerd": "Not quite: parseInt rejects 3.5.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t11.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t11", **enc}, f, ensure_ascii=False)
    print("cos201-java-t11 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
