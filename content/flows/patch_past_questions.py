"""Patch COS 201 topics so notes solve the past-question images and lessons ask them.

Usage: python patch_past_questions.py [--snapshot path-to-db-notes.json]

The snapshot file is a JSON object: {topicId: {"notes": "..."}} captured from the
Appwrite topics table. If omitted, the script keeps the notes already inside the
local payload files (if present).
"""
import json
import os
import sys

from flowlib import encode, validate

HERE = os.path.dirname(os.path.abspath(__file__))

NOTES_ADDITIONS = {}

NOTES_ADDITIONS["cos201-java-t1"] = r"""

## Past-question focus: identifiers and keywords

### What are identifiers?
An **identifier** is the name you give a class, variable, method, parameter or package. Points to remember:

- It must start with a letter, `_` or `$` — never a digit.
- After the first character it may contain letters, digits, `_` or `$`.
- Spaces, hyphens and other punctuation are not allowed.
- Java is case-sensitive: `total` and `Total` are different identifiers.
- Reserved keywords cannot be used as identifiers.
- Use meaningful names (`totalCredits`, `studentName`) rather than short cryptic names.
- Class names normally start with a capital letter; variables and methods with a lowercase letter (convention, not a compiler rule).
- There is no length limit.

**What happens if a keyword is used as a variable or identifier?** The program will **not compile**. The compiler reports an error such as `class is a keyword and may not be used as an identifier` (or a syntax error such as `';' expected`). Keywords are reserved by the language and can never be names.

## while and do-while loops

### while loop syntax and explanation
```java
while (condition) {
    // body: runs while condition is true
}
```
The condition is tested **before** every iteration. If it is false initially, the body never runs. Something inside the body must eventually make the condition false, otherwise the loop is infinite.

```java
int i = 1;
while (i <= 5) {
    System.out.println(i);
    i++;
}
```

### do-while loop syntax and explanation
```java
do {
    // body: runs at least once
} while (condition);
```
The body runs **before** the condition is tested, so a `do-while` always executes at least once. Notice the semicolon after `while (condition);`.

```java
int i = 1;
do {
    System.out.println(i);
    i++;
} while (i <= 5);
```

| Loop | Condition tested | Minimum executions |
|---|---|---|
| `while` | before the body | 0 |
| `do-while` | after the body | 1 |

## Past-question program: factorial of 1000 using a for loop

`1000!` is far too large for `int` or `long` (both overflow), so use `BigInteger` from `java.math`.

```java
import java.math.BigInteger;

public class Factorial1000 {
    public static void main(String[] args) {
        BigInteger factorial = BigInteger.ONE;
        for (int i = 1; i <= 1000; i++) {
            factorial = factorial.multiply(BigInteger.valueOf(i));
        }
        System.out.println("1000! = " + factorial);
    }
}
```
`BigInteger` objects are immutable, so `factorial = factorial.multiply(...)` stores the new result each time. The loop runs 1000 times.

## Past-question: output of nested loops

**(i)**
```java
for (int j = 0; j < 10; j++) {
    for (int i = 0; i < 20; i++) {
        System.out.print("@" + "");
    }
    System.out.println();
}
```
The outer loop runs 10 times (j = 0..9). For each outer iteration the inner loop prints `@` 20 times without a newline; `System.out.println()` then starts a new line. Output: **10 lines, each containing 20 `@` characters** (200 `@` in total).

**(ii)**
```java
for (int j = 1; j < 10; j++) {
    for (int i = 0; i <= j; i++) {
        System.out.print("@" + "");
    }
    System.out.println();
}
```
The outer loop runs for j = 1..9. The inner loop runs `i = 0..j`, which is `j + 1` times. Output has 9 lines with 2, 3, 4, 5, 6, 7, 8, 9 and 10 `@` characters respectively.

## Past-question program: maximum of two integers

```java
import java.util.Scanner;

public class MaxOfTwo {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Enter first integer: ");
        int a = input.nextInt();
        System.out.print("Enter second integer: ");
        int b = input.nextInt();
        if (a > b) {
            System.out.println("Maximum = " + a);
        } else {
            System.out.println("Maximum = " + b);
        }
        input.close();
    }
}
```
For equal numbers the `else` branch still prints the correct value (`b`).
"""

