import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t12-anatomy",
    "foundation": {
        "title": "Foundation: methods are named behavior across a call boundary",
        "explanation": "An object's methods determine what it can do. A method has a signature (name plus parameter types), a return type and a body. Calls copy actual parameters into formal parameters: Java is always pass-by-value. Variables live in different places (instance, static, local, formal), and objects live on the heap while call frames live on the stack.",
        "sections": [
            {
                "kind": "formal",
                "title": "The syntax",
                "content": "`modifier returnType methodName(parameterType p1, ...) { statements; return expression; }`",
            },
            {
                "kind": "concept",
                "title": "Four kinds of variables",
                "content": "Instance (one per object), static/class (one per class), local (per call, inside a method), formal parameter (per call, in the header).",
            },
        ],
        "keywords": ["method", "formal parameter", "actual parameter", "overloading", "static", "instance", "stack", "heap", "pass by value"],
    },
    "nodes": [
        {
            "id": "t12-anatomy",
            "conceptId": "method-anatomy",
            "title": "A method is a named behavior",
            "explanation": "Calling methods is how you make an object behave: `s.setGPA(gpa + 0.1)`. A method returns at most one value, a primitive or an object reference; `void` means it returns nothing. Accessors (`getX`) return a private field's value; mutators (`setX`) change it. A class with no mutators is immutable, like `String`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Header and body",
                    "content": """```java
public double calculateAverage(int n1, int n2) {
    double average = (n1 + n2) / 2.0;
    return average;
}
```""",
                },
                {
                    "kind": "why",
                    "title": "Accessor vs mutator",
                    "content": "`getGPA()` reads; `setGPA(double newGPA)` writes. No mutators -> immutable class.",
                },
            ],
            "example": "`double gpa = s.getGPA();` then `s.setGPA(gpa + 0.1);`.",
            "question": {
                "prompt": "`public double calculateAverage(int n1, int n2) { return (n1 + n2) / 2.0; }` What is returned for n1 = 3, n2 = 4?",
                "choices": [
                    {"id": "threepointfive", "text": "`3.5`"},
                    {"id": "three", "text": "`3`"},
                    {"id": "nothing", "text": "Nothing: the expression is an int"},
                ],
            },
            "outcomes": {
                "threepointfive": {
                    "feedback": "Right: `2.0` makes the division floating point.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-parameters",
                },
                "three": {
                    "feedback": "Not quite: that would be `(3 + 4) / 2` with integer division.",
                    "remediation": "One double operand (`2.0`) makes the result a double.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "int-division-return",
                    "nextNodeId": "t12-anatomy",
                    "reexplainNodeId": "t12-anatomy-reexplain",
                },
                "nothing": {
                    "feedback": "Not quite: the declared return type is `double`, and `2.0` makes the expression a double.",
                    "remediation": "The method returns the value of the expression, converted to the declared return type.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "return-type-ignored",
                    "nextNodeId": "t12-anatomy",
                    "reexplainNodeId": "t12-anatomy-reexplain",
                },
            },
            "keywords": ["method", "return", "void", "accessor", "mutator"],
            "choiceExplanations": {
                "threepointfive": "Correct: 7 / 2.0 = 3.5.",
                "three": "Not quite: integer division would give 3.",
                "nothing": "Not quite: there is a double return.",
            },
        },
        {
            "id": "t12-anatomy-reexplain",
            "kind": "reexplain",
            "conceptId": "method-anatomy",
            "title": "Breaking it down: the declared return type governs",
            "explanation": "The header declares what the method gives back. The expression after `return` must be compatible with that type; `void` means no value at all.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Read the header first",
                    "content": "`public double calculateAverage(...)`: `double` before the name is the return type.",
                },
            ],
            "example": "A `void` method may `return;` early but cannot `return 5;`.",
            "question": {
                "prompt": "Which part of `public double calculateAverage(int n1, int n2)` says the method returns a double?",
                "choices": [
                    {"id": "returntype", "text": "The `double` before the method name"},
                    {"id": "params", "text": "The `int` types in the parameter list"},
                ],
            },
            "outcomes": {
                "returntype": {
                    "feedback": "Right: the type before the name is the return type.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-parameters",
                },
                "params": {
                    "feedback": "Not quite: parameter types describe the inputs.",
                    "remediation": "The return type sits between the modifier and the method name.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "return-type-ignored",
                    "nextNodeId": "t12-parameters",
                },
            },
            "keywords": ["return type", "header"],
            "choiceExplanations": {
                "returntype": "Correct: `double` is the return type.",
                "params": "Not quite: those are input types.",
            },
        },
        {
            "id": "t12-parameters",
            "conceptId": "parameters",
            "title": "Actual vs formal parameters",
            "explanation": "The actual parameter (argument) is the value at the call site: a constant, variable or expression. The formal parameter is the variable declared in the method definition. Types must be compatible and in the same order; a `double` does not silently narrow into an `int` parameter.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two names for two places",
                    "content": "Call `adel.setGPA(adel.getGPA() + increment)`: `adel.getGPA() + increment` is the actual parameter. Definition `setGPA(double gpa)`: `gpa` is the formal parameter.",
                },
                {
                    "kind": "why",
                    "title": "Widening is fine, narrowing is not",
                    "content": "An `int` argument fits a `double` parameter; a `double` argument does not fit an `int` parameter.",
                },
            ],
            "example": "`void methodA(int n, double x)` called as `methodA(1.5, 4)` is a compile error.",
            "question": {
                "prompt": "`void methodA(int n, double x)` is called as `methodA(1.5, 4)`. What happens?",
                "choices": [
                    {"id": "error", "text": "A compile error: `1.5` cannot narrow to `int`"},
                    {"id": "truncate", "text": "It runs with `n = 1` and `x = 4.0`"},
                    {"id": "reorder", "text": "It runs with `n = 4` and `x = 1.5`"},
                ],
            },
            "outcomes": {
                "error": {
                    "feedback": "Right: a double does not silently narrow into an int parameter.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-overloading",
                },
                "truncate": {
                    "feedback": "Not quite: Java does not truncate automatically in a method call.",
                    "remediation": "Cast explicitly (`(int) 1.5`) or change the parameter type.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "double-narrows",
                    "nextNodeId": "t12-parameters",
                    "reexplainNodeId": "t12-parameters-reexplain",
                },
                "reorder": {
                    "feedback": "Not quite: arguments match by position, not by type.",
                    "remediation": "The first argument must fit the first parameter.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "args-match-by-type",
                    "nextNodeId": "t12-parameters",
                    "reexplainNodeId": "t12-parameters-reexplain",
                },
            },
            "keywords": ["actual parameter", "formal parameter", "narrowing", "widening"],
            "choiceExplanations": {
                "error": "Correct: no implicit narrowing.",
                "truncate": "Not quite: no automatic truncation.",
                "reorder": "Not quite: order is fixed.",
            },
        },
        {
            "id": "t12-parameters-reexplain",
            "kind": "reexplain",
            "conceptId": "parameters",
            "title": "Breaking it down: match position and type",
            "explanation": "Arguments are matched left to right by position. Widening (int -> double) is allowed; narrowing (double -> int) is not automatic.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Check each slot",
                    "content": "Slot 1 is `int`: an int literal fits. Slot 2 is `double`: an int or double fits.",
                },
            ],
            "example": "`f(3, 2.5)` fits `f(int, double)`; `f(2.5, 3)` does not.",
            "question": {
                "prompt": "For `void f(int n, double x)`, which call is legal?",
                "choices": [
                    {"id": "legal", "text": "`f(3, 2.5)`"},
                    {"id": "illegal", "text": "`f(2.5, 3)`"},
                ],
            },
            "outcomes": {
                "legal": {
                    "feedback": "Right: int fits int, double fits double.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-overloading",
                },
                "illegal": {
                    "feedback": "Not quite: `2.5` cannot narrow into the `int` parameter.",
                    "remediation": "Put values in the matching positions and types.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "double-narrows",
                    "nextNodeId": "t12-overloading",
                },
            },
            "keywords": ["argument", "parameter", "narrowing"],
            "choiceExplanations": {
                "legal": "Correct: types line up.",
                "illegal": "Not quite: double -> int is not automatic.",
            },
        },
        {
            "id": "t12-overloading",
            "conceptId": "overloading",
            "title": "Overloading: same name, different signature",
            "explanation": "Two methods in one class can share a name if their signatures differ: different number, types or order of parameters. The return type is not part of the signature, so `double compute(int)` and `int compute(int)` are a compile error.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Legal vs illegal",
                    "content": """```java
void print(int x) { }
void print(String s) { }        // legal: different parameter types

double compute(int n) { return 0; }
int compute(int n) { return 0; } // illegal: same signature
```""",
                },
                {
                    "kind": "why",
                    "title": "Why the return type cannot distinguish",
                    "content": "The call `compute(5)` does not say which return type you want, so the compiler has no way to choose.",
                },
            ],
            "example": "`print(3)` and `print(\"hi\")` pick different overloads.",
            "question": {
                "prompt": "Which pair is legal overloading?",
                "choices": [
                    {"id": "legal", "text": "`display(int x)` and `display(String s)`"},
                    {"id": "returntype", "text": "`double compute(int n)` and `int compute(int n)`"},
                    {"id": "rename", "text": "`display(int x)` and `display(int y)`"},
                ],
            },
            "outcomes": {
                "legal": {
                    "feedback": "Right: different parameter types.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-variables",
                },
                "returntype": {
                    "feedback": "Not quite: the return type is not part of the signature.",
                    "remediation": "Change the parameter list to overload.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "return-type-in-signature",
                    "nextNodeId": "t12-overloading",
                    "reexplainNodeId": "t12-overloading-reexplain",
                },
                "rename": {
                    "feedback": "Not quite: parameter names do not distinguish methods.",
                    "remediation": "The signature uses parameter types, not their names.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "param-names-in-signature",
                    "nextNodeId": "t12-overloading",
                    "reexplainNodeId": "t12-overloading-reexplain",
                },
            },
            "keywords": ["overloading", "signature", "return type"],
            "choiceExplanations": {
                "legal": "Correct: different types.",
                "returntype": "Not quite: same signature.",
                "rename": "Not quite: names do not count.",
            },
        },
        {
            "id": "t12-overloading-reexplain",
            "kind": "reexplain",
            "conceptId": "overloading",
            "title": "Breaking it down: signature = name + parameter list",
            "explanation": "Parameter names and return types do not count; number, types and order do.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count the differences",
                    "content": "`sum(int, int)` vs `sum(int)`: different count -> legal. `sum(int)` vs `sum(int)` with different return types: same signature -> illegal.",
                },
            ],
            "example": "`f(int, double)` and `f(double, int)` are different signatures: order matters.",
            "question": {
                "prompt": "Can `sum(int, int)` and `sum(int)` coexist in one class?",
                "choices": [
                    {"id": "yes", "text": "Yes: different parameter count"},
                    {"id": "no", "text": "No: same method name"},
                ],
            },
            "outcomes": {
                "yes": {
                    "feedback": "Right: the parameter lists differ.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-variables",
                },
                "no": {
                    "feedback": "Not quite: overloads share a name by design.",
                    "remediation": "The signature is name plus parameters; count differs, so it is legal.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "name-only-signature",
                    "nextNodeId": "t12-variables",
                },
            },
            "keywords": ["signature", "overloading"],
            "choiceExplanations": {
                "yes": "Correct: different arity.",
                "no": "Not quite: same name is allowed.",
            },
        },
        {
            "id": "t12-variables",
            "conceptId": "variable-kinds",
            "title": "Four kinds of variables, and static vs instance",
            "explanation": "Instance variable: in the class, not static; one per object; object lifetime. Static/class variable: one per class; program lifetime. Local variable: inside a method; per call. Formal parameter: method header; per call. A static method is called as `ClassName.method` and can use static variables but not instance variables or `this`. An instance method can use both.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Who owns what",
                    "content": "`static int numberOfCircles;`: one shared copy. `double radius;`: one per Circle. `double area` inside `getArea()`: local, per call. `theRadius` in the constructor: formal parameter.",
                },
                {
                    "kind": "why",
                    "title": "Use static sparingly",
                    "content": "Static state is shared by everything; avoid it unless the concept really is per-class.",
                },
            ],
            "example": "```java\npublic class Circle {\n    private static int numberOfCircles; // shared\n    private double radius;              // per object\n    public Circle(double theRadius) {   // formal parameter\n        radius = theRadius;\n        numberOfCircles++;\n    }\n}\n```",
            "question": {
                "prompt": "`private static int numberOfCircles;` in `Circle` is which kind of variable?",
                "choices": [
                    {"id": "static", "text": "A static (class) variable: shared by all Circle objects"},
                    {"id": "instance", "text": "An instance variable: one per Circle object"},
                    {"id": "local", "text": "A local variable: lives only inside one method"},
                ],
            },
            "outcomes": {
                "static": {
                    "feedback": "Right: `static` means one copy for the class.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-passing",
                },
                "instance": {
                    "feedback": "Not quite: without `static` each object would get its own copy.",
                    "remediation": "`static` fields are shared by all objects of the class.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "static-vs-instance",
                    "nextNodeId": "t12-variables",
                    "reexplainNodeId": "t12-variables-reexplain",
                },
                "local": {
                    "feedback": "Not quite: it is declared in the class, not inside a method.",
                    "remediation": "Fields declared in the class body are instance or static, not local.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "field-vs-local",
                    "nextNodeId": "t12-variables",
                    "reexplainNodeId": "t12-variables-reexplain",
                },
            },
            "keywords": ["instance variable", "static variable", "local variable", "formal parameter"],
            "choiceExplanations": {
                "static": "Correct: one shared copy.",
                "instance": "Not quite: that would be without static.",
                "local": "Not quite: it is a field.",
            },
        },
        {
            "id": "t12-variables-reexplain",
            "kind": "reexplain",
            "conceptId": "variable-kinds",
            "title": "Breaking it down: one per object or one per class?",
            "explanation": "Without `static`, each object gets its own copy. With `static`, there is exactly one copy for the class. Local variables and parameters are recreated per call.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Ask where it is declared",
                    "content": "Class body without static -> instance. Class body with static -> class variable. Method body -> local. Header -> formal parameter.",
                },
            ],
            "example": "Two Circles have different radii but share one counter.",
            "question": {
                "prompt": "`private double radius;` in Circle is which kind?",
                "choices": [
                    {"id": "instance", "text": "Instance variable: one per object"},
                    {"id": "static", "text": "Static variable: one shared copy"},
                ],
            },
            "outcomes": {
                "instance": {
                    "feedback": "Right: each Circle has its own radius.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t12-passing",
                },
                "static": {
                    "feedback": "Not quite: there is no `static` modifier.",
                    "remediation": "A field without `static` belongs to each object.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "static-vs-instance",
                    "nextNodeId": "t12-passing",
                },
            },
            "keywords": ["instance", "static"],
            "choiceExplanations": {
                "instance": "Correct: per object.",
                "static": "Not quite: no static modifier.",
            },
        },
        {
            "id": "t12-passing",
            "conceptId": "parameter-passing",
            "title": "Parameter passing: always by value",
            "explanation": "Java copies the actual parameter into the formal parameter. For a primitive, the copy is the value, so changes inside the method do not affect the caller. For an object reference, the copy is the reference: it points at the same object, so the method can change that object's fields, but reassigning the parameter only changes the local copy. The JVM keeps objects on the heap and call frames on the stack.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The mixUp trace",
                    "content": """```java
static void mixUp(int i, String str, Student one, Student two) {
    i++;                    // caller's int unchanged
    str = "Second Message"; // caller's reference unchanged
    one = two;              // local copy now points to two
    one.setGPA(3.4);        // mutates the object two points to
    one.setName("Ali");
}
```""",
                },
                {
                    "kind": "why",
                    "title": "Two powers, one limit",
                    "content": "A reference parameter can mutate the object it points to, but it cannot make the caller's variable point somewhere else.",
                },
            ],
            "example": "After the call: the caller's `i` and `str` are unchanged, and the second student shows `Ali, 3.4`.",
            "question": {
                "prompt": "Inside `mixUp`, `one = two;` then `one.setGPA(3.4);`. Whose GPA changes?",
                "choices": [
                    {"id": "two", "text": "The object `two` refers to"},
                    {"id": "one", "text": "The object `one` originally referred to"},
                    {"id": "both", "text": "Both objects"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": "Right: after reassignment, `one` points at the same object as `two`, and the mutation lands there.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "one": {
                    "feedback": "Not quite: `one = two;` changed the local copy before the mutation.",
                    "remediation": "Reassignment inside a method never changes the caller's variable.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "reassign-affects-caller",
                    "nextNodeId": "t12-passing",
                    "reexplainNodeId": "t12-passing-reexplain",
                },
                "both": {
                    "feedback": "Not quite: only the object `one` points to at mutation time changes.",
                    "remediation": "Trace the reference: after `one = two`, only `two`'s object is reachable from `one`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "mutation-affects-both",
                    "nextNodeId": "t12-passing",
                    "reexplainNodeId": "t12-passing-reexplain",
                },
            },
            "keywords": ["pass by value", "reference", "mutation", "reassignment", "heap", "stack"],
            "choiceExplanations": {
                "two": "Correct: the reference was copied, then reassigned.",
                "one": "Not quite: the original object is no longer referenced by `one`.",
                "both": "Not quite: only one object is mutated.",
            },
        },
        {
            "id": "t12-passing-reexplain",
            "kind": "reexplain",
            "conceptId": "parameter-passing",
            "title": "Breaking it down: reassignment vs mutation",
            "explanation": "`one = two` changes only the local reference. `one.setGPA(...)` follows the reference and mutates the object it now points to. For primitives there is nothing to follow: the copy is the value.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Separate the two actions",
                    "content": "Reassign: change which object the local variable names. Mutate: call a method that changes the object's state.",
                },
            ],
            "example": "`int i = 5; bump(i);` with `void bump(int n) { n++; }` leaves i = 5.",
            "question": {
                "prompt": "`int i = 5; void bump(int n) { n++; }` After `bump(i);`, what is `i`?",
                "choices": [
                    {"id": "five", "text": "5"},
                    {"id": "six", "text": "6"},
                ],
            },
            "outcomes": {
                "five": {
                    "feedback": "Right: the method changed only its copy.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "six": {
                    "feedback": "Not quite: primitives are copied by value.",
                    "remediation": "Changes to a primitive parameter never reach the caller.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "primitive-passes-reference",
                    "nextNodeId": None,
                },
            },
            "keywords": ["pass by value", "primitive"],
            "choiceExplanations": {
                "five": "Correct: the copy changed, not i.",
                "six": "Not quite: n is a copy.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t12.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t12", **enc}, f, ensure_ascii=False)
    print("cos201-java-t12 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
