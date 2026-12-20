import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t9-languages",
    "foundation": {
        "title": "Foundation: languages, paradigms, and the Java platform",
        "explanation": "A CPU executes only its own machine language: a sequence of zeros and ones. Every other language exists for the human writing the program, and a translator bridges the gap. Java is a high-level, object-oriented language whose compiler produces bytecode, which each machine's JVM interprets.",
        "sections": [
            {
                "kind": "formal",
                "title": "Three language families",
                "content": "**Machine language**: binary codes for one CPU family. **Assembly**: mnemonics, still one CPU family. **High-level** (Java, C, Python): English-like, portable, but needs translation.",
            },
            {
                "kind": "concept",
                "title": "Java's route to the CPU",
                "content": "`Hello.java` --javac--> `Hello.class` (bytecode) --JVM--> executes on any machine with a JVM.",
            },
        ],
        "keywords": ["machine language", "assembly", "high-level language", "paradigm", "compiler", "interpreter", "bytecode", "JVM"],
    },
    "nodes": [
        {
            "id": "t9-languages",
            "conceptId": "language-families",
            "title": "Machine, assembly, high-level",
            "explanation": "The CPU executes only machine language: binary codes for one CPU family. Assembly is mnemonics such as `MOV AX, var1`, still one instruction per machine instruction and still tied to a CPU family. High-level languages are English-like (Java, C, Python): portable and programmer-friendly, but they need translation and are less efficient than hand-written machine code.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Trade-offs",
                    "content": "**Machine**: fastest, no translation, not portable, not human-friendly. **Assembly**: very fast, one statement maps to one machine instruction, still CPU-specific and slow to write. **High-level**: portable and readable, but needs a translator and is less efficient than hand-written machine code.",
                },
                {
                    "kind": "concept",
                    "title": "An HLL has two parts",
                    "content": "A set of primitives and grammar rules, plus a translator that turns it into something the machine can run.",
                },
            ],
            "example": "`int x = 3;` (high-level) -> `MOV AX, 3` (assembly) -> opcode bytes (machine language).",
            "question": {
                "prompt": "Which language family is portable across different CPU families?",
                "choices": [
                    {"id": "hll", "text": "High-level language"},
                    {"id": "asm", "text": "Assembly language"},
                    {"id": "machine", "text": "Machine language"},
                ],
            },
            "outcomes": {
                "hll": {
                    "feedback": "Right: the same source can be translated for each target.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-paradigms",
                },
                "asm": {
                    "feedback": "Not quite: assembly is still tied to one CPU family.",
                    "remediation": "Portability comes from a high-level language plus a translator for each target.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "assembly-portable",
                    "nextNodeId": "t9-languages",
                    "reexplainNodeId": "t9-languages-reexplain",
                },
                "machine": {
                    "feedback": "Not quite: machine language is specific to one CPU family.",
                    "remediation": "High-level source is portable; the translator adapts it per machine.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "machine-portable",
                    "nextNodeId": "t9-languages",
                    "reexplainNodeId": "t9-languages-reexplain",
                },
            },
            "keywords": ["machine language", "assembly", "high-level", "portable"],
            "choiceExplanations": {
                "hll": "Correct: translated per target.",
                "asm": "Not quite: CPU-specific mnemonics.",
                "machine": "Not quite: one CPU family only.",
            },
        },
        {
            "id": "t9-languages-reexplain",
            "kind": "reexplain",
            "conceptId": "language-families",
            "title": "Breaking it down: who is each level for?",
            "explanation": "Machine language is what the CPU understands. Assembly is a human-readable spelling of it, one-to-one. A high-level language is written for people first and translated for the machine.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One-to-one vs one-to-many",
                    "content": "One assembly statement maps to exactly one machine instruction. One high-level statement may become many machine instructions.",
                },
            ],
            "example": "`MOV AX, 3` is assembly; the matching opcode bytes are machine language.",
            "question": {
                "prompt": "One assembly instruction corresponds to how many machine instructions?",
                "choices": [
                    {"id": "one", "text": "Exactly one"},
                    {"id": "many", "text": "Many, chosen by the assembler"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": "Right: the assembler is essentially a one-to-one translation.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-paradigms",
                },
                "many": {
                    "feedback": "Not quite: an assembler does not expand one mnemonic into many instructions.",
                    "remediation": "Assembly is a readable spelling of machine instructions, one for one.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "assembly-macro",
                    "nextNodeId": "t9-paradigms",
                },
            },
            "keywords": ["assembly", "assembler"],
            "choiceExplanations": {
                "one": "Correct: one-to-one.",
                "many": "Not quite: that is what a compiler can do.",
            },
        },
        {
            "id": "t9-paradigms",
            "conceptId": "paradigms",
            "title": "A paradigm is an approach, not a language",
            "explanation": "A programming paradigm is a style of solving programming problems. One paradigm can be supported by many languages, and one language can borrow from several. Imperative/procedural: a sequence of statements that keep changing memory (C, FORTRAN, Pascal, COBOL). Object-oriented: objects communicating by messages (Java, C#, Smalltalk). Functional: functions calling each other (Haskell, ML). Logic: facts and inference rules (Prolog). No paradigm is best.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Four styles",
                    "content": "**Imperative/procedural**: efficient, close to hardware, harder to parallelize. **Object-oriented**: conceptually simple and productive, steep initial curve. **Functional**: clean syntax, easy to reason about, awkward for I/O. **Logic**: concise for some problems, slow and hard to debug at scale.",
                },
                {
                    "kind": "why",
                    "title": "Languages mix styles",
                    "content": "Java is mainly object-oriented but borrows functional ideas (for example lambdas).",
                },
            ],
            "example": "A Prolog program is facts plus a query; a Java program is classes and objects.",
            "question": {
                "prompt": "A program is a set of facts and inference rules, and the system proves what you ask. Which paradigm is that?",
                "choices": [
                    {"id": "logic", "text": "Logic"},
                    {"id": "oo", "text": "Object-oriented"},
                    {"id": "imperative", "text": "Imperative"},
                ],
            },
            "outcomes": {
                "logic": {
                    "feedback": "Right: facts plus inference rules is the logic paradigm.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-translators",
                },
                "oo": {
                    "feedback": "Not quite: objects send messages, but this program is rules and facts.",
                    "remediation": "Facts plus inference rules is the logic paradigm, as in Prolog.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "paradigm-mislabel-oo",
                    "nextNodeId": "t9-paradigms",
                    "reexplainNodeId": "t9-paradigms-reexplain",
                },
                "imperative": {
                    "feedback": "Not quite: imperative programs are sequences of statements changing memory.",
                    "remediation": "Declarative facts and rules describe the logic paradigm.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "paradigm-mislabel-imperative",
                    "nextNodeId": "t9-paradigms",
                    "reexplainNodeId": "t9-paradigms-reexplain",
                },
            },
            "keywords": ["paradigm", "imperative", "object-oriented", "functional", "logic"],
            "choiceExplanations": {
                "logic": "Correct: rules and facts.",
                "oo": "Not quite: no objects here.",
                "imperative": "Not quite: no statement sequence.",
            },
        },
        {
            "id": "t9-paradigms-reexplain",
            "kind": "reexplain",
            "conceptId": "paradigms",
            "title": "Breaking it down: match the shape to the style",
            "explanation": "Ask what the program is made of: statements changing memory (imperative), objects sending messages (object-oriented), functions calling functions (functional), or facts and rules (logic).",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One question",
                    "content": "What is the main building block: statements, objects, functions, or rules?",
                },
            ],
            "example": "`for` loops updating an array: imperative. Classes with methods: object-oriented.",
            "question": {
                "prompt": "Which paradigm is Java usually classified under?",
                "choices": [
                    {"id": "oo", "text": "Object-oriented"},
                    {"id": "functional", "text": "Functional"},
                ],
            },
            "outcomes": {
                "oo": {
                    "feedback": "Right: classes and objects are Java's core.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-translators",
                },
                "functional": {
                    "feedback": "Not quite: Java borrows functional ideas, but its core style is object-oriented.",
                    "remediation": "A paradigm is a style, and Java's primary style is objects sending messages.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "paradigm-language-mixup",
                    "nextNodeId": "t9-translators",
                },
            },
            "keywords": ["paradigm", "Java"],
            "choiceExplanations": {
                "oo": "Correct: Java is object-oriented.",
                "functional": "Not quite: that is Haskell's home.",
            },
        },
        {
            "id": "t9-translators",
            "conceptId": "translators",
            "title": "Assemblers, compilers, interpreters",
            "explanation": "An assembler translates assembly into machine language. A compiler translates a whole high-level program into machine language or intermediate code before running; it can optimize, so compiled code is usually fast. An interpreter translates and executes one instruction at a time, repeating the work, so it is slower. Some languages are compiled, some interpreted, and some both.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Who translates what",
                    "content": "**Assembler**: assembly -> machine language. **Compiler**: whole HLL program -> machine/intermediate code before running. **Interpreter**: translate and execute one instruction at a time.",
                },
                {
                    "kind": "why",
                    "title": "Java does both",
                    "content": "`javac` compiles source to bytecode; the JVM then interprets (and may JIT-compile) that bytecode.",
                },
            ],
            "example": "A compiled program pays translation once; an interpreted one pays it on every run.",
            "question": {
                "prompt": "What is the main difference between a compiler and an interpreter?",
                "choices": [
                    {"id": "compiler", "text": "A compiler translates the whole program before running; an interpreter translates and runs piece by piece"},
                    {"id": "speed", "text": "An interpreter is faster because it translates only once"},
                    {"id": "assembler", "text": "An assembler translates high-level code"},
                ],
            },
            "outcomes": {
                "compiler": {
                    "feedback": "Right: whole-program translation before execution vs step-by-step.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-bytecode",
                },
                "speed": {
                    "feedback": "Not quite: the interpreter repeats translation on every run.",
                    "remediation": "Compile once, run many: that is the compiler's advantage.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "interpreter-faster",
                    "nextNodeId": "t9-translators",
                    "reexplainNodeId": "t9-translators-reexplain",
                },
                "assembler": {
                    "feedback": "Not quite: an assembler works on assembly, not high-level code.",
                    "remediation": "The compiler is the HLL translator; the assembler handles mnemonics.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "assembler-hll",
                    "nextNodeId": "t9-translators",
                    "reexplainNodeId": "t9-translators-reexplain",
                },
            },
            "keywords": ["assembler", "compiler", "interpreter", "translation"],
            "choiceExplanations": {
                "compiler": "Correct: before vs during execution.",
                "speed": "Not quite: repeated work makes interpreters slower.",
                "assembler": "Not quite: assemblers handle assembly.",
            },
        },
        {
            "id": "t9-translators-reexplain",
            "kind": "reexplain",
            "conceptId": "translators",
            "title": "Breaking it down: when does translation happen?",
            "explanation": "A compiler pays the translation cost once, before execution. An interpreter pays it again on every run, instruction by instruction.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Once vs every time",
                    "content": "Compiler: translate all, then run. Interpreter: translate a step, run it, repeat.",
                },
            ],
            "example": "Run the same script twice: the interpreter re-translates both times.",
            "question": {
                "prompt": "Which translator repeats its translation work on every run?",
                "choices": [
                    {"id": "interpreter", "text": "The interpreter"},
                    {"id": "compiler", "text": "The compiler"},
                ],
            },
            "outcomes": {
                "interpreter": {
                    "feedback": "Right: it translates as it executes.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-bytecode",
                },
                "compiler": {
                    "feedback": "Not quite: a compiler produces output once, then you run that output.",
                    "remediation": "The interpreter is the one doing repeated translation.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "interpreter-faster",
                    "nextNodeId": "t9-bytecode",
                },
            },
            "keywords": ["interpreter", "compiler"],
            "choiceExplanations": {
                "interpreter": "Correct: repeated work.",
                "compiler": "Not quite: translate once, run many.",
            },
        },
        {
            "id": "t9-bytecode",
            "conceptId": "bytecode-jvm",
            "title": "Bytecode plus a JVM makes Java portable",
            "explanation": "A traditional compiler targets one processor family, so its output is not portable. A Java compiler produces bytecode: a binary intermediate language that is the same on every computer. Each machine runs its own JVM, an interpreter for that bytecode. Compile once, run anywhere a JVM exists. Java advertises itself as simple, object-oriented, secure, architecture-neutral, and suited to networked applications.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The chain",
                    "content": """```java
// Hello.java  --javac-->  Hello.class (bytecode)  --JVM-->  runs
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, Euno!");
    }
}
```""",
                },
                {
                    "kind": "why",
                    "title": "Portability lives in the JVM",
                    "content": "Bytecode is not native machine code. Each platform's JVM knows how to execute it on that platform.",
                },
            ],
            "example": "The same `Hello.class` runs on x86 and ARM because each has a JVM.",
            "question": {
                "prompt": "Why can the same Java bytecode run on different machines?",
                "choices": [
                    {"id": "jvm", "text": "Each machine has a JVM that interprets the same bytecode"},
                    {"id": "native", "text": "Bytecode is native machine language for every CPU"},
                    {"id": "x86", "text": "The compiler emits x86 machine code"},
                ],
            },
            "outcomes": {
                "jvm": {
                    "feedback": "Right: the JVM adapts bytecode to the machine.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-program",
                },
                "native": {
                    "feedback": "Not quite: bytecode is an intermediate language, not machine code.",
                    "remediation": "The JVM translates bytecode for the local CPU.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bytecode-is-machine-language",
                    "nextNodeId": "t9-bytecode",
                    "reexplainNodeId": "t9-bytecode-reexplain",
                },
                "x86": {
                    "feedback": "Not quite: `javac` targets the JVM, not one CPU.",
                    "remediation": "Java compiles to bytecode; the JVM handles the CPU-specific step.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "java-compiles-native",
                    "nextNodeId": "t9-bytecode",
                    "reexplainNodeId": "t9-bytecode-reexplain",
                },
            },
            "keywords": ["bytecode", "JVM", "portable", "javac"],
            "choiceExplanations": {
                "jvm": "Correct: the JVM is the adapter.",
                "native": "Not quite: bytecode is intermediate.",
                "x86": "Not quite: javac is not a native compiler.",
            },
        },
        {
            "id": "t9-bytecode-reexplain",
            "kind": "reexplain",
            "conceptId": "bytecode-jvm",
            "title": "Breaking it down: what does javac produce?",
            "explanation": "`javac` does not produce native machine code for your CPU. It produces class files of bytecode, which the JVM then executes.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two steps, two tools",
                    "content": "`javac` : source -> bytecode. `java` : starts the JVM, which runs the bytecode.",
                },
            ],
            "example": "`javac Hello.java` creates `Hello.class`.",
            "question": {
                "prompt": "What does `javac Hello.java` produce?",
                "choices": [
                    {"id": "class", "text": "`Hello.class`, containing bytecode"},
                    {"id": "exe", "text": "A native executable for this CPU"},
                ],
            },
            "outcomes": {
                "class": {
                    "feedback": "Right: a class file of bytecode.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t9-program",
                },
                "exe": {
                    "feedback": "Not quite: native code is not javac's output.",
                    "remediation": "javac emits bytecode; the JVM turns it into machine execution.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "java-compiles-native",
                    "nextNodeId": "t9-program",
                },
            },
            "keywords": ["javac", "class file"],
            "choiceExplanations": {
                "class": "Correct: bytecode in a .class file.",
                "exe": "Not quite: that is a native compiler.",
            },
        },
        {
            "id": "t9-program",
            "conceptId": "java-program-shape",
            "title": "The shape of a Java program",
            "explanation": "A Java program is a class with a `main` method. `class Hello` defines the program unit and the file is usually `Hello.java`. `main` is the entry point the JVM looks for. `String[] args` carries command-line arguments. `System.out.println` prints a line.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Hello, Euno",
                    "content": """```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, Euno!");
    }
}
```""",
                },
                {
                    "kind": "concept",
                    "title": "Read the signature",
                    "content": "`public`: callable from outside. `static`: no object needed. `void`: returns nothing. `main`: the name the JVM looks for. `String[] args`: command-line arguments.",
                },
            ],
            "example": "`java Hello one two` puts `one` and `two` into `args`.",
            "question": {
                "prompt": "Which method does the JVM look for as the entry point?",
                "choices": [
                    {"id": "main", "text": "`public static void main(String[] args)`"},
                    {"id": "start", "text": "Any method named `start`"},
                    {"id": "constructor", "text": "The class constructor"},
                ],
            },
            "outcomes": {
                "main": {
                    "feedback": "Right: that exact signature is the entry point.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "start": {
                    "feedback": "Not quite: the JVM looks for `main`, not `start`.",
                    "remediation": "Use the exact `main` signature; other method names are not entry points.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "entry-point-any-method",
                    "nextNodeId": "t9-program",
                    "reexplainNodeId": "t9-program-reexplain",
                },
                "constructor": {
                    "feedback": "Not quite: constructors build objects; the JVM enters through `main`.",
                    "remediation": "Execution starts at `main`; constructors run only when objects are created.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "entry-point-constructor",
                    "nextNodeId": "t9-program",
                    "reexplainNodeId": "t9-program-reexplain",
                },
            },
            "keywords": ["main", "class", "args", "System.out.println"],
            "choiceExplanations": {
                "main": "Correct: the standard entry point.",
                "start": "Not quite: no such convention.",
                "constructor": "Not quite: objects, not entry.",
            },
        },
        {
            "id": "t9-program-reexplain",
            "kind": "reexplain",
            "conceptId": "java-program-shape",
            "title": "Breaking it down: read the signature",
            "explanation": "Each word in `public static void main(String[] args)` has a job: visibility, no instance needed, no return value, the name, and the command-line arguments.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Word by word",
                    "content": "`public` open | `static` class-level | `void` nothing returned | `main` name | `String[] args` arguments.",
                },
            ],
            "example": "`java Hello a b` gives `args[0] = \"a\"` and `args[1] = \"b\"`.",
            "question": {
                "prompt": "What does `String[] args` carry?",
                "choices": [
                    {"id": "args", "text": "Command-line arguments"},
                    {"id": "out", "text": "The program's output text"},
                ],
            },
            "outcomes": {
                "args": {
                    "feedback": "Right: arguments passed when the program is launched.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "out": {
                    "feedback": "Not quite: output goes through `System.out`; `args` is input.",
                    "remediation": "`args` holds the command-line arguments; printing writes to `System.out`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "args-is-output",
                    "nextNodeId": None,
                },
            },
            "keywords": ["args", "command line"],
            "choiceExplanations": {
                "args": "Correct: input arguments.",
                "out": "Not quite: that is System.out.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t9.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t9", **enc}, f, ensure_ascii=False)
    print("cos201-java-t9 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