NOTES_ADDITIONS["cos201-java-t2"] = r"""

## Properties of Java classes

A Java class:

- is a blueprint/template from which objects are created with `new`;
- groups **fields** (data/state) and **methods** (behaviour) in one unit;
- has one or more **constructors** (a no-arg constructor is supplied automatically if none is written);
- supports **encapsulation** through access modifiers (`private`, `public`, `protected`, or package-private);
- supports **inheritance** (`extends`) and **polymorphism** (overridden methods);
- can be declared `abstract` or `final`, and can implement interfaces;
- must match the file name when the class is `public`;
- gives every object its own copy of instance fields, while `static` fields are shared by the class;
- supports overloaded constructors and methods;
- uses `this` to refer to the current object inside instance members.

## Past-question program: Dog class and TestDog

```java
class Dog {
    private String breed;
    private int age;
    private String color;

    public void setBreed(String breed) { this.breed = breed; }
    public void setAge(int age) { this.age = age; }
    public void setColor(String color) { this.color = color; }

    public void printDetails() {
        System.out.println("Breed: " + breed);
        System.out.println("Age: " + age);
        System.out.println("Color: " + color);
    }
}

public class TestDog {
    public static void main(String[] args) {
        Dog obj = new Dog();
        obj.setBreed("German Shepherd");
        obj.setAge(3);
        obj.setColor("Brown");
        obj.printDetails();
    }
}
```

## Past-question program: Employee and EmployeeTest

```java
class Employee {
    private String name;
    private int age;
    private String designation;
    private double salary;

    public Employee(String name) {
        this.name = name;
    }

    public void setAge(int age) { this.age = age; }
    public void setDesignation(String designation) { this.designation = designation; }
    public void setSalary(double salary) { this.salary = salary; }

    public String getName() { return name; }
    public int getAge() { return age; }
    public String getDesignation() { return designation; }
    public double getSalary() { return salary; }
}

public class EmployeeTest {
    public static void main(String[] args) {
        Employee e1 = new Employee("Amina");
        e1.setAge(28);
        e1.setDesignation("Software Engineer");
        e1.setSalary(450000.0);

        Employee e2 = new Employee("Musa");
        e2.setAge(34);
        e2.setDesignation("Manager");
        e2.setSalary(600000.0);

        System.out.println(e1.getName() + ", " + e1.getAge() + ", "
                + e1.getDesignation() + ", " + e1.getSalary());
        System.out.println(e2.getName() + ", " + e2.getAge() + ", "
                + e2.getDesignation() + ", " + e2.getSalary());
    }
}
```

## Past-question program: RechargeAccount full solution

```java
class RechargeAccount {
    private String accountID;
    private String customerName;
    private String phoneNumber;
    private double balance;
    private double bonusRate;

    public RechargeAccount() {
        this.accountID = "";
        this.customerName = "";
        this.phoneNumber = "";
        this.balance = 0.0;
        this.bonusRate = 0.0;
    }

    public RechargeAccount(String accountID, String customerName,
                           String phoneNumber, double balance, double bonusRate) {
        this.accountID = accountID;
        this.customerName = customerName;
        this.phoneNumber = phoneNumber;
        this.balance = balance;
        this.bonusRate = bonusRate;
    }

    public String getAccountID() { return accountID; }
    public void setAccountID(String accountID) { this.accountID = accountID; }
    public String getCustomerName() { return customerName; }
    public void setCustomerName(String customerName) { this.customerName = customerName; }
    public String getPhoneNumber() { return phoneNumber; }
    public void setPhoneNumber(String phoneNumber) { this.phoneNumber = phoneNumber; }
    public double getBalance() { return balance; }
    public double getBonusRate() { return bonusRate; }
    public void setBonusRate(double bonusRate) { this.bonusRate = bonusRate; }

    public void recharge(double amount) {
        balance = balance + amount;
    }

    public void makeCall(double cost) {
        if (cost <= balance) {
            balance = balance - cost;
        } else {
            System.out.println("Insufficient balance");
        }
    }
}

public class RechargeAccountTest {
    public static void main(String[] args) {
        RechargeAccount account = new RechargeAccount(
                "1025347575", "Musa Ibrahim", "0800000000", 5000.0, 0.10);
        account.recharge(2000.0);
        account.makeCall(750.0);
        System.out.println("Customer name: " + account.getCustomerName());
        System.out.println("Phone number: " + account.getPhoneNumber());
        System.out.println("Account balance: " + account.getBalance());
        System.out.println("Bonus rate: " + account.getBonusRate());
    }
}
```
The program prints Musa Ibrahim, 0800000000, balance `6250.0`, bonus rate `0.1`. If the bonus is credited during recharge, replace `balance = balance + amount;` with `balance = balance + amount + amount * bonusRate;` (this gives `6450.0` after the call). The assignment wording says recharge adds the specified amount, so the simple version is used above.
"""

NOTES_ADDITIONS["cos201-java-t3"] = r"""

## Past-question: OOP concepts and mechanisms

Object-Oriented Programming (OOP) models a program as objects that combine data and behaviour. The OO model is implemented by these mechanisms:

- **Classes and objects** — a class is a blueprint; an object is an instance created with `new`.
- **Encapsulation** — bundling fields and methods in a class and hiding fields with `private`, exposing controlled methods. Mechanism: access modifiers plus getters/setters.
- **Abstraction** — exposing what an object does while hiding how; mechanism: abstract classes and interfaces.
- **Inheritance** — deriving a child class from a parent (`extends`) to reuse and extend code.
- **Polymorphism** — one reference or method name works with different object types; mechanism: method overriding with dynamic dispatch (runtime) and method overloading (compile time).
- **Message passing** — objects interact by calling each other's methods.
- **Composition/aggregation** — building complex objects from other objects ("has-a").

These mechanisms make OOP programs modular, reusable and easier to extend.
"""

NOTES_ADDITIONS["cos201-java-t9"] = r"""

## Past-question: rules for package, import and class statements in one source file

A Java source file must follow this order:

1. **Package statement (optional, at most one)** — must be the first statement (comments/whitespace may precede it), for example `package school.result;`.
2. **Import statements (zero or more)** — come after the package statement and before any class. Wildcard imports (`import java.util.*;`) and single-type imports are allowed. Imports cannot appear inside a class.
3. **Class/interface/enum definitions** — come after imports.
4. **At most one `public` top-level class per file**, and the file name must match that public class name (`Employee.java` for `public class Employee`). Other top-level classes in the same file are allowed but must be package-private (no `public`).
5. No executable statements may appear outside a class or method (except package/import declarations).
6. If there is no `package` statement, the class belongs to the default package.

```java
package school.result;

import java.util.Scanner;

public class Result {
    // fields, constructors and methods
}
```
"""

NOTES_ADDITIONS["cos201-java-t10"] = r"""

## Past-question program: grade point from total marks

The table maps total marks to grade points:
`0-39 -> 0.0`, `40-44 -> 1.0`, `45-49 -> 2.0`, `50-59 -> 3.0`, `60-69 -> 4.0`, `70-100 -> 5.0`.

```java
import java.util.Scanner;

public class GradePoints {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Enter registration number: ");
        String regNo = input.nextLine();
        System.out.print("Enter name: ");
        String name = input.nextLine();
        System.out.print("Enter examination score: ");
        double examScore = input.nextDouble();
        System.out.print("Enter test score: ");
        double testScore = input.nextDouble();

        double total = examScore + testScore;
        double gradePoints;
        if (total >= 70) {
            gradePoints = 5.0;
        } else if (total >= 60) {
            gradePoints = 4.0;
        } else if (total >= 50) {
            gradePoints = 3.0;
        } else if (total >= 45) {
            gradePoints = 2.0;
        } else if (total >= 40) {
            gradePoints = 1.0;
        } else {
            gradePoints = 0.0;
        }

        System.out.println("Registration number: " + regNo);
        System.out.println("Name: " + name);
        System.out.println("Total marks: " + total);
        System.out.println("Grade points: " + gradePoints);
    }
}
```
The comparisons must be tested from the highest band down, because `total >= 40` is also true for a total of 67; checking `>= 70`, `>= 60`, ... in order selects the correct band first.

## Past-question fragment: day of the week with switch

```java
switch (day) {
    case 1: System.out.println("Monday"); break;
    case 2: System.out.println("Tuesday"); break;
    case 3: System.out.println("Wednesday"); break;
    case 4: System.out.println("Thursday"); break;
    case 5: System.out.println("Friday"); break;
    case 6: System.out.println("Saturday"); break;
    case 7: System.out.println("Sunday"); break;
    default: System.out.println("Invalid day entered.");
}
```
Each `break` prevents fall-through into the next case; `default` handles any other value.

## Past-question program: maximum of two integers

Read two integers with `Scanner` and compare them with an `if/else`:

```java
if (a > b) {
    System.out.println("Maximum = " + a);
} else {
    System.out.println("Maximum = " + b);
}
```
"""

