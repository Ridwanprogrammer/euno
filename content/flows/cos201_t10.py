import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t10-stages",
    "foundation": {
        "title": "Foundation: solve the problem before coding it",
        "explanation": "A computer only helps once you know the method that takes the input to the answer. Problem solving has five stages, an algorithm is a finite, unambiguous, terminating sequence of instructions, and every algorithm is built from sequential, selection and iteration control flow.",
        "sections": [
            {
                "kind": "formal",
                "title": "The five stages",
                "content": "**Analysis**: what should it do, inputs and outputs? **Design**: the method (pseudocode, diagrams, formulas). **Implementation**: code it. **Testing**: normal and edge cases. **Deployment**: release it.",
            },
            {
                "kind": "concept",
                "title": "What makes an algorithm",
                "content": "No ambiguous instruction, no ambiguous next step, a finite number of instructions, and termination.",
            },
        ],
        "keywords": ["algorithm", "pseudocode", "analysis", "design", "implementation", "testing", "termination", "control flow"],
    },
    "nodes": [
        {
            "id": "t10-stages",
            "conceptId": "problem-solving-stages",
            "title": "Five stages, cheapest mistakes first",
            "explanation": "Analysis asks what the problem actually does and what the inputs and outputs are. Design produces the method: pseudocode, diagrams, formulas. Implementation codes it. Testing checks normal and edge cases. Deployment releases it. Most mistakes are cheaper to fix earlier in this list than later.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "What each stage produces",
                    "content": "Analysis -> a clear statement of the problem. Design -> a method. Implementation -> code. Testing -> evidence it works. Deployment -> a running system.",
                },
                {
                    "kind": "why",
                    "title": "Cost grows downstream",
                    "content": "A misread requirement found in analysis costs a conversation; found after deployment it costs a release.",
                },
            ],
            "example": "Writing code before deciding what the program should output is implementation without analysis.",
            "question": {
                "prompt": "Which stage produces the method (pseudocode, diagram or formula)?",
                "choices": [
                    {"id": "design", "text": "Design"},
                    {"id": "implementation", "text": "Implementation"},
                    {"id": "testing", "text": "Testing"},
                ],
            },
            "outcomes": {
                "design": {
                    "feedback": "Right: design is where the method is worked out.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-algorithm",
                },
                "implementation": {
                    "feedback": "Not quite: implementation turns an existing method into code.",
                    "remediation": "Work out the method in design first; then code it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "code-before-design",
                    "nextNodeId": "t10-stages",
                    "reexplainNodeId": "t10-stages-reexplain",
                },
                "testing": {
                    "feedback": "Not quite: testing checks a method that already exists.",
                    "remediation": "The method comes from design; testing evaluates it.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "test-is-design",
                    "nextNodeId": "t10-stages",
                    "reexplainNodeId": "t10-stages-reexplain",
                },
            },
            "keywords": ["analysis", "design", "implementation", "testing", "deployment"],
            "choiceExplanations": {
                "design": "Correct: method first.",
                "implementation": "Not quite: that is coding.",
                "testing": "Not quite: that is checking.",
            },
        },
        {
            "id": "t10-stages-reexplain",
            "kind": "reexplain",
            "conceptId": "problem-solving-stages",
            "title": "Breaking it down: what comes out of each stage?",
            "explanation": "Each stage has one product: analysis -> a clear problem statement, design -> a method, implementation -> code, testing -> evidence, deployment -> a running system. Ask which product you are making.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One product per stage",
                    "content": "If you are checking edge cases, you are testing. If you are deciding inputs and outputs, you are analyzing.",
                },
            ],
            "example": "Edge cases belong to testing, not to deployment.",
            "question": {
                "prompt": "In which stage do you check edge cases?",
                "choices": [
                    {"id": "testing", "text": "Testing"},
                    {"id": "deployment", "text": "Deployment"},
                ],
            },
            "outcomes": {
                "testing": {
                    "feedback": "Right: testing covers normal and edge cases.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-algorithm",
                },
                "deployment": {
                    "feedback": "Not quite: deployment releases the system; checking happens before.",
                    "remediation": "Test edge cases before deploying.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "test-after-deploy",
                    "nextNodeId": "t10-algorithm",
                },
            },
            "keywords": ["testing", "edge cases"],
            "choiceExplanations": {
                "testing": "Correct: that is the testing stage.",
                "deployment": "Not quite: release comes after.",
            },
        },
        {
            "id": "t10-algorithm",
            "conceptId": "algorithm-properties",
            "title": "What makes something an algorithm",
            "explanation": "An algorithm is a finite sequence of instructions that solves a problem. It must have no ambiguous instruction (each step has exactly one meaning), no ambiguous next step, a finite number of instructions, and termination: execution must halt. Pseudocode is an English-like notation you can later translate into Java.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Four requirements",
                    "content": "1. Each instruction has one meaning. 2. The next instruction is always clear. 3. The instruction list is finite. 4. Execution terminates.",
                },
                {
                    "kind": "why",
                    "title": "Why termination matters",
                    "content": "A procedure that never halts never produces an answer, so it does not solve the problem.",
                },
            ],
            "example": "`while (true) { }` has unambiguous steps but never terminates, so it is not an algorithm.",
            "question": {
                "prompt": "Which requirement says execution must halt?",
                "choices": [
                    {"id": "termination", "text": "Termination"},
                    {"id": "finite", "text": "Finite number of instructions"},
                    {"id": "unambiguous", "text": "No ambiguous instruction"},
                ],
            },
            "outcomes": {
                "termination": {
                    "feedback": "Right: termination means a run ends.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-control",
                },
                "finite": {
                    "feedback": "Not quite: a short list of instructions can still loop forever.",
                    "remediation": "Finiteness of the description and termination of the run are different properties.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "finiteness-vs-termination",
                    "nextNodeId": "t10-algorithm",
                    "reexplainNodeId": "t10-algorithm-reexplain",
                },
                "unambiguous": {
                    "feedback": "Not quite: unambiguity is about one clear meaning per step.",
                    "remediation": "Termination is the property that execution stops.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "unambiguous-vs-termination",
                    "nextNodeId": "t10-algorithm",
                    "reexplainNodeId": "t10-algorithm-reexplain",
                },
            },
            "keywords": ["algorithm", "termination", "unambiguous", "finite", "pseudocode"],
            "choiceExplanations": {
                "termination": "Correct: halting.",
                "finite": "Not quite: that is about the description.",
                "unambiguous": "Not quite: that is about meaning.",
            },
        },
        {
            "id": "t10-algorithm-reexplain",
            "kind": "reexplain",
            "conceptId": "algorithm-properties",
            "title": "Breaking it down: two different finiteness ideas",
            "explanation": "A finite number of instructions means the algorithm's description is short. Termination means any run of it stops. A 20-instruction algorithm can still run forever if it loops.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Description vs run",
                    "content": "Finite instructions: count the lines. Termination: does execution ever stop?",
                },
            ],
            "example": "`while (true) { x++; }` has two instructions and never terminates.",
            "question": {
                "prompt": "A procedure has 20 unambiguous instructions but its loop never ends. Which property does it violate?",
                "choices": [
                    {"id": "termination", "text": "Termination"},
                    {"id": "finite", "text": "Finite number of instructions"},
                ],
            },
            "outcomes": {
                "termination": {
                    "feedback": "Right: the list is finite; the run is not.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-control",
                },
                "finite": {
                    "feedback": "Not quite: 20 instructions is a finite list.",
                    "remediation": "The violated property is termination of execution.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "finiteness-vs-termination",
                    "nextNodeId": "t10-control",
                },
            },
            "keywords": ["termination", "finite"],
            "choiceExplanations": {
                "termination": "Correct: the run never halts.",
                "finite": "Not quite: the description is finite.",
            },
        },
        {
            "id": "t10-control",
            "conceptId": "control-flow",
            "title": "Three control-flow patterns",
            "explanation": "Every algorithm is built from three flow patterns. Sequential: instructions run one after another; assignment statements and method calls are the basic sequential statements. Selection: choose between paths with `if`, `if/else` or `switch`. Iteration: repeat with `while`, `for` or `do/while`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Pattern and keywords",
                    "content": "**Sequential**: `x = x + 1;` **Selection**: `if`, `if/else`, `switch`. **Iteration**: `while`, `for`, `do/while`.",
                },
                {
                    "kind": "why",
                    "title": "Three is enough",
                    "content": "Any algorithm can be expressed with sequence, selection and iteration.",
                },
            ],
            "example": "`if` picks a branch; `for` repeats a block.",
            "question": {
                "prompt": "`switch` implements which control-flow pattern?",
                "choices": [
                    {"id": "selection", "text": "Selection"},
                    {"id": "iteration", "text": "Iteration"},
                    {"id": "sequential", "text": "Sequential"},
                ],
            },
            "outcomes": {
                "selection": {
                    "feedback": "Right: switch chooses among cases.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-distance",
                },
                "iteration": {
                    "feedback": "Not quite: switch does not repeat anything.",
                    "remediation": "Selection chooses a path; iteration repeats one.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "switch-is-iteration",
                    "nextNodeId": "t10-control",
                    "reexplainNodeId": "t10-control-reexplain",
                },
                "sequential": {
                    "feedback": "Not quite: a switch jumps to one case, not straight through.",
                    "remediation": "Switch is selection among alternatives.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "switch-is-sequential",
                    "nextNodeId": "t10-control",
                    "reexplainNodeId": "t10-control-reexplain",
                },
            },
            "keywords": ["sequential", "selection", "iteration", "if", "switch", "while"],
            "choiceExplanations": {
                "selection": "Correct: choose a case.",
                "iteration": "Not quite: no repetition.",
                "sequential": "Not quite: it branches.",
            },
        },
        {
            "id": "t10-control-reexplain",
            "kind": "reexplain",
            "conceptId": "control-flow",
            "title": "Breaking it down: match the keyword",
            "explanation": "Branching keywords (`if`, `switch`) select. Repeating keywords (`while`, `for`, `do/while`) iterate. Plain statements sequence.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Ask: does it repeat?",
                    "content": "If a block can run more than once, it is iteration. If exactly one path is chosen, it is selection.",
                },
            ],
            "example": "`for (int i = 0; i < 3; i++) { ... }` runs the block three times.",
            "question": {
                "prompt": "Which keyword repeats a block?",
                "choices": [
                    {"id": "for", "text": "`for`"},
                    {"id": "ifelse", "text": "`if/else`"},
                ],
            },
            "outcomes": {
                "for": {
                    "feedback": "Right: `for` is iteration.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-distance",
                },
                "ifelse": {
                    "feedback": "Not quite: `if/else` chooses one branch.",
                    "remediation": "Use a loop (`while`, `for`, `do/while`) to repeat.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "selection-iteration-mix",
                    "nextNodeId": "t10-distance",
                },
            },
            "keywords": ["iteration", "selection"],
            "choiceExplanations": {
                "for": "Correct: a loop.",
                "ifelse": "Not quite: that is selection.",
            },
        },
        {
            "id": "t10-distance",
            "conceptId": "worked-example-distance",
            "title": "Worked example: distance between two points",
            "explanation": r"Given $(x_1,y_1)$ and $(x_2,y_2)$, the distance is $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. First write the method in pseudocode, then translate it: compute $dx$ and $dy$, add their squares, take the square root.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Pseudocode then Java",
                    "content": """```
get x1, y1, x2, y2
dx = x2 - x1
dy = y2 - y1
distance = sqrt(dx*dx + dy*dy)
print distance
```
```java
double dist = Math.sqrt(Math.pow(x2 - x1, 2) + Math.pow(y2 - y1, 2));
```""",
                },
                {
                    "kind": "notation",
                    "title": "The formula",
                    "content": r"$d=\sqrt{dx^2+dy^2}$ where $dx=x_2-x_1$ and $dy=y_2-y_1$.",
                },
            ],
            "example": "From (0,0) to (3,4): dx = 3, dy = 4, d = 5.",
            "question": {
                "prompt": "What is the distance between (0,0) and (3,4)?",
                "choices": [
                    {"id": "five", "text": "5"},
                    {"id": "seven", "text": "7"},
                    {"id": "twentyfive", "text": "25"},
                ],
            },
            "outcomes": {
                "five": {
                    "feedback": "Right: sqrt(9 + 16) = 5.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-heron",
                },
                "seven": {
                    "feedback": "Not quite: 7 is 3 + 4, the sum of the coordinates.",
                    "remediation": "Square each difference, add, then take the square root.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "distance-sum",
                    "nextNodeId": "t10-distance",
                    "reexplainNodeId": "t10-distance-reexplain",
                },
                "twentyfive": {
                    "feedback": "Not quite: 25 is the sum of squares before the square root.",
                    "remediation": "The last step is sqrt: sqrt(25) = 5.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "distance-no-sqrt",
                    "nextNodeId": "t10-distance",
                    "reexplainNodeId": "t10-distance-reexplain",
                },
            },
            "keywords": ["distance", "Math.sqrt", "Math.pow", "pseudocode"],
            "choiceExplanations": {
                "five": "Correct: sqrt(25).",
                "seven": "Not quite: that is dx + dy.",
                "twentyfive": "Not quite: that is dx^2 + dy^2.",
            },
        },
        {
            "id": "t10-distance-reexplain",
            "kind": "reexplain",
            "conceptId": "worked-example-distance",
            "title": "Breaking it down: sum of squares, then square root",
            "explanation": "Work inside out: subtract to get $dx$ and $dy$, square each, add, then take the square root.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Order of operations",
                    "content": r"$dx=3$, $dy=4$: $dx^2+dy^2=9+16=25$, then $\sqrt{25}=5$.",
                },
            ],
            "example": "Skipping the square root is the most common slip.",
            "question": {
                "prompt": r"With dx = 3 and dy = 4, what is $dx^2 + dy^2$?",
                "choices": [
                    {"id": "twentyfive", "text": "25"},
                    {"id": "seven", "text": "7"},
                ],
            },
            "outcomes": {
                "twentyfive": {
                    "feedback": "Right: 9 + 16 = 25.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t10-heron",
                },
                "seven": {
                    "feedback": "Not quite: square before adding.",
                    "remediation": "3^2 + 4^2 = 9 + 16 = 25.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "distance-sum",
                    "nextNodeId": "t10-heron",
                },
            },
            "keywords": ["distance", "sum of squares"],
            "choiceExplanations": {
                "twentyfive": "Correct: 9 + 16.",
                "seven": "Not quite: 3 + 4.",
            },
        },
        {
            "id": "t10-heron",
            "conceptId": "worked-example-heron",
            "title": "Worked example: Heron's formula, read critically",
            "explanation": r"For sides $a$, $b$, $c$: $s=\frac{a+b+c}{2}$ and $area=\sqrt{s(s-a)(s-b)(s-c)}$. In Java, declare `s` before using it. The lecture version assigns `s` without declaring it, so it would not compile. Reading code critically is part of problem solving.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The formula in code",
                    "content": """```java
double s = (a + b + c) / 2.0;   // declare before use
double area = Math.sqrt(s * (s - a) * (s - b) * (s - c));
```""",
                },
                {
                    "kind": "why",
                    "title": "The bug to notice",
                    "content": "`s = (a + b + c) / 2.0;` without `double` is an assignment to an undeclared variable: a compile error.",
                },
            ],
            "example": r"For 3-4-5: $s=6$ and $area=\sqrt{6\cdot3\cdot2\cdot1}=6$.",
            "question": {
                "prompt": "For a 3-4-5 triangle, what are s and the area?",
                "choices": [
                    {"id": "sixsix", "text": "s = 6, area = 6"},
                    {"id": "twelve", "text": "s = 12, area = 6"},
                    {"id": "thirtysix", "text": "s = 6, area = 36"},
                ],
            },
            "outcomes": {
                "sixsix": {
                    "feedback": "Right: s = 12/2 = 6 and the area is sqrt(36) = 6.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "twelve": {
                    "feedback": "Not quite: 12 is the perimeter; s is half of it.",
                    "remediation": "Divide the perimeter by 2: s = (a + b + c) / 2.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "heron-perimeter",
                    "nextNodeId": "t10-heron",
                    "reexplainNodeId": "t10-heron-reexplain",
                },
                "thirtysix": {
                    "feedback": "Not quite: 36 is the product inside the square root.",
                    "remediation": "Take the square root at the end: sqrt(36) = 6.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "heron-no-sqrt",
                    "nextNodeId": "t10-heron",
                    "reexplainNodeId": "t10-heron-reexplain",
                },
            },
            "keywords": ["Heron", "semi-perimeter", "Math.sqrt", "compile error"],
            "choiceExplanations": {
                "sixsix": "Correct: s = 6, area = 6.",
                "twelve": "Not quite: that is the perimeter.",
                "thirtysix": "Not quite: sqrt was skipped.",
            },
        },
        {
            "id": "t10-heron-reexplain",
            "kind": "reexplain",
            "conceptId": "worked-example-heron",
            "title": "Breaking it down: s is half the perimeter",
            "explanation": r"$s$ is the semi-perimeter: add the sides, divide by 2. Then the area multiplies four factors and takes the square root.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Compute s first",
                    "content": r"$s=\frac{a+b+c}{2}$. For 6, 8, 10: $s=12$.",
                },
            ],
            "example": r"Then $area=\sqrt{12\cdot6\cdot4\cdot2}$.",
            "question": {
                "prompt": "For sides 6, 8, 10, what is s?",
                "choices": [
                    {"id": "twelve", "text": "12"},
                    {"id": "twentyfour", "text": "24"},
                ],
            },
            "outcomes": {
                "twelve": {
                    "feedback": "Right: (6 + 8 + 10) / 2 = 12.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "twentyfour": {
                    "feedback": "Not quite: 24 is the perimeter.",
                    "remediation": "s is half the perimeter.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "heron-perimeter",
                    "nextNodeId": None,
                },
            },
            "keywords": ["semi-perimeter"],
            "choiceExplanations": {
                "twelve": "Correct: half of 24.",
                "twentyfour": "Not quite: that is the full perimeter.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t10.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t10", **enc}, f, ensure_ascii=False)
    print("cos201-java-t10 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
