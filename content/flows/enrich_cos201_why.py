"""Add a 'start here / mental model / why / real-world analogy' layer to COS 201.

For every COS 201 Java topic this script:
- inserts a "Start here" introduction at the top of the topic notes, and
- enriches the lesson foundation (explanation + first sections) with what the
  topic is about, a real-world analogy, and a deeper explanation of why it works
  that way.

The script is idempotent: if the Start here marker or analogy section already
exists, it leaves that part unchanged.
"""
import json
import os
import sys

from flowlib import encode, validate

HERE = os.path.dirname(os.path.abspath(__file__))

# topic index -> {"notes": markdown block, "explanation": text to append,
#                 "sections": [(kind, title, content), ...]}
ENRICH = {}

ENRICH[1] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Every Java program does three simple things: it stores values, combines them, and decides which instructions run. This topic gives you those three building blocks (variables and types, expressions, and control flow) before you write larger programs.

**Real-world analogy.** Think of a kitchen. Variables are labelled containers on the shelf; a type is the shape of the container (a bottle for liquid, a basket for vegetables) so you do not pour water into a flour bag. Expressions are the recipe steps that combine ingredients, and control flow is the recipe's "if the dough is too dry, add water" and "repeat mixing until smooth" instructions. The compiler is the head chef who checks your plan before cooking starts.

**Why it works this way.** Java is statically typed so the compiler can catch mismatched values early, while control flow lets a program respond to different inputs instead of running one fixed list of statements. Loops avoid repeating the same lines by hand, and understanding these pieces makes every later topic easier to read.
""",
    "explanation": "\n\n**Mental model:** a program is a kitchen — variables are labelled containers, types are container shapes, and control flow is the recipe's decisions and repetitions. **Why:** static types catch wrong values before the program runs, and control flow lets one program handle many situations.",
    "sections": [
        ("concept", "What this is about",
         "A Java program stores values in named variables, combines them with operators, and chooses which statements run. Those three pieces are the foundation of every program, no matter how large it later becomes."),
        ("concept", "Real-world analogy",
         "Variables are labelled kitchen containers, types describe what fits inside each container, expressions are recipe steps that combine ingredients, and `if`/loops are the recipe's \"if dry, add water\" and \"repeat until smooth\" instructions. The compiler is the head chef checking the plan before cooking."),
        ("why", "Why it works this way",
         "Java checks types before running so mistakes such as storing text in an `int` are caught early. Branches let a program react to different inputs, and loops repeat work without duplicating code. Once you see a program as data + decisions + repetition, later syntax is much less mysterious."),
    ],
}

ENRICH[2] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** A class is Java's way of describing a new kind of thing by bundling what it knows (fields) and what it can do (methods); an object is one real instance of that description.

**Real-world analogy.** A class is a cookie cutter or an architect's blueprint, and an object is an actual cookie or house made from it. An ATM is a good model of **encapsulation**: you press buttons on the outside, but the cash drawer is locked inside. A **constructor** is the registration form filled in when an account is opened, and `this` means "this particular object's own field".

**Why it works this way.** Without classes, related data and behaviour would be scattered across separate variables and functions. Bundling them lets each object protect its own rules (`private` fields plus validation in setters), while **references** let several variables share one object. Constructors guarantee that an object starts in a valid state before anyone can use it.
""",
    "explanation": "\n\n**Mental model:** a class is a blueprint or cookie cutter; an object is one thing made from it. **Why:** bundling state with behaviour lets an object guard its own rules, and a constructor makes sure it starts valid.",
    "sections": [
        ("concept", "What this is about",
         "A class describes a kind of thing by combining fields (its state) and methods (its behaviour). Creating an object with `new` gives you one concrete instance with its own field values."),
        ("concept", "Real-world analogy",
         "The class is an architect's blueprint; objects are the houses built from it. Encapsulation works like an ATM: the buttons let you do allowed operations while the cash drawer stays locked inside. A reference is a house address copied onto a note — two notes with the same address point to the same house."),
        ("why", "Why it works this way",
         "Data and the operations that protect it belong together: if anyone could change a field directly, invalid values would slip in. Constructors centralise starting rules, and private fields with public methods keep every later change checkable. That is why Java programmers model real things as classes instead of loose variables."),
    ],
}