NOTES_ADDITIONS["cos201-java-t11"] = r"""

## Past-question program: library borrowing limit

The program reads the student's name, matriculation number and number of books borrowed, rejects a negative number, displays the details, and checks the maximum of five books.

```java
import java.util.Scanner;

public class LibraryBorrow {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.print("Enter student name: ");
        String name = input.nextLine();
        System.out.print("Enter matriculation number: ");
        String matric = input.nextLine();

        int books;
        do {
            System.out.print("Enter number of books borrowed: ");
            books = input.nextInt();
            if (books < 0) {
                System.out.println("Number of books cannot be negative. Try again.");
            }
        } while (books < 0);

        System.out.println("Student name: " + name);
        System.out.println("Matriculation number: " + matric);
        System.out.println("Books borrowed: " + books);

        if (books > 5) {
            System.out.println("Borrowing limit exceeded (maximum 5 books).");
        } else {
            System.out.println("Within borrowing limit (maximum 5 books).");
        }
    }
}
```

Using `do-while` guarantees the prompt runs at least once; the loop repeats until the student enters a non-negative number.
"""

NOTES_ADDITIONS["cos201-java-t12"] = r"""

## Past-question: methods that return a value vs void methods

**How they are defined**

- A **value-returning method** declares a return type other than `void` (for example `int`, `double` or `String`). Every path through the method must execute `return expression;`, and the expression's type must match the declared return type. It sends a value back to the caller.
- A **`void` method** declares `void` as its return type. It performs an action (printing, updating a field) and sends no value back. It may use a bare `return;` to exit early.

```java
public int add(int a, int b) {
    return a + b;                // returns an int
}

public void printSum(int a, int b) {
    System.out.println(a + b);   // returns nothing
}
```

**How they are called**

- A value-returning method call is an expression, so it can be assigned, printed, or used inside another expression: `int result = add(3, 4);`
- A `void` method call is a statement on its own: `printSum(3, 4);`. Writing `int x = printSum(3, 4);` is a compile-time error.

| Comparison | Value-returning method | `void` method |
|---|---|---|
| Return type | an actual type (`int`, `double`, ...) | `void` |
| Return statement | `return value;` required | no value returned; `return;` optional |
| Call used in an expression | yes: `int r = add(1, 2);` | no: call as a statement |
| Purpose | compute and give back a result | perform an action/side effect |

## Past-question program: Student class with evaluate(gpa)

The question gives a `Student` template with `id`, `name`, `gpa`, a constructor, getters, `setGPA`, and asks for a test program plus an `evaluate(gpa)` method returning `"good standing"` or `"under probation"`. The threshold below is assumed to be `gpa >= 2.0` (state the assumption in an exam answer).

```java
class Student {
    private int id;
    private String name;
    private double gpa;

    public Student(int id, String name, double gpa) {
        this.id = id;
        this.name = name;
        this.gpa = gpa;
    }

    public int getID() { return id; }
    public String getName() { return name; }
    public double getGPA() { return gpa; }
    public void setGPA(double newGPA) { gpa = newGPA; }

    public String evaluate(double gpa) {
        if (gpa >= 2.0) {
            return "good standing";
        } else {
            return "under probation";
        }
    }
}

public class StudentTest {
    public static void main(String[] args) {
        Student s1 = new Student(101, "Amina", 3.2);
        Student s2 = new Student(102, "Musa", 1.5);

        System.out.println(s1.getID() + " " + s1.getName() + " "
                + s1.getGPA() + " -> " + s1.evaluate(s1.getGPA()));
        s1.setGPA(3.5);
        System.out.println("After setGPA: " + s1.getGPA());

        System.out.println(s2.getID() + " " + s2.getName() + " "
                + s2.getGPA() + " -> " + s2.evaluate(s2.getGPA()));
    }
}
```
The two objects test all accessors and the mutator; `evaluate` returns a `String` value, so it can be printed directly in the output.
"""


def q(prompt, choices, correct, feedback_correct, explanations, wrong_feedback):
    """Build a question block. wrong_feedback maps choice id -> (feedback, remediation)."""
    outcomes = {}
    for cid, _text in choices:
        if cid == correct:
            outcomes[cid] = {
                "feedback": feedback_correct,
                "conceptStatus": "understood",
                "nextNodeId": None,
            }
        else:
            fb, rem = wrong_feedback.get(cid, ("Not quite. Try again.", ""))
            outcomes[cid] = {
                "feedback": fb,
                "remediation": rem,
                "conceptStatus": "needs_review",
                "nextNodeId": None,
            }
    return {
        "prompt": prompt,
        "choices": [{"id": cid, "text": text} for cid, text in choices],
    }, outcomes, explanations


def node(nid, concept, title, explanation, sections, example, prompt, choices,
         correct, feedback_correct, explanations, wrong_feedback, keywords):
    question, outcomes, choice_explanations = q(
        prompt, choices, correct, feedback_correct, explanations, wrong_feedback
    )
    return {
        "id": nid,
        "conceptId": concept,
        "title": title,
        "explanation": explanation,
        "sections": sections,
        "example": example,
        "question": question,
        "outcomes": outcomes,
        "keywords": keywords,
        "choiceExplanations": choice_explanations,
    }


NEW_NODES = {}

