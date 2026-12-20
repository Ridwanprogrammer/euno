import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t5-what",
    "foundation": {
        "title": "Foundation: failures travel as objects until someone handles them",
        "explanation": "When a method cannot complete normally, it throws an exception object. The JVM unwinds the call stack looking for a matching catch, and checked exceptions make the compiler demand that this path be considered.",
        "sections": [
            {
                "kind": "formal",
                "title": "Throw, propagate, catch",
                "content": "`throw` starts the search; each frame without a matching `catch` is exited; the first matching handler runs.",
            },
            {
                "kind": "why",
                "title": "Not for the expected",
                "content": "Exceptions are for abnormal conditions; ordinary branching should use `if`.",
            },
        ],
        "keywords": ["exception", "throw", "catch", "checked", "unchecked"],
    },
    "nodes": [
        {
            "id": "t5-what",
            "conceptId": "exceptions",
            "title": "An exception is an object describing a failure",
            "explanation": "A file may be missing or input may not be a number. An exception object carries the description, and throwing it interrupts the normal path so the problem can reach code that can respond.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "What throwing does",
                    "content": "`throw new IllegalArgumentException(\"...\")` stops the current method immediately; the caller is next, unless it catches.",
                },
                {
                    "kind": "why",
                    "title": "A visible path",
                    "content": "Returning a magic value like -1 hides the failure; an exception cannot be ignored as casually.",
                },
            ],
            "example": "`Integer.parseInt(\"abc\")` throws `NumberFormatException`.",
            "question": {
                "prompt": "What happens immediately after `throw new IllegalArgumentException();` executes?",
                "choices": [
                    {"id": "exits", "text": "The current method exits and the exception travels to the caller"},
                    {"id": "continues", "text": "The rest of the method continues"},
                    {"id": "returns", "text": "The method returns the exception as a value"},
                ],
            },
            "outcomes": {
                "exits": {
                    "feedback": "Right: control transfers immediately.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-hierarchy",
                },
                "continues": {
                    "feedback": "Not quite: the statements after a `throw` do not run.",
                    "remediation": "`throw` interrupts the normal path; execution resumes at a matching catch or ends the program.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "throw-continues",
                    "nextNodeId": "t5-what",
                    "reexplainNodeId": "t5-what-reexplain",
                },
                "returns": {
                    "feedback": "Not quite: an exception is not a return value; it unwinds the stack.",
                    "remediation": "The method does not return normally; each caller frame is exited until a handler is found.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "exception-as-return-value",
                    "nextNodeId": "t5-what",
                    "reexplainNodeId": "t5-what-reexplain",
                },
            },
            "keywords": ["exception object", "throw", "propagation"],
            "choiceExplanations": {
                "exits": "Correct: it unwinds to the caller.",
                "continues": "Not quite: control leaves the method.",
                "returns": "Not quite: exceptions are separate from return values.",
            },
        },
        {
            "id": "t5-what-reexplain",
            "kind": "reexplain",
            "conceptId": "exceptions",
            "title": "Breaking it down: follow the unwind",
            "explanation": "Think of the call stack as frames. `throw` leaves the current frame, then the caller's frame, and so on, until a frame has a `catch` matching the exception's type.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Stack unwinding",
                    "content": "main → a → b. If b throws and only main catches, both b and a exit.",
                },
            ],
            "example": "```java\nvoid b() { throw new RuntimeException(); }\nvoid a() { b(); System.out.println(\"after\"); }\n```\n`after` never prints.",
            "question": {
                "prompt": "In the example, does `after` print?",
                "choices": [
                    {"id": "no", "text": "No: `b` throws and `a` has no catch"},
                    {"id": "yes", "text": "Yes: `b` returns normally"},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: the exception leaves `a` before the print.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-hierarchy",
                },
                "yes": {
                    "feedback": "Careful: `b` never returns normally after a throw.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "throw-continues",
                    "nextNodeId": "t5-hierarchy",
                },
            },
            "keywords": ["stack unwinding"],
            "choiceExplanations": {
                "no": "Correct: the throw skips the print.",
                "yes": "Not quite: the call does not return.",
            },
        },
        {
            "id": "t5-hierarchy",
            "conceptId": "exception-hierarchy",
            "title": "Throwable splits into Error and Exception",
            "explanation": "`Error` is for serious conditions applications usually should not recover from. `Exception` is for conditions an application may handle. `RuntimeException` and subclasses are unchecked; other exceptions are checked.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The tree",
                    "content": "`Throwable` → `Error`, `Exception`. `Exception` → `RuntimeException` (unchecked) and checked subclasses such as `IOException`.",
                },
                {
                    "kind": "why",
                    "title": "Why checked exists",
                    "content": "For checked exceptions the compiler requires a `catch` or a `throws` declaration, so callers must consider the condition.",
                },
            ],
            "example": "`IOException` is checked; `NullPointerException` is unchecked.",
            "question": {
                "prompt": "Which is checked, so the compiler requires handling or declaring it?",
                "choices": [
                    {"id": "io", "text": "`IOException`"},
                    {"id": "npe", "text": "`NullPointerException`"},
                    {"id": "arithmetic", "text": "`ArithmeticException`"},
                ],
            },
            "outcomes": {
                "io": {
                    "feedback": "Right: it is an `Exception` but not a `RuntimeException`.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-try-catch",
                },
                "npe": {
                    "feedback": "Not quite: `NullPointerException` extends `RuntimeException`, so it is unchecked.",
                    "remediation": "Only the non-runtime branch of `Exception` is checked.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "all-exceptions-checked",
                    "nextNodeId": "t5-hierarchy",
                    "reexplainNodeId": "t5-hierarchy-reexplain",
                },
                "arithmetic": {
                    "feedback": "Not quite: `ArithmeticException` is a `RuntimeException` too.",
                    "remediation": "Runtime exceptions are unchecked; the compiler does not force handling.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "all-exceptions-checked",
                    "nextNodeId": "t5-hierarchy",
                    "reexplainNodeId": "t5-hierarchy-reexplain",
                },
            },
            "keywords": ["Throwable", "Error", "Exception", "RuntimeException", "checked"],
            "choiceExplanations": {
                "io": "Correct: checked.",
                "npe": "Not quite: unchecked runtime exception.",
                "arithmetic": "Not quite: unchecked runtime exception.",
            },
        },
        {
            "id": "t5-hierarchy-reexplain",
            "kind": "reexplain",
            "conceptId": "exception-hierarchy",
            "title": "Breaking it down: is it a RuntimeException?",
            "explanation": "Checked means must be caught or declared. The shortcut: if the type is `RuntimeException` or below it, it is unchecked, and `Error` is unchecked too. Everything else under `Exception` is checked.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One rule",
                    "content": "`RuntimeException` branch → unchecked. Other `Exception` branch → checked.",
                },
            ],
            "example": "`NumberFormatException` extends `IllegalArgumentException` extends `RuntimeException` → unchecked.",
            "question": {
                "prompt": "`NumberFormatException` is…",
                "choices": [
                    {"id": "unchecked", "text": "unchecked, because it is a `RuntimeException`"},
                    {"id": "checked", "text": "checked, because it is an `Exception`"},
                ],
            },
            "outcomes": {
                "unchecked": {
                    "feedback": "Right: the runtime branch is unchecked.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-try-catch",
                },
                "checked": {
                    "feedback": "Careful: being under `Exception` is not enough; the `RuntimeException` branch is unchecked.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "all-exceptions-checked",
                    "nextNodeId": "t5-try-catch",
                },
            },
            "keywords": ["checked", "unchecked", "RuntimeException"],
            "choiceExplanations": {
                "unchecked": "Correct: runtime branch.",
                "checked": "Not quite: it is a runtime exception.",
            },
        },
        {
            "id": "t5-try-catch",
            "conceptId": "try-catch",
            "title": "Handle with try and catch",
            "explanation": "`try` holds code that may fail; `catch` handles a matching exception. Catch the most specific expected condition, and either recover usefully or give a clear message.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Parse safely",
                    "content": "```java\ntry {\n    int value = Integer.parseInt(input);\n    System.out.println(value);\n} catch (NumberFormatException exception) {\n    System.out.println(\"Enter a whole number.\");\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Do not swallow",
                    "content": "Catching `Exception` broadly and doing nothing hides failures.",
                },
            ],
            "example": "If `input` is `\"12\"` the try completes; if it is `\"abc\"`, the catch runs.",
            "question": {
                "prompt": "Why is `catch (Exception e) { }` with an empty body a bad habit?",
                "choices": [
                    {"id": "hides", "text": "It hides every failure, including ones you cannot recover from"},
                    {"id": "slow", "text": "It is slower than catching a specific type"},
                    {"id": "illegal", "text": "It does not compile"},
                ],
            },
            "outcomes": {
                "hides": {
                    "feedback": "Right: the program continues as if nothing happened.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-finally-resources",
                },
                "slow": {
                    "feedback": "Not quite: the problem is correctness, not speed.",
                    "remediation": "An empty broad catch discards the failure information; performance is not the issue.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "catch-performance",
                    "nextNodeId": "t5-try-catch",
                    "reexplainNodeId": "t5-try-catch-reexplain",
                },
                "illegal": {
                    "feedback": "Not quite: it compiles, which is exactly what makes it dangerous.",
                    "remediation": "The compiler allows it; only a careful programmer avoids it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "swallow-exception",
                    "nextNodeId": "t5-try-catch",
                    "reexplainNodeId": "t5-try-catch-reexplain",
                },
            },
            "keywords": ["try", "catch", "NumberFormatException"],
            "choiceExplanations": {
                "hides": "Correct: silent failure.",
                "slow": "Not quite: it is about hiding errors.",
                "illegal": "Not quite: it compiles.",
            },
        },
        {
            "id": "t5-try-catch-reexplain",
            "kind": "reexplain",
            "conceptId": "try-catch",
            "title": "Breaking it down: catch what you can handle",
            "explanation": "A catch block is a promise to do something sensible. Name the specific exception you expect, then log or recover. If you cannot handle it, let it propagate.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Match by type",
                    "content": "A `catch (IOException e)` also catches subclasses of `IOException`.",
                },
            ],
            "example": "```java\ncatch (NumberFormatException e) {\n    System.out.println(\"Bad number: \" + e.getMessage());\n}\n```",
            "question": {
                "prompt": "Which catch is the most useful for bad numeric input?",
                "choices": [
                    {"id": "specific", "text": "`catch (NumberFormatException e)` with a message"},
                    {"id": "broad", "text": "`catch (Exception e) { }` with an empty body"},
                ],
            },
            "outcomes": {
                "specific": {
                    "feedback": "Right: it names the expected failure and says something.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-finally-resources",
                },
                "broad": {
                    "feedback": "Careful: the empty body throws the information away.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "swallow-exception",
                    "nextNodeId": "t5-finally-resources",
                },
            },
            "keywords": ["catch", "specific"],
            "choiceExplanations": {
                "specific": "Correct: targeted and informative.",
                "broad": "Not quite: it hides the problem.",
            },
        },
        {
            "id": "t5-finally-resources",
            "conceptId": "finally-resources",
            "title": "`finally` and try-with-resources guarantee cleanup",
            "explanation": "A `finally` block runs whether the try succeeds or throws, and is used for cleanup. For resources implementing `AutoCloseable`, try-with-resources closes them automatically.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Automatic close",
                    "content": "```java\ntry (BufferedReader reader = Files.newBufferedReader(path)) {\n    return reader.readLine();\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Safer than manual close",
                    "content": "One close on every path beats repeated `close()` calls in try, catch and finally.",
                },
            ],
            "example": "Without try-with-resources you must remember to close in `finally`, even when the try returns early.",
            "question": {
                "prompt": "Does `finally` run when the `try` block returns early or throws?",
                "choices": [
                    {"id": "yes", "text": "Yes: it runs on every path out of the try"},
                    {"id": "no", "text": "No: only when the try finishes normally"},
                    {"id": "return", "text": "Only if there is no return"},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": "Right: that is what makes it reliable for cleanup.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-throw-declare",
                },
                "no": {
                    "feedback": "Not quite: exceptions and returns still pass through `finally`.",
                    "remediation": "`finally` exists precisely for the exceptional and early-exit paths.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "finally-skipped-on-exception",
                    "nextNodeId": "t5-finally-resources",
                    "reexplainNodeId": "t5-finally-resources-reexplain",
                },
                "return": {
                    "feedback": "Not quite: a `return` in `try` runs `finally` before actually returning.",
                    "remediation": "Every exit from the try passes through `finally`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "finally-skipped-on-exception",
                    "nextNodeId": "t5-finally-resources",
                    "reexplainNodeId": "t5-finally-resources-reexplain",
                },
            },
            "keywords": ["finally", "try-with-resources", "AutoCloseable", "cleanup"],
            "choiceExplanations": {
                "yes": "Correct: every path.",
                "no": "Not quite: exceptions also trigger it.",
                "return": "Not quite: returns pass through it too.",
            },
        },
        {
            "id": "t5-finally-resources-reexplain",
            "kind": "reexplain",
            "conceptId": "finally-resources",
            "title": "Breaking it down: the guaranteed block",
            "explanation": "Picture the try as a room with several exits: normal end, exception, return. `finally` is the corridor every exit passes through. Try-with-resources is `finally`-style closing generated for you.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Every exit",
                    "content": "normal → finally. throw → finally. return → finally.",
                },
            ],
            "example": "```java\ntry { return 1; } finally { System.out.println(\"cleanup\"); }\n```\nprints `cleanup` before returning 1.",
            "question": {
                "prompt": "What does the example print before returning?",
                "choices": [
                    {"id": "cleanup", "text": "`cleanup`"},
                    {"id": "nothing", "text": "Nothing"},
                ],
            },
            "outcomes": {
                "cleanup": {
                    "feedback": "Right: the finally block runs even on return.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t5-throw-declare",
                },
                "nothing": {
                    "feedback": "Careful: the return waits for `finally` to finish.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "finally-skipped-on-exception",
                    "nextNodeId": "t5-throw-declare",
                },
            },
            "keywords": ["finally", "return"],
            "choiceExplanations": {
                "cleanup": "Correct: finally always runs.",
                "nothing": "Not quite: return passes through finally.",
            },
        },
        {
            "id": "t5-throw-declare",
            "conceptId": "throw-throws",
            "title": "`throw` signals; `throws` declares",
            "explanation": "Use `throw` where a failure is detected. Use `throws` in the method declaration to state that a checked exception may reach the caller. Validate preconditions, and do not use exceptions for routine control flow.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Both keywords",
                    "content": "```java\nstatic int divide(int numerator, int denominator) {\n    if (denominator == 0) {\n        throw new IllegalArgumentException(\"Denominator must not be zero\");\n    }\n    return numerator / denominator;\n}\n```",
                },
                {
                    "kind": "why",
                    "title": "Choose a recovery boundary",
                    "content": "The code closest to the failure may know a file is missing, but the user-facing layer may know how to offer a retry. Handle where there is enough context; otherwise propagate with information.",
                },
            ],
            "example": "A `throws IOException` declaration forces callers to catch or declare too.",
            "question": {
                "prompt": "Which keyword appears in a method *declaration* to warn callers about a checked exception?",
                "choices": [
                    {"id": "throws", "text": "`throws`"},
                    {"id": "throw", "text": "`throw`"},
                    {"id": "catch", "text": "`catch`"},
                ],
            },
            "outcomes": {
                "throws": {
                    "feedback": "Right: it is part of the signature.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "throw": {
                    "feedback": "Not quite: `throw` raises one exception object at runtime.",
                    "remediation": "`throws` announces possible types; `throw` performs the raise.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "throw-declares",
                    "nextNodeId": "t5-throw-declare",
                    "reexplainNodeId": "t5-throw-declare-reexplain",
                },
                "catch": {
                    "feedback": "Not quite: `catch` handles an exception, it does not declare one.",
                    "remediation": "The declaration clause is `throws`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "catch-declares",
                    "nextNodeId": "t5-throw-declare",
                    "reexplainNodeId": "t5-throw-declare-reexplain",
                },
            },
            "keywords": ["throw", "throws", "checked exception", "precondition"],
            "choiceExplanations": {
                "throws": "Correct: the declaration clause.",
                "throw": "Not quite: that is the raise statement.",
                "catch": "Not quite: that handles.",
            },
        },
        {
            "id": "t5-throw-declare-reexplain",
            "kind": "reexplain",
            "conceptId": "throw-throws",
            "title": "Breaking it down: raising versus announcing",
            "explanation": "`throw` is a statement executed at runtime inside a method body. `throws` is part of the signature, a compile-time announcement. One exception object is raised; the declaration covers possible types.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Where each lives",
                    "content": "`throws IOException` sits after the parameter list. `throw new IOException(...)` sits inside the body.",
                },
            ],
            "example": "```java\nvoid read() throws IOException {\n    throw new IOException(\"missing\");\n}\n```",
            "question": {
                "prompt": "In `void read() throws IOException { throw new IOException(); }`, which is the declaration?",
                "choices": [
                    {"id": "throws", "text": "`throws IOException`"},
                    {"id": "throw", "text": "`throw new IOException();`"},
                ],
            },
            "outcomes": {
                "throws": {
                    "feedback": "Right: it is in the signature.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "throw": {
                    "feedback": "Careful: that is the statement that raises the exception.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "throw-declares",
                    "nextNodeId": None,
                },
            },
            "keywords": ["throws", "throw"],
            "choiceExplanations": {
                "throws": "Correct: declaration.",
                "throw": "Not quite: that is the raise.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t5.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t5", **enc}, f, ensure_ascii=False)
    print("cos201-java-t5 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