ENRICH[3] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Inheritance lets one class reuse and specialise another class's contract; polymorphism lets a single call work correctly for different kinds of objects at runtime.

**Real-world analogy.** Think of a shop that accepts payments. The counter only says "pay", yet cash, a bank card and a transfer each settle the payment in their own way. Each payment type **inherits** the contract "can pay" and **overrides** the details. Inheritance is like family resemblance: children inherit traits and may add their own; polymorphism is the cashier not needing to know which exact payment type you chose.

**Why it works this way.** Writing separate code for every subtype would duplicate logic and break whenever a new type arrives. A common parent type plus dynamic dispatch lets callers depend on the contract instead of the implementation. The contract must stay honest (Liskov substitution): a subtype may do the job differently, but must not break what the caller was promised.
""",
    "explanation": "\n\n**Mental model:** inheritance shares a contract down a family tree; polymorphism lets one request be answered differently by each subtype. **Why:** callers can depend on the parent's promise while new subtypes plug in without rewriting caller code.",
    "sections": [
        ("concept", "What this is about",
         "A subtype (`extends`) inherits fields and methods from a parent and may add or override behaviour. Polymorphism means a variable of the parent type can hold a child object and the child's overridden method runs at runtime."),
        ("concept", "Real-world analogy",
         "A card reader accepts cash, a card or a transfer through the same \"pay\" button; each payment type handles the request its own way. A parent class is the shared contract, and each subclass is a specialist that keeps the promise while changing the details."),
        ("why", "Why it works this way",
         "Without a shared contract, a program would need special-case `if` checks for every subtype, and adding a new subtype would touch many files. Dynamic dispatch lets the object decide which implementation to run, which makes programs extensible. Liskov substitution exists because callers rely on the parent's promise — a subtype that breaks it makes polymorphism unsafe."),
    ],
}

ENRICH[4] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Aggregation and composition describe two ways one object can "have" another object, differing in who controls the part's lifetime.

**Real-world analogy.** A university **has** students, but closing one department does not delete its students — they still exist elsewhere; that is aggregation. A house **has** rooms: if the house is demolished, its rooms do not survive on their own; that is composition. Think of a team and its players (players can move to another team) versus an order and its order-lines (the lines are meaningless without the order).

**Why it works this way.** Java has no keyword for either relationship, so the distinction lives in your design: who creates the part, whether outside code keeps a reference to it, and what should happen when the whole is destroyed. Getting this right avoids dangling objects, accidental sharing bugs, and unclear cleanup.
""",
    "explanation": "\n\n**Mental model:** aggregation is a shared/independent part (students in a university); composition is an owned part that dies with the whole (rooms in a house). **Why:** deciding who owns the lifecycle keeps object references valid and makes cleanup unambiguous.",
    "sections": [
        ("concept", "What this is about",
         "Both relationships are \"has-a\": one object stores references to another. Aggregation keeps the part independent; composition makes the whole responsible for creating and owning its parts."),
        ("concept", "Real-world analogy",
         "A university and its students are aggregation: students exist before and after a department changes. A house and its rooms are composition: the rooms are created with the house and cannot outlive it. The question to ask is: if I delete the whole, should the part still exist?"),
        ("why", "Why it works this way",
         "Lifecycle ownership determines whether a reference is safe to keep and who is responsible for cleanup. In composition, the whole usually creates the part itself (`new` inside its constructor) and does not hand out mutable references that could escape. In aggregation, the parts arrive ready-made and survive elsewhere. Choosing consciously prevents bugs where one owner deletes data another owner still needs."),
    ],
}

ENRICH[5] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Exception handling is Java's way of separating the normal path of a program from the path where something goes wrong.

**Real-world analogy.** A building's fire system: smoke detectors raise an alarm (throwing), the alarm travels through the building until it reaches someone responsible (propagation), and that person follows an evacuation plan (catch). A `finally` block is locking the door behind you whether or not the fire started; try-with-resources is an automatic door closer. A **checked exception** is like a safety inspection rule that requires the builder to write a plan for a predictable risk.