NEW_NODES["cos201-java-t1"] = [
    node(
        "t1-while-do", "loops-while-do",
        "Past question: while and do-while syntax",
        "A `while` loop tests its condition before running the body, so the body may run zero times. A `do-while` loop runs the body first and tests the condition afterwards, so the body always runs at least once. The `do-while` ends with a semicolon.",
        [
            {"kind": "formal", "title": "Syntax",
             "content": "```java\nwhile (condition) { body }\n\ndo { body } while (condition);\n```"},
            {"kind": "why", "title": "The key difference",
             "content": "`while` = test first, then body. `do-while` = body first, then test. Use `do-while` when the action must happen at least once, such as asking a user for input."},
        ],
        "`int i = 1; while (i <= 5) { System.out.println(i); i++; }` prints 1 to 5; `do { ... } while (i <= 5);` also runs once if `i` starts at 10.",
        "A past paper asks for the syntax and explanation of while and do-while loops. Which statement is correct?",
        [
            ("correct", "`while` tests before the body (may run 0 times); `do-while` tests after (runs at least once)"),
            ("do_before", "`do-while` tests before the body and `while` tests after"),
            ("while_once", "`while` always runs at least once, but `do-while` may run 0 times"),
        ],
        "correct",
        "Right: test-first versus body-first is the essential difference, and do-while needs the final semicolon.",
        {"correct": "Correct: while is pre-test, do-while is post-test.",
         "do_before": "Not quite: reverse the testing order.",
         "while_once": "Not quite: only do-while guarantees at least one run."},
        {
            "do_before": ("Not quite: `do-while` tests after its body.", "Remember: do the body once, then check the condition."),
            "while_once": ("Not quite: a `while` condition that starts false skips the body.", "Only `do-while` is guaranteed to run once."),
        },
        ["while", "do-while", "syntax", "loop"],
    ),
    node(
        "t1-factorial1000", "loops-factorial",
        "Past question: factorial of 1000 with a for loop",
        "`1000!` is far larger than `long` can hold, so use `BigInteger`. Start the accumulator at `BigInteger.ONE` and multiply by every `i` from 1 to 1000 inside a `for` loop.",
        [
            {"kind": "formal", "title": "The loop",
             "content": "```java\nimport java.math.BigInteger;\nBigInteger f = BigInteger.ONE;\nfor (int i = 1; i <= 1000; i++) {\n    f = f.multiply(BigInteger.valueOf(i));\n}\nSystem.out.println(f);\n```"},
            {"kind": "why", "title": "Why BigInteger?",
             "content": "`int` overflows at about 2.1 billion and `long` at about 9.2 quintillion; 1000! has over 2500 digits, so fixed-width primitives give wrong answers."},
        ],
        "The loop runs 1000 times; each pass replaces `f` with `f * i`.",
        "A past paper asks for a Java program that computes 1000! using a `for` loop. Which approach computes it correctly?",
        [
            ("bigint", "Use `BigInteger` and multiply from 1 through 1000"),
            ("long", "Use a `long` variable and multiply from 1 through 1000"),
            ("int", "Use an `int` variable and multiply from 1 through 1000"),
        ],
        "bigint",
        "Right: only `BigInteger` has enough range for 1000!.",
        {"bigint": "Correct: BigInteger avoids overflow.",
         "long": "Not quite: 1000! overflows long.",
         "int": "Not quite: int overflows much earlier."},
        {
            "long": ("Not quite: `long` overflows well before 1000!.", "Use `java.math.BigInteger` for very large integers."),
            "int": ("Not quite: `int` overflows at about 2.1 billion.", "Use `BigInteger`; multiply with `.multiply()`."),
        },
        ["factorial", "for loop", "BigInteger", "overflow"],
    ),
    node(
        "t1-nested-output", "nested-loops-output",
        "Past question: trace the nested loop output (i)",
        "In `for (int j=0; j<10; j++) { for (int i=0; i<20; i++) System.out.print(\"@\" + \"\"); System.out.println(); }`, the inner loop prints 20 `@` symbols with no newline, and the outer loop repeats that 10 times, printing a newline after each row.",
        [
            {"kind": "formal", "title": "Count outer and inner",
             "content": "Outer: j = 0..9 -> 10 rows. Inner: i = 0..19 -> 20 symbols per row. `print` stays on the line; `println()` ends the row."},
        ],
        "`j=0` prints 20 `@` then newline; this repeats 10 times.",
        "What is the output of the nested loop in part (i) of the past question?",
        [
            ("ten_by_twenty", "10 lines, each containing 20 `@` characters"),
            ("twenty_by_ten", "20 lines, each containing 10 `@` characters"),
            ("one_line", "1 line containing 200 `@` characters"),
        ],
        "ten_by_twenty",
        "Right: outer loop 10 rows, inner loop 20 `@` per row.",
        {"ten_by_twenty": "Correct: 10 × 20.",
         "twenty_by_ten": "Not quite: swap the loop bounds.",
         "one_line": "Not quite: `println()` starts a new line after each outer iteration."},
        {
            "twenty_by_ten": ("Not quite: outer runs 10 times and inner 20 times.", "Outer bound is j<10 (10 rows); inner bound is i<20 (20 symbols)."),
            "one_line": ("Not quite: the outer loop's `println()` creates a newline each row.", "Watch the `println()` inside the outer loop."),
        },
        ["nested loop", "trace", "print", "println"],
    ),
    node(
        "t1-nested-output-ii", "nested-loops-output-ii",
        "Past question: trace the nested loop output (ii)",
        "In part (ii), the outer loop runs `j = 1..9`. The inner loop runs `i = 0..j` inclusive, so row `j` prints `j + 1` `@` characters. The rows therefore have 2, 3, 4, 5, 6, 7, 8, 9, 10 symbols.",
        [
            {"kind": "formal", "title": "Row length depends on j",
             "content": "Inner condition `i <= j` includes i = 0 and i = j, giving j + 1 iterations. j starts at 1 and stops before 10 (j=9)."},
        ],
        "j=1 -> 2 `@`; j=2 -> 3 `@`; ...; j=9 -> 10 `@`, each followed by `println()`.",
        "What is the output of nested loop (ii) in the past question?",
        [
            ("growing", "9 lines containing 2, 3, 4, 5, 6, 7, 8, 9, 10 `@` characters respectively"),
            ("ten_each", "10 lines, each containing 10 `@` characters"),
            ("one_to_nine", "9 lines containing 1 through 9 `@` characters respectively"),
        ],
        "growing",
        "Right: `i <= j` gives j+1 symbols for j=1..9.",
        {"growing": "Correct: j+1 symbols on each of 9 lines.",
         "ten_each": "Not quite: the inner bound depends on j.",
         "one_to_nine": "Not quite: i=0 through j inclusive is j+1 iterations, not j."},
        {
            "ten_each": ("Not quite: the inner loop bound changes with j.", "For each j, count i = 0..j."),
            "one_to_nine": ("Not quite: `<= j` includes j, so there are j+1 symbols.", "Include the starting i=0 as one iteration."),
        },
        ["nested loop", "trace", "print"],
    ),
    node(
        "t1-keyword-error", "keywords-as-identifiers",
        "Past question: using a keyword as an identifier",
        "Keywords are reserved words with a fixed meaning in Java (`class`, `int`, `for`, `if`, `new`, `return`, ...). They cannot be used as variable, method or class names. Trying to use one produces a **compile-time error**.",
        [
            {"kind": "formal", "title": "Points to remember about identifiers",
             "content": "Start with a letter, `_` or `$`; later characters may be letters, digits, `_`, `$`; no spaces; case-sensitive; keywords are forbidden; choose meaningful names."},
            {"kind": "why", "title": "Why the compiler rejects it",
             "content": "The parser expects `class`/`int`/`for` to introduce a construct, so `int class = 5;` cannot be parsed as a declaration."},
        ],
        "`int class = 5;` fails to compile because `class` is a keyword, not an identifier.",
        "What would happen if you used a Java keyword such as `class` as a variable name?",
        [
            ("compile_error", "A compile-time error: a keyword cannot be used as an identifier"),
            ("runtime_error", "The program compiles, then throws an exception at runtime"),
            ("works", "It works normally because the compiler treats it as an ordinary name"),
        ],
        "compile_error",
        "Right: keywords are reserved and rejected by the compiler.",
        {"compile_error": "Correct: this is a compile-time error.",
         "runtime_error": "Not quite: the compiler rejects the code before it can run.",
         "works": "Not quite: keywords are reserved by the language."},
        {
            "runtime_error": ("Not quite: compilation fails first.", "Identifiers cannot be keywords; the error happens at compile time."),
            "works": ("Not quite: keywords such as `class` and `int` cannot be names.", "Choose a non-keyword identifier such as `studentClass`."),
        },
        ["identifier", "keyword", "compile error"],
    ),
]

NEW_NODES["cos201-java-t2"] = [
    node(
        "t2-class-properties", "class-properties",
        "Past question: properties of Java classes",
        "A Java class is a blueprint that bundles fields (state), methods (behaviour) and constructors. It supports encapsulation through access modifiers, inheritance with `extends`, and polymorphism through overriding. Each object gets its own instance fields, while `static` fields belong to the class. A `public` class must be in a file with the same name.",
        [
            {"kind": "formal", "title": "Properties",
             "content": "Blueprint for objects; fields + methods + constructors; access modifiers; `this`; overloading; inheritance and polymorphism; abstract/final classes; one public class per file matching the file name."},
        ],
        "`public class Student { private String name; public Student(String name) { ... } }` contains state, constructor and encapsulation.",
        "Which statement best describes a Java class?",
        [
            ("blueprint", "A blueprint that groups fields, methods and constructors and is used to create objects"),
            ("statements", "A file that can contain executable statements outside any method"),
            ("shared", "A value shared by all objects so each field has only one copy"),
        ],
        "blueprint",
        "Right: a class is a blueprint for objects and bundles state, behaviour and constructors.",
        {"blueprint": "Correct: this is the core property of a class.",
         "statements": "Not quite: executable statements must be inside methods.",
         "shared": "Not quite: instance fields have one copy per object."},
        {
            "statements": ("Not quite: only declarations appear in a class body.", "Executable code belongs in methods or constructors, not at class-body level."),
            "shared": ("Not quite: only `static` fields are shared.", "Without `static`, each object has its own fields."),
        },
        ["class", "properties", "blueprint"],
    ),
    node(
        "t2-dog", "dog-class",
        "Past question: Dog class and TestDog",
        "The Dog question asks for attributes `breed`, `age`, `color`, methods `setBreed`, `setAge`, `setColor`, `printDetails`, and a second class `TestDog` that creates an object `obj` and calls the methods.",
        [
            {"kind": "formal", "title": "Calling the methods",
             "content": "```java\nDog obj = new Dog();\nobj.setBreed(\"German Shepherd\");\nobj.setAge(3);\nobj.setColor(\"Brown\");\nobj.printDetails();\n```"},
        ],
        "`obj.printDetails();` prints the Dog object's breed, age and color.",
        "In the Dog past question, which statement correctly displays the details of the object `obj`?",
        [
            ("print", "`obj.printDetails();`"),
            ("print_no_parens", "`obj.printDetails;`"),
            ("class_call", "`Dog.printDetails();`"),
        ],
        "print",
        "Right: call the instance method on the object with parentheses.",
        {"print": "Correct: instance method call with parentheses.",
         "print_no_parens": "Not quite: a method call needs parentheses.",
         "class_call": "Not quite: printDetails is an instance method, not static."},
        {
            "print_no_parens": ("Not quite: parentheses are required for a method call.", "Use `obj.printDetails();`."),
            "class_call": ("Not quite: `printDetails` belongs to an object, not the class.", "Create `Dog obj = new Dog();` then call it on `obj`."),
        },
        ["Dog", "setBreed", "printDetails", "TestDog"],
    ),
    node(
        "t2-employee", "employee-class",
        "Past question: Employee class and EmployeeTest",
        "`Employee` has fields `name`, `age`, `designation`, `salary`; a constructor taking `name`; setters `setAge`, `setDesignation`, `setSalary`; and getters for all four fields. `EmployeeTest` creates two objects and invokes these methods.",
        [
            {"kind": "formal", "title": "Creating an Employee",
             "content": "```java\nEmployee e1 = new Employee(\"Amina\");\ne1.setAge(28);\ne1.setDesignation(\"Software Engineer\");\ne1.setSalary(450000.0);\nSystem.out.println(e1.getName() + \" \" + e1.getSalary());\n```"},
        ],
        "The constructor takes the name; the remaining fields are assigned with setters.",
        "In EmployeeTest, how do you correctly create an Employee whose constructor takes the name?",
        [
            ("new_named", "`Employee e = new Employee(\"Amina\");`"),
            ("no_arg", "`Employee e = new Employee();`"),
            ("method", "`Employee e = e.Employee(\"Amina\");`"),
        ],
        "new_named",
        "Right: use `new` with the matching constructor argument.",
        {"new_named": "Correct: `new Employee(\"Amina\")` calls the constructor.",
         "no_arg": "Not quite: the class defines a constructor that takes a name.",
         "method": "Not quite: constructors are called with `new`, not on an object."},
        {
            "no_arg": ("Not quite: no no-argument constructor exists in the question.", "Pass the name: `new Employee(\"Amina\")`."),
            "method": ("Not quite: that is not valid constructor syntax.", "Constructors use `new ClassName(...)`."),
        },
        ["Employee", "constructor", "setter", "getter"],
    ),
    node(
        "t2-recharge", "recharge-account",
        "Past question: RechargeAccount balance",
        "`RechargeAccount` starts with `balance`, adds the amount in `recharge(amount)`, and subtracts a call cost in `makeCall(cost)` only when the balance is sufficient. With initial balance 5000, recharge 2000 and call 750: 5000 + 2000 - 750 = 6250.",
        [
            {"kind": "formal", "title": "Methods",
             "content": "```java\npublic void recharge(double amount) { balance = balance + amount; }\npublic void makeCall(double cost) {\n    if (cost <= balance) balance = balance - cost;\n    else System.out.println(\"Insufficient balance\");\n}\n```"},
        ],
        "If `cost > balance`, `makeCall` prints `Insufficient balance` and leaves the balance unchanged.",
        "An account starts with balance 5000.0. `recharge(2000.0)` adds the amount, then `makeCall(750.0)` deducts the call cost. What is the balance?",
        [
            ("6250", "6250.0"),
            ("7000", "7000.0"),
            ("4250", "4250.0"),
        ],
        "6250",
        "Right: 5000 + 2000 - 750 = 6250.",
        {"6250": "Correct: add then subtract.",
         "7000": "Not quite: the call cost must be deducted too.",
         "4250": "Not quite: the recharge adds 2000 before the call."},
        {
            "7000": ("Not quite: `makeCall(750)` deducts 750.", "5000 + 2000 = 7000, then 7000 - 750."),
            "4250": ("Not quite: recharge adds 2000 rather than subtracting it.", "Follow the order: recharge then call."),
        },
        ["RechargeAccount", "recharge", "makeCall", "balance"],
    ),
]