**Why it works this way.** Without exceptions, every method would need to return error codes that callers might forget to check, mixing failure handling with normal logic. Exception objects carry details up the call stack until a method that can actually respond handles them. Exceptions are for exceptional failures, not ordinary branches like "wrong password" — those are expected outcomes and should use `if` logic.
""",
    "explanation": "\n\n**Mental model:** an exception is an incident report that travels up the call stack until someone can respond. **Why:** it keeps failure handling separate from the normal path and makes predictable failures impossible for the compiler to ignore when checked.",
    "sections": [
        ("concept", "What this is about",
         "When a method cannot do its job, it throws an exception object. That object unwinds the call stack until a matching `catch` handles it; `finally` and try-with-resources guarantee cleanup."),
        ("concept", "Real-world analogy",
         "A smoke alarm raises an incident report, the report travels to a floor manager who knows what to do, and the fire exit closes behind everyone. If nobody can handle it, the report reaches the building manager (the JVM) and the program stops. Checked exceptions are safety rules that force a plan for foreseeable risks such as a missing file."),
        ("why", "Why it works this way",
         "Returning error codes means every caller must remember to check them, and normal results get tangled with failure bookkeeping. Exceptions carry the failure directly to the nearest code that can recover, while still allowing cleanup via `finally`. They are not a replacement for normal conditions: if the user simply entered the wrong password, that is expected logic, so use an `if`, not an exception."),
    ],
}

ENRICH[6] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Collections are Java's ready-made data structures for holding many values, and generics let you state the element type so mistakes are caught at compile time.

**Real-world analogy.** Choosing a collection is like choosing storage furniture. A `List` is a tray with ordered slots (duplicates allowed). A `Set` is a guest list that refuses duplicate names. A `Map` is a phone book: look up a name to find a number. A `Queue` is a bank line: first in, first out. The interface is the standard wall socket (what you plug into); the implementation is the wiring behind the wall (how it works). Generics are a labelled box that only accepts one kind of item, so the compiler rejects a wrong item before it reaches the box.

**Why it works this way.** Real programs spend most of their time storing, finding and updating data. Picking a structure by the operations you need (index access, uniqueness, key lookup, fast inserts) determines both correctness and speed. Program against the interface so you can later swap the implementation without rewriting the rest of the code.
""",
    "explanation": "\n\n**Mental model:** a collection is a piece of storage furniture chosen for the job — ordered tray, no-duplicate guest list, phone-book map, or first-in-first-out line. **Why:** the operations you need determine the right structure, and interfaces let you swap implementations safely.",
    "sections": [
        ("concept", "What this is about",
         "The Collections Framework gives interfaces such as `List`, `Set`, `Map` and `Queue`, plus concrete classes such as `ArrayList`, `HashSet` and `HashMap`. Generics specify the element type at compile time."),
        ("concept", "Real-world analogy",
         "A `List` is an ordered tray of items, a `Set` is a guest list that never repeats a name, a `Map` is a phone book matching names to numbers, and a `Queue` is a bank line. The interface is a wall socket: you care about the shape of the plug, not how the power station generates electricity. Generics are a labelled storage box that only accepts the declared type."),
        ("why", "Why it works this way",
         "Different jobs need different costs: reading by index is O(1) in an array-backed list but slow at the front of a linked list; a hash set gives near-instant duplicate checks; a map gives lookup by key. Declaring the interface hides those choices from callers, and generics turn a runtime `ClassCastException` into a compile-time error. That is why the first design question is \"how will I use this data?\", not \"which class name sounds familiar?\"."),
    ],
}

ENRICH[7] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Input/output (I/O) is how a program receives data from the outside world and sends results back — files, the keyboard, the screen or the network.

**Real-world analogy.** A **stream** is a conveyor belt or water pipe carrying data from a source to a destination. Text files are like letters made of readable characters; binary files are sealed parcels of raw bytes. A **buffer** is a shopping cart: instead of making one trip for every item, you collect a batch and move it together. **Encoding** is the translator that maps bytes to letters, and try-with-resources is closing the tap even if the pipe springs a leak.