NEW_NODES["cos201-java-t3"] = [
    node(
        "t3-oop-mechanisms", "oop-concepts",
        "Past question: OOP concepts and mechanisms",
        "The OO model is implemented with encapsulation (private fields + controlled methods), abstraction (abstract classes/interfaces), inheritance (`extends`) and polymorphism (overriding + dynamic dispatch), along with classes/objects and message passing.",
        [
            {"kind": "formal", "title": "The four pillars",
             "content": "Encapsulation hides state behind methods. Abstraction exposes behaviour and hides implementation. Inheritance creates a subtype with `extends`. Polymorphism lets one reference call the right overridden method at runtime."},
            {"kind": "concept", "title": "Mechanisms in Java",
             "content": "Classes/objects, access modifiers, getters/setters, abstract classes, interfaces, method overriding, method overloading, `super`."},
        ],
        "`Account a = new SavingsAccount(); a.withdraw(100);` uses inheritance and polymorphism; private fields with setters use encapsulation.",
        "Which set lists the main OOP concepts/mechanisms used to implement the OO model?",
        [
            ("pillars", "Encapsulation, abstraction, inheritance and polymorphism"),
            ("flow", "Variables, loops and arrays"),
            ("tools", "Compiler, interpreter and JVM"),
        ],
        "pillars",
        "Right: those four concepts are the core mechanisms of OOP.",
        {"pillars": "Correct: the four pillars of OOP.",
         "flow": "Not quite: those are programming constructs, not OOP mechanisms.",
         "tools": "Not quite: those are translation/runtime tools, not OOP concepts."},
        {
            "flow": ("Not quite: loops and arrays exist in procedural programming too.", "Focus on class/object mechanisms: encapsulation, abstraction, inheritance, polymorphism."),
            "tools": ("Not quite: the JVM and compiler are not OOP concepts.", "Think about how objects hide state, reuse code and override behaviour."),
        },
        ["OOP", "encapsulation", "abstraction", "inheritance", "polymorphism"],
    ),
]

NEW_NODES["cos201-java-t9"] = [
    node(
        "t9-file-rules", "source-file-rules",
        "Past question: package, import and class order in one source file",
        "A Java source file has this order: an optional single `package` statement first, then zero or more `import` statements, then class definitions. At most one top-level class may be `public`, and the file name must match it.",
        [
            {"kind": "formal", "title": "Correct order",
             "content": "```java\npackage school.result;\n\nimport java.util.Scanner;\n\npublic class Result { ... }\n```"},
            {"kind": "why", "title": "Rules to remember",
             "content": "Package first; imports next; classes after; one public class per file matching the filename; no executable statements outside a class."},
        ],
        "`package` (once, first) -> `import` (optional, many) -> `class` definitions.",
        "Which order is correct in one Java source file?",
        [
            ("pkg_import_class", "`package` statement, then `import` statements, then class definitions"),
            ("import_pkg_class", "`import` statements, then `package` statement, then class definitions"),
            ("class_import_pkg", "Class definitions, then `import`, then `package`"),
        ],
        "pkg_import_class",
        "Right: package first, imports next, class definitions after.",
        {"pkg_import_class": "Correct: package, import, class.",
         "import_pkg_class": "Not quite: package must precede imports.",
         "class_import_pkg": "Not quite: declarations come before the class."},
        {
            "import_pkg_class": ("Not quite: `package` must be the first statement.", "Put the package declaration before any imports."),
            "class_import_pkg": ("Not quite: imports and package go above the class.", "Order is package -> import -> class."),
        },
        ["package", "import", "class", "source file"],
    ),
]

NEW_NODES["cos201-java-t10"] = [
    node(
        "t10-grade-points", "grade-point-table",
        "Past question: grade point from total marks",
        "The grade-point program adds exam and test scores, then selects a grade point using the band table: 0-39 -> 0.0, 40-44 -> 1.0, 45-49 -> 2.0, 50-59 -> 3.0, 60-69 -> 4.0, 70-100 -> 5.0. Test the highest band first.",
        [
            {"kind": "formal", "title": "Band chain",
             "content": "```java\nif (total >= 70) gp = 5.0;\nelse if (total >= 60) gp = 4.0;\nelse if (total >= 50) gp = 3.0;\nelse if (total >= 45) gp = 2.0;\nelse if (total >= 40) gp = 1.0;\nelse gp = 0.0;\n```"},
        ],
        "Total 67 is in 60-69, so its grade point is 4.0.",
        "Using the past-question table, what grade point is assigned to total marks 67?",
        [
            ("four", "4.0"),
            ("three", "3.0"),
            ("five", "5.0"),
        ],
        "four",
        "Right: 67 lies in the 60-69 band, which maps to 4.0.",
        {"four": "Correct: 60-69 -> 4.0.",
         "three": "Not quite: 3.0 is for 50-59.",
         "five": "Not quite: 5.0 is for 70-100."},
        {
            "three": ("Not quite: 50-59 maps to 3.0.", "Find which range contains 67."),
            "five": ("Not quite: 70-100 maps to 5.0.", "67 is below 70, so use the next band down."),
        },
        ["grade points", "if-else", "total marks"],
    ),
    node(
        "t10-max-two", "max-two-numbers",
        "Past question: maximum of two integers",
        "Read two integers and compare them with an `if/else`. If `a > b`, print `a`; otherwise print `b`. Equal values are handled correctly by the `else` branch because both are the same maximum.",
        [
            {"kind": "formal", "title": "Comparison",
             "content": "```java\nif (a > b) {\n    System.out.println(\"Maximum = \" + a);\n} else {\n    System.out.println(\"Maximum = \" + b);\n}\n```"},
        ],
        "For a = 12 and b = 7, `a > b` is true, so 12 is printed.",
        "Which condition correctly prints the maximum of two integers `a` and `b`?",
        [
            ("gt", "`if (a > b) print a; else print b;`"),
            ("lt", "`if (a < b) print a; else print b;`"),
            ("eq", "`if (a == b) print a;` without an else"),
        ],
        "gt",
        "Right: when a is greater, print a; otherwise b is at least as large.",
        {"gt": "Correct: the greater value is printed.",
         "lt": "Not quite: that prints the smaller value.",
         "eq": "Not quite: that only handles equal inputs."},
        {
            "lt": ("Not quite: `a < b` means b is larger.", "Print a only when a is greater than b."),
            "eq": ("Not quite: unequal inputs also need handling.", "Use an if/else comparison that covers both orders."),
        },
        ["maximum", "if-else", "Scanner"],
    ),
    node(
        "t10-day-switch", "switch-day",
        "Past question: day of the week switch",
        "A `switch` on an integer `day` handles cases 1 to 7 for Monday to Sunday. The `default` branch handles any other value and prints `Invalid day entered.`. Each case ends with `break` to prevent fall-through.",
        [
            {"kind": "formal", "title": "default branch",
             "content": "```java\nswitch (day) {\n    case 1: System.out.println(\"Monday\"); break;\n    // ... cases 2 to 7 ...\n    default: System.out.println(\"Invalid day entered.\");\n}\n```"},
        ],
        "If day is 0 or 8, the default branch prints `Invalid day entered.`.",
        "In the assignment switch statement for days 1-7, what should the `default` branch display for any other value?",
        [
            ("invalid", "`Invalid day entered.`"),
            ("sunday", "`Sunday`"),
            ("nothing", "Nothing at all"),
        ],
        "invalid",
        "Right: the assignment specifies `Invalid day entered.` for any other value.",
        {"invalid": "Correct: that is the required default message.",
         "sunday": "Not quite: Sunday is case 7, not the default.",
         "nothing": "Not quite: default must report invalid input."},
        {
            "sunday": ("Not quite: Sunday is case 7.", "Default handles out-of-range values with an error message."),
            "nothing": ("Not quite: the assignment explicitly requires a message.", "Use `default: System.out.println(\"Invalid day entered.\");`."),
        },
        ["switch", "default", "break", "day"],
    ),
]

NEW_NODES["cos201-java-t11"] = [
    node(
        "t11-librarian", "library-borrowing",
        "Past question: library borrowing limit",
        "The librarian program reads a student's name, matriculation number and number of books borrowed. The number of books must not be negative (re-prompt with a `do-while` loop), and a student may borrow a maximum of 5 books; more than 5 means the limit is exceeded.",
        [
            {"kind": "formal", "title": "Validate and check",
             "content": "```java\nint books;\ndo {\n    System.out.print(\"Number of books: \");\n    books = input.nextInt();\n} while (books < 0);\n\nif (books > 5) System.out.println(\"Borrowing limit exceeded\");\nelse System.out.println(\"Within borrowing limit\");\n```"},
        ],
        "If the student enters 6 books, the program displays that the borrowing limit is exceeded (maximum 5).",
        "In the librarian past question, what should the program do if the number of books entered is negative?",
        [
            ("reject", "Reject the negative input and ask again until it is non-negative"),
            ("accept", "Accept the negative number and add it to the record"),
            ("zero", "Silently treat it as zero without telling the user"),
        ],
        "reject",
        "Right: the question says the number of books must not be negative, so validate and re-prompt.",
        {"reject": "Correct: validation keeps the record valid.",
         "accept": "Not quite: negative books are invalid input.",
         "zero": "Not quite: silently changing input hides the mistake."},
        {
            "accept": ("Not quite: negative books are explicitly disallowed.", "Use a loop to re-prompt while books < 0."),
            "zero": ("Not quite: the user should be told and asked again.", "Validate with a do-while condition."),
        },
        ["Scanner", "validation", "do-while", "limit"],
    ),
]