**Why it works this way.** Data lives outside the program's memory, so it must cross a boundary that can be slow and can fail. Choosing text vs binary tells Java which tools to use (readers/writers vs input/output streams), buffering avoids thousands of tiny slow operations, encoding prevents garbled characters, and resource cleanup prevents files from staying locked even when an error occurs.
""",
    "explanation": "\n\n**Mental model:** I/O is a data conveyor crossing a boundary; choose a text or byte conveyor, batch the trips with a buffer, and close the belt when done. **Why:** the outside world is slower and less reliable than memory, so buffering, encoding and cleanup are part of correctness.",
    "sections": [
        ("concept", "What this is about",
         "Java models I/O as streams: ordered flows of data from a source to a destination. Text is handled by readers/writers, raw bytes by input/output streams, and failures surface as `IOException`."),
        ("concept", "Real-world analogy",
         "Streams are conveyor belts carrying items across the program's boundary. A text file is a readable letter; an image or executable is a sealed parcel of bytes. A buffer is a shopping cart that batches many small trips into one, encoding is the translator between bytes and characters, and try-with-resources is an automatic door closer that shuts the stream even when something goes wrong."),
        ("why", "Why it works this way",
         "Disk and network operations are much slower than memory access, so reading one character at a time is wasteful; buffering is the fix. If you decode bytes with the wrong encoding, the same bytes become garbled text, which is why readers/writers take an encoding or use the platform default consistently. Files and sockets are limited resources, so Java forces you to notice failures (`IOException`) and to close them reliably with try-with-resources."),
    ],
}

ENRICH[8] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** This workshop shows how to attack Java object-oriented exam questions: read for the concept being tested, choose a small design that proves it, then trace the result carefully.

**Real-world analogy.** Answering an exam question is like a doctor treating a patient: first diagnose what is really being asked, then choose the right treatment, then check the outcome. Writing syntax immediately is like prescribing medicine before examining the patient. Tracing one normal case and one boundary case is like a test drive before handing over the keys.

**Why it works this way.** Exams reward reasoning, not memorized templates. Naming the concept (encapsulation, inheritance, polymorphism, exceptions, collections or I/O), the invariant that must stay true, and the exact line-by-line effect gives the marker clear evidence that you understand. It also protects you when the question changes names or adds a twist that a memorized answer would miss.
""",
    "explanation": "\n\n**Mental model:** diagnose the concept like a doctor, then design the smallest example that proves it, then trace normal and boundary cases like a test drive. **Why:** reasoning survives changed wording, while memorized syntax collapses.",
    "sections": [
        ("concept", "What this is about",
         "A repeatable method for OOP exam questions: identify the concept, state the rule/invariant, write a small valid example, and trace normal and edge inputs."),
        ("concept", "Real-world analogy",
         "A doctor examines before prescribing; a builder reads the blueprint before hammering. Jumping straight to syntax is prescribing before diagnosis. Tracing a normal and a boundary case is a test drive: it catches problems before you hand the keys to the marker."),
        ("why", "Why it works this way",
         "Markers are checking whether you can apply concepts to new situations, so naming the concept and showing the reason earns marks even if a semicolon slips. Edge-case thinking (null, zero, negative, off-by-one) exposes assumptions that normal examples hide. This method also makes your answer easier to read, which reduces avoidable mistakes."),
    ],
}

ENRICH[9] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** This topic explains the big picture behind programming languages: why there are many of them, how source code reaches the CPU, and where Java sits in that story.

**Real-world analogy.** A CPU understands only its own machine language, the way a particular country understands only its native language. Assembly is a shorthand notation close to that language; high-level languages like Java are human languages that need a translator. Java's **bytecode** is a standard shipping container: every port (JVM) knows how to unload it, even if the local cranes (CPUs) are different. Programming paradigms are different styles of organising a solution — like writing a recipe as steps, as a team of specialists, or as logical rules.

**Why it works this way.** Writing machine code directly is fast but unportable and painfully detailed. Compilers let humans write readable code while producing efficient output. Java's extra bytecode step is a deliberate trade-off: the compiler does not target one CPU, so the same `.class` file runs anywhere a JVM exists. A paradigm is just a way to break a problem into pieces, which is why one language can borrow ideas from several.
""",
    "explanation": "\n\n**Mental model:** the CPU speaks only machine language; high-level code needs a translator, and Java ships bytecode as a standard container that every JVM port can unload. **Why:** this trade-off buys portability while keeping code readable for humans.",
    "sections": [
        ("concept", "What this is about",
         "Languages range from machine language to assembly to high-level languages, each translated differently. Paradigms (procedural, object-oriented, functional, logic) are styles of organising programs, and Java compiles to portable bytecode run by the JVM."),
        ("concept", "Real-world analogy",
         "A CPU speaks only its local machine language. Assembly is shorthand for that language, high-level code is a human language needing a translator, and bytecode is a standard shipping container that every port's crane (JVM) can handle. Paradigms are different ways of organising the work: step-by-step recipe, team of objects, mathematical functions, or logical rules."),
        ("why", "Why it works this way",
         "Machine code is fast but tied to one processor family; high-level code is readable and portable but needs translation. A compiler translates the whole program once, an interpreter translates line by line, and Java combines both: compile to neutral bytecode, then let each machine's JVM interpret it. That is why Java advertises \"write once, run anywhere\" — and why bytecode plus a JVM is a compromise between speed and portability."),
    ],
}

ENRICH[10] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Problem solving is the thinking that happens before coding: understanding the problem, designing a finite unambiguous method (an algorithm), and expressing it with sequence, selection and repetition.

**Real-world analogy.** A recipe is an algorithm for a kitchen: ingredients are inputs, the finished dish is output, each step must be unambiguous, and the recipe must end. Pseudocode is the rough sketch a cook scribbles before cooking. The five stages are like an architect's process: understand the client's needs, design, build, inspect, then hand over. Selection is a fork in the road; iteration is a roundabout you keep circling while the exit condition holds.

**Why it works this way.** A computer has no common sense; it can only follow a method you already understand well enough to describe step by step. Designing before coding exposes unclear inputs, missing cases and infinite loops while they are still cheap to fix. Control flow is limited to those three patterns because any program can be built by combining them.
""",
    "explanation": "\n\n**Mental model:** an algorithm is a recipe: precise steps, clear inputs/outputs and a guaranteed finish, built from straight paths, forks and loops. **Why:** the computer only executes methods we already know, so planning before coding catches unclear cases early.",
    "sections": [
        ("concept", "What this is about",
         "Problem solving moves through analysis, design, implementation, testing and deployment. An algorithm is a finite, unambiguous, terminating sequence of instructions, expressed with sequential, selection and iteration control flow."),
        ("concept", "Real-world analogy",
         "A recipe turns ingredients into a dish by unambiguous steps and must stop. Pseudocode is the cook's rough plan before cooking, selection is a fork in the road, iteration is a roundabout you circle until the exit condition is true, and the five stages are like an architect planning, building and inspecting a house."),
        ("why", "Why it works this way",
         "A computer cannot guess what you meant, so unclear instructions become bugs or infinite loops. Writing the method first — in words, pseudocode or a formula — forces you to name the inputs, the output and the stopping condition while mistakes are cheap. Any algorithm can be assembled from sequence, selection and iteration, which is why those three patterns appear in every language."),
    ],
}

ENRICH[11] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** A `String` is Java's object for text: an ordered sequence of characters with methods for reading, comparing and transforming it, plus console input so programs can receive text from users.

**Real-world analogy.** A string is a necklace of beads or a row of numbered lockers: each character has a position, and Java numbers positions starting from 0. A substring is a slice between two cuts (the end position is excluded, like stopping before a locker). Strings are **immutable**, like a printed receipt: calling `toUpperCase()` does not edit the receipt, it prints a new one. `==` asks "is this the same receipt?" while `equals` asks "do these two receipts say the same thing?". Parsing `"42"` to `42` is translating handwritten text on a form into a number.