NEW_NODES["cos201-java-t12"] = [
    node(
        "t12-return-vs-void", "value-vs-void",
        "Past question: value-returning vs void methods",
        "A value-returning method declares a return type such as `int` or `double` and must return a matching value; its call can be assigned or used in an expression. A `void` method returns nothing; its call is a statement by itself.",
        [
            {"kind": "formal", "title": "Define and call",
             "content": "```java\nint add(int a, int b) { return a + b; }       // value-returning\nvoid printSum(int a, int b) { System.out.println(a + b); } // void\n\nint r = add(2, 3);   // legal\nprintSum(2, 3);      // legal statement\n```"},
        ],
        "`int r = add(2, 3);` uses the returned value; `printSum(2, 3);` returns nothing.",
        "Which statement correctly describes the difference between a value-returning method and a `void` method?",
        [
            ("expr", "A value-returning method can be used in an expression, while a `void` method is called as a statement"),
            ("assign", "A `void` method call can be assigned to an `int` variable"),
            ("noreturn", "A value-returning method does not need a `return` statement"),
        ],
        "expr",
        "Right: value-returning calls produce a value; void calls perform an action and produce no value.",
        {"expr": "Correct: call context differs because void has no value.",
         "assign": "Not quite: assigning a void call is a compile error.",
         "noreturn": "Not quite: a value-returning method must return a value on every path."},
        {
            "assign": ("Not quite: `void` produces no value to assign.", "Use the void call as a standalone statement."),
            "noreturn": ("Not quite: every path needs `return expression;`.", "The declared return type must be satisfied on all paths."),
        },
        ["return", "void", "method"],
    ),
    node(
        "t12-student-evaluate", "student-evaluate",
        "Past question: Student class evaluate(gpa)",
        "The Student class stores `id`, `name` and `gpa`, provides a constructor, getters and `setGPA`, and adds `evaluate(double gpa)` which returns `\"good standing\"` when the GPA is at least 2.0 and `\"under probation\"` otherwise.",
        [
            {"kind": "formal", "title": "The evaluate method",
             "content": "```java\npublic String evaluate(double gpa) {\n    if (gpa >= 2.0) return \"good standing\";\n    else return \"under probation\";\n}\n```"},
            {"kind": "concept", "title": "Testing two objects",
             "content": "Create two Student objects, read each with getters, change one with setGPA, then call evaluate on each and print the result."},
        ],
        "`s1.evaluate(3.2)` returns `\"good standing\"`; `s2.evaluate(1.5)` returns `\"under probation\"`.",
        "Using the past-question `evaluate(gpa)` method (good standing when gpa >= 2.0), what does `evaluate(3.2)` return?",
        [
            ("good", "`good standing`"),
            ("probation", "`under probation`"),
            ("number", "`3.2`"),
        ],
        "good",
        "Right: 3.2 is at least 2.0, so the method returns `good standing`.",
        {"good": "Correct: 3.2 >= 2.0.",
         "probation": "Not quite: that is for gpa below 2.0.",
         "number": "Not quite: evaluate returns a String, not the GPA."},
        {
            "probation": ("Not quite: 3.2 meets the good-standing threshold.", "Compare 3.2 with 2.0."),
            "number": ("Not quite: the method's return type is `String`.", "Return the appropriate string message."),
        },
        ["Student", "evaluate", "good standing", "under probation"],
    ),
]


def append_nodes(flow, new_nodes):
    """Append nodes to the end of a flow, linking all terminal outcomes forward."""
    ids = {n["id"] for n in flow["nodes"]}
    for n in new_nodes:
        if n["id"] in ids:
            raise SystemExit(f"duplicate new node id: {n['id']}")
    first = new_nodes[0]["id"]
    for n in flow["nodes"]:
        for outcome in n["outcomes"].values():
            if outcome.get("nextNodeId") is None:
                outcome["nextNodeId"] = first
    for idx, n in enumerate(new_nodes):
        nxt = new_nodes[idx + 1]["id"] if idx + 1 < len(new_nodes) else None
        for cid, outcome in n["outcomes"].items():
            if outcome["conceptStatus"] == "understood":
                outcome["nextNodeId"] = nxt
            else:
                outcome["nextNodeId"] = n["id"]
    flow["nodes"].extend(new_nodes)


def main():
    snapshot_path = None
    if "--snapshot" in sys.argv:
        snapshot_path = sys.argv[sys.argv.index("--snapshot") + 1]
    snapshot = {}
    if snapshot_path:
        with open(snapshot_path, encoding="utf-8") as f:
            snapshot = json.load(f)

    ids = [f"cos201-java-t{i}" for i in range(1, 17)]
    for tid in ids:
        path = os.path.join(HERE, f"{tid}.payload.json")
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        raw = (doc.get("learningGuide") or "") + (doc.get("learningGuide2") or "")
        flow = json.loads(raw)["sessionFlow"]

        if NEW_NODES.get(tid):
            append_nodes(flow, NEW_NODES[tid])
        validate(flow)
        enc = encode(flow)

        if snapshot and tid in snapshot:
            notes = snapshot[tid]["notes"]
        else:
            notes = doc.get("notes") or ""
        addition = NOTES_ADDITIONS.get(tid, "")
        if addition:
            marker = next(
                (line.strip() for line in addition.splitlines() if line.strip()),
                None,
            )
            if marker and marker not in notes:
                notes = notes.rstrip() + addition
            elif marker:
                # Already patched: keep the existing notes unchanged.
                pass
        notes = notes.rstrip() + ("\n" if notes else "")
        if not notes.strip():
            raise SystemExit(f"{tid}: empty notes")
        if len(notes) > 16384:
            raise SystemExit(f"{tid}: notes too long: {len(notes)} > 16384")

        out = {"topicId": tid, "notes": notes}
        out.update(enc)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False)

        print(f"{tid}: notes={len(notes)} flow={enc['total']} "
              f"({len(enc['learningGuide'])}+{len(enc['learningGuide2'])}) "
              f"nodes={len(flow['nodes'])}")


if __name__ == "__main__":
    main()