**Why it works this way.** Text is how humans communicate, but keyboards and files deliver characters, not numbers, so programs must read lines and parse them. Immutable strings can be safely shared and used as map keys because nobody can change them behind your back. Zero-based indexing is a long-standing convention that makes position arithmetic (like range lengths) simple.
""",
    "explanation": "\n\n**Mental model:** a string is a numbered row of character lockers starting at 0, and strings are immutable receipts — methods return new receipts instead of editing the old one. **Why:** safe sharing depends on immutability, and console text must be parsed because input arrives as characters, not numbers.",
    "sections": [
        ("concept", "What this is about",
         "A `String` is an object holding an indexed sequence of characters. You read it with `charAt`, `length`, `substring`, `indexOf`; transform it into new strings; compare contents with `equals`; and parse keyboard text into numbers."),
        ("concept", "Real-world analogy",
         "Strings are necklaces of beads with positions starting at 0. Slicing a substring cuts between two positions, leaving the end marker out. Strings are printed receipts: `toUpperCase()` prints a new receipt rather than editing the old one. `==` asks whether two names point to the same receipt, while `equals` compares what the receipts say."),
        ("why", "Why it works this way",
         "Immutable strings are safe to share, cache and compare; if one variable could silently change a shared string, unrelated code would break. `==` compares references because Java must compare object identities first, so content comparison needs `equals`. Keyboard input arrives as text lines, which is why wrapper classes such as `Integer.parseInt` exist: they translate characters into primitives."),
    ],
}

ENRICH[12] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** A method is a named action an object can perform; this topic covers how methods are defined and called, how arguments are passed, and where variables live in memory.

**Real-world analogy.** A method is a vending machine: you put inputs in the slot and (if it returns a value) a snack comes out. A `void` method is like a button that rings a bell — it does an action but returns nothing. Parameter passing is tricky: for a primitive, Java hands the method a **photocopy** of the value, so writing on the photocopy does not change the caller's original. For an object reference, Java copies the **house key**: the method can open the same house and rearrange furniture, but replacing its copy of the key does not change the caller's key. The call stack is a stack of trays; the heap is the warehouse where objects live.

**Why it works this way.** Methods let you name and reuse behaviour while hiding details. Pass-by-value stops a method from accidentally reassigning a caller's variable, yet object references still allow controlled mutation of shared objects. Understanding the stack/heap split explains recursion, null references and why reassigning a parameter inside a method is invisible to the caller.
""",
    "explanation": "\n\n**Mental model:** a method is a vending machine (inputs in, maybe a value out); Java passes a photocopy of primitives and a copied house key for objects, so it can rearrange the same house but not move the caller's key. **Why:** this gives controlled mutation without letting a method change the caller's variables.",
    "sections": [
        ("concept", "What this is about",
         "Methods have a signature (name + parameter types), a return type and a body. Java passes arguments by value, and variables are classified as instance, static, local or formal parameters depending on where they live."),
        ("concept", "Real-world analogy",
         "A value-returning method is a vending machine that gives back a snack; a `void` method is a button that rings a bell. Passing a primitive is handing over a photocopy of a note; passing an object is handing over a copy of a house key — you can enter the same house and move furniture, but replacing your key does not change the owner's key. The stack is a pile of call trays and the heap is the warehouse of objects."),
        ("why", "Why it works this way",
         "Pass-by-value protects the caller's variables: changing a parameter never reassigns the caller's variable, whether primitive or reference. At the same time, a copied object reference points at the same object, which is what lets setters and helper methods update state. Static members belong to the class (one shared whiteboard) while instance members belong to each object (each student's own notebook)."),
    ],
}

ENRICH[13] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Recursion is a problem-solving technique where a method solves a problem by calling itself on a smaller copy of the same problem.

**Real-world analogy.** Russian nesting dolls: you keep opening until you reach the smallest doll (the base case), then you close the dolls back up (unwinding the returns). Or imagine a manager who delegates a smaller piece of work to an assistant and waits for the answer. If there is no smallest doll or the dolls never get smaller, you open forever — that is a stack overflow.

**Why it works this way.** Some problems are naturally self-similar: factorials, tree traversal, divide-and-conquer search. Recursion expresses that structure directly, and each call gets its own activation record on the stack so local values do not collide. The cost is memory for the call stack, which is why every recursion needs a base case and a step that moves toward it, and why deep or repeated work (naive Fibonacci) may be better solved iteratively or with memoisation.
""",
    "explanation": "\n\n**Mental model:** recursion is a set of Russian dolls — open smaller copies until a base case stops the chain, then return answers back up. **Why:** self-similar problems become shorter to express, but without a base case and progress the call stack never ends.",
    "sections": [
        ("concept", "What this is about",
         "A recursive method has a base case that stops the calls and a recursive step that calls itself with an argument closer to that base case. Each call gets its own stack frame."),
        ("concept", "Real-world analogy",
         "Russian nesting dolls: each doll contains a smaller doll until the tiniest one, then you close them back up one by one. Delegation works the same way — a manager asks for a smaller task and assembles the answer on the way back. Mirrors facing each other show what happens without a stopping point: infinite echoes (stack overflow)."),
        ("why", "Why it works this way",
         "For self-similar structures such as factorial, trees and divide-and-conquer algorithms, recursion mirrors the problem's shape and avoids managing an explicit stack yourself. Each call has its own local variables, so calls do not overwrite one another. But every pending call uses stack memory, so the base case and the shrinking argument are non-negotiable; otherwise the JVM runs out of stack."),
    ],
}

ENRICH[14] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** An array is one variable that names a fixed-size, indexed row of values of the same type.

**Real-world analogy.** A row of numbered lockers: one label names the whole row, and each locker has a number starting at 0. An egg carton is a good picture: the carton has a fixed number of slots, and you access a slot by its position. A `Vector` is an expandable shelf that grows new slots when needed.

**Why it works this way.** With 30 separate variables, you cannot loop over them uniformly or pass them to a method as one thing; an array gives one name and a numeric index, so a loop handles every element with the same line of code. Because the elements sit in one contiguous block, Java can find element `i` by simple arithmetic — fast random access. The trade-off is a fixed size: the length is chosen at creation and checked at runtime, which is why looping with `i < a.length` matters.
""",
    "explanation": "\n\n**Mental model:** an array is a numbered egg carton or row of lockers: one name, fixed number of slots, indices from 0. **Why:** one variable plus an index lets loops and methods process many values uniformly, while contiguous storage makes access fast.",
    "sections": [
        ("concept", "What this is about",
         "An array holds a fixed number of elements of one type, accessed by an index from `0` to `length - 1`. Arrays are objects with a public `length` field and are passed to methods by reference value."),
        ("concept", "Real-world analogy",
         "A row of numbered lockers or an egg carton: one label names the whole row, each slot has a position starting at 0, and the number of slots is fixed when the carton is made. A `Vector` is an expandable shelf that adds slots as needed."),
        ("why", "Why it works this way",
         "Thirty separate variables cannot be looped over or passed as one value; an array gives one name and an index, so a loop processes every element with the same code. Contiguous storage also makes element lookup fast by arithmetic. The fixed size is the trade-off: you must know the length when creating, and accessing past the end throws an exception, so loops use `i < a.length`."),
    ],
}

ENRICH[15] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** A two-dimensional array stores values in a grid of rows and columns; in Java it is really a one-dimensional array whose elements are references to row arrays.

**Real-world analogy.** Think of a spreadsheet or a cinema seating chart: rows and columns, both numbered from 0. In Java the seating chart is stored as a list of rows, where each row is its own array — like a bookshelf holding separate shelves of books. That is why `m.length` counts rows and `m[0].length` counts columns, and why rows can even have different lengths (ragged).

**Why it works this way.** A grid needs two coordinates, and storing rows separately lets Java represent tables, matrices and ragged data without a special primitive type. Understanding the "array of rows" representation explains the two lengths, why `new int[3][]` leaves rows null until you allocate them, and why column-wise loops can fail on ragged arrays.
""",
    "explanation": "\n\n**Mental model:** a 2-D array is a spreadsheet stored as a list of row arrays — `length` counts rows, `row.length` counts columns. **Why:** the array-of-rows representation supports tables and ragged data and explains both length fields.",
    "sections": [
        ("concept", "What this is about",
         "A 2-D array is indexed by row then column, both from 0. In Java it is an array of references to row arrays, so each row can have its own length."),
        ("concept", "Real-world analogy",
         "A spreadsheet or a cinema seating chart: rows and columns both start at 0. Under the surface Java keeps a list of rows, like a bookshelf whose shelves each hold their own row of books. A jagged seating chart with different row lengths is a ragged array."),
        ("why", "Why it works this way",
         "Representing a grid as an array of rows means Java needs only one array concept, and rows can be allocated separately or differ in length. That explains why `m.length` is the number of rows and `m[0].length` is the first row's columns, and why `m[1][0] = 5;` fails until row 1 is allocated. Column-wise loops must check each row's length because not every row is guaranteed to be the same size."),
    ],
}

ENRICH[16] = {
    "notes": r"""

## Start here: what this is about, and why

**What it is.** Computer ethics is the study of right and wrong conduct when people use, build and depend on computer systems.

**Real-world analogy.** Laws and road rules set the minimum for driving, but good drivers also use judgement: letting an ambulance pass, not tailgating in rain, admitting a mistake. Ethics is that judgement layer for technology. A professional code of ethics is like a doctor's oath — a promise to put the patient's (or user's) welfare above convenience or profit. Computers add new cases because copying is effortless, actions can be anonymous, and one bug can affect millions of people at once.

**Why it works this way.** Most hard technology decisions are not "right vs wrong" but "right vs right": privacy vs security, honesty vs loyalty, speed vs safety. Studying ethics gives you principles and vocabulary to recognise the conflict, identify who is affected, and justify a defensible choice before harm happens rather than after.
""",
    "explanation": "\n\n**Mental model:** ethics is the judgement layer above laws — like safe driving beyond the minimum road rules — and a professional code is an oath to protect users. **Why:** computers create scale, anonymity and easy copying, so right-vs-right conflicts need principles before harm occurs.",
    "sections": [
        ("concept", "What this is about",
         "Ethics studies principles of right and wrong; computer ethics applies them to users and builders of technology, including intellectual property, privacy, censorship and professional responsibility."),
        ("concept", "Real-world analogy",
         "Road rules are the legal minimum; good driving also needs judgement about rain, ambulances and other people's safety. Ethics is that judgement layer for computing. A professional code is like a doctor's oath: a commitment to put users' welfare before convenience. Right-vs-right dilemmas are like choosing between telling a hard truth and protecting a friend — both values are real."),
        ("why", "Why it works this way",
         "Laws often lag behind technology, and many harmful actions are legal but still wrong. Computing amplifies impact through scale, anonymity and perfect copying, so small decisions can harm many people. A code of ethics and structured reasoning help professionals foresee consequences, weigh competing values, and justify choices rather than acting on habit."),
    ],
}

TOPIC_COUNT = 16


def patch_notes(notes, addition, tid):
    if "## Start here: what this is about, and why" in notes:
        return notes
    lines = notes.splitlines()
    # Insert right after the first H1 heading if present, else at the top.
    insert_at = 0
    for i, line in enumerate(lines):
        if line.startswith("# "):
            insert_at = i + 1
            break
    head = lines[:insert_at]
    tail = lines[insert_at:]
    return "\n".join(head) + "\n" + addition.lstrip("\n") + "\n" + "\n".join(tail).lstrip("\n")


def patch_foundation(foundation, spec):
    exp = foundation.get("explanation", "")
    addition = spec["explanation"]
    marker = addition.strip().split("**", 2)[1] if "**" in addition else addition.strip()[:40]
    if marker and marker not in exp:
        foundation["explanation"] = exp.rstrip() + addition
    sections = foundation.setdefault("sections", [])
    existing_titles = {s.get("title") for s in sections}
    new_sections = []
    for kind, title, content in spec["sections"]:
        if title == "Real-world analogy":
            kind = "analogy"
        if title not in existing_titles:
            new_sections.append({"kind": kind, "title": title, "content": content})
    # Put the new framing at the start so students meet the idea before details.
    foundation["sections"] = new_sections + sections


def main():
    for i in range(1, TOPIC_COUNT + 1):
        tid = f"cos201-java-t{i}"
        path = os.path.join(HERE, f"{tid}.payload.json")
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        raw = (doc.get("learningGuide") or "") + (doc.get("learningGuide2") or "")
        flow = json.loads(raw)["sessionFlow"]

        doc["notes"] = patch_notes(doc.get("notes") or "", ENRICH[i]["notes"], tid)
        patch_foundation(flow["foundation"], ENRICH[i])
        validate(flow)
        enc = encode(flow)

        if len(doc["notes"]) > 16384:
            raise SystemExit(f"{tid}: notes too long: {len(doc['notes'])}")
        out = {"topicId": tid, "notes": doc["notes"], **enc}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False)
        print(f"{tid}: notes={len(doc['notes'])} flow={enc['total']} "
              f"({len(enc['learningGuide'])}+{len(enc['learningGuide2'])}) "
              f"sections={len(flow['foundation']['sections'])}")


if __name__ == "__main__":
    main()
