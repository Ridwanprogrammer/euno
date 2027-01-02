/**
 * COS 201 — Computer Programming I past questions.
 *
 * Source papers:
 * - 2025/2026 First Semester Examination (COS 201 / CSC 201), photographed pages.
 * - 2026/2027 First Semester Assignment, official PDF.
 *
 * Questions are transcribed from the original papers and every answer is a
 * worked, exam-ready solution written for Euno.
 */

export const COS201_PAST_PAPERS = [
  {
    id: 'exam-2025-2026',
    kind: 'Examination',
    shortLabel: '2025/2026 Exam',
    session: '2025/2026',
    title: 'First Semester Examination',
    courseCode: 'COS 201 / CSC 201',
    courseTitle: 'Computer Programming I',
    institution: 'Federal University Gusau · Department of Computer Science',
    duration: '2 hours',
    units: '3',
    instructions: 'Answer any four (4) questions.',
    summary:
      'The complete 2025/2026 paper — OOP mechanisms, loops, factorial with large numbers, grade points, classes, identifiers, switch-style output, packages/imports, methods and encapsulation.',
    pages: [
      {
        src: '/past-questions/cos201/exam-2025-2026-page-1.jpg',
        label: 'Question paper — page 1',
        short: 'Questions 1–4',
        caption: 'Questions 1–4, including the grade-point table.',
      },
      {
        src: '/past-questions/cos201/exam-2025-2026-page-2.jpg',
        label: 'Question paper — page 2',
        short: 'Questions 4(b)–6',
        caption: 'Questions 4(b)–6, including the Student class template.',
      },
    ],
    questions: [
      {
        id: 'exam-2025-q1a',
        number: '1a',
        label: 'Question 1 (a)',
        title: 'Mechanisms that implement the object-oriented model',
        topics: [
          { id: 'cos201-java-t2', label: 'Classes, Objects, Encapsulation, Constructors' },
          { id: 'cos201-java-t3', label: 'Inheritance & Polymorphism' },
        ],
        question: `OOP language provides mechanisms that help in implementing the OO Model. Briefly explain that OOP concept.`,
        answer: `## What the examiner wants

A clear explanation of what the **object-oriented model** is and the **mechanisms Java provides** to implement it. Mention the four pillars — **encapsulation, inheritance, polymorphism and abstraction** — and connect each one to a Java feature.

### The object-oriented model

Object-oriented programming (OOP) organises a program around **objects** rather than around a list of instructions. An object bundles two things together:

- **State** — the data it holds (its attributes or instance variables), such as a student's name and GPA.
- **Behaviour** — the operations it can perform (its methods), such as \`getName()\` or \`setGPA()\`.

A **class** is the blueprint that describes the state and behaviour of its objects. An object is a concrete instance of that class, created with \`new\`. In OOP, objects cooperate by sending messages to one another — calling each other's methods — instead of one big procedure manipulating shared variables.

### The four mechanisms Java provides

| Mechanism | What it means | How Java implements it |
| --- | --- | --- |
| **Encapsulation** | Bundle data and the methods that operate on it into one unit, and hide internal details from outside code. | \`private\` fields with \`public\` getters and setters; a well-designed class exposes only the operations callers need. |
| **Inheritance** | Build a new class from an existing one so it reuses state and behaviour and adds or specialises its own. | \`extends\` keyword, e.g. \`class Dog extends Animal\`; supports the "is-a" relationship and code reuse. |
| **Polymorphism** | The same method call can behave differently depending on the actual object that receives it. | **Compile-time** overloading (same name, different parameters) and **runtime** overriding (\`@Override\` on a subclass method, called through a parent reference). |
| **Abstraction** | Focus on *what* an object does and hide *how* it does it. | \`abstract\` classes and \`interface\`s that declare behaviour for subclasses to implement. |

### Short example

\`\`\`java
class Student {
    private String name;          // encapsulated state
    private double gpa;

    public Student(String name, double gpa) {
        this.name = name;
        this.gpa = gpa;
    }

    public double getGpa() {      // controlled access
        return gpa;
    }

    public void study() {        // behaviour
        System.out.println(name + " is studying.");
    }
}
\`\`\`

### Exam tip

Open your answer with a one-sentence definition, then present the mechanisms as a labelled list or table. Adding the Java keyword associated with each pillar (private/public, extends, @Override, abstract/interface) shows the examiner you understand *how* OOP is implemented, not just the definitions.`,
      },
      {
        id: 'exam-2025-q1b',
        number: '1b',
        label: 'Question 1 (b)',
        title: 'Syntax and explanation of while and do-while loops',
        topics: [{ id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' }],
        question: `Write and explain the syntax of the following Java iteration constructs:

(i) while-loop
(ii) do-while loop.`,
        answer: `## 1. The \`while\` loop

\`\`\`java
while (condition) {
    // body: statements to repeat
    // update statement (to move toward the condition becoming false)
}
\`\`\`

**Explanation**

- The \`condition\` must be a \`boolean\` expression.
- It is tested **before** entering the body. If it is \`false\` on the first test, the body runs **zero times**.
- The body repeats as long as the condition is \`true\`.
- You must change the variables used in the condition inside the body (for example \`i++\`); otherwise the loop never ends.

**Example: counting from 1 to 5**

\`\`\`java
int i = 1;
while (i <= 5) {
    System.out.println(i);
    i++;
}
\`\`\`

Output: \`1 2 3 4 5\` on separate lines.

## 2. The \`do-while\` loop

\`\`\`java
do {
    // body: statements to repeat
    // update statement
} while (condition);
\`\`\`

**Explanation**

- The body runs **first**, and the condition is tested **after** the body.
- Because the test comes at the end, the body always runs **at least once**, even if the condition is false at the start.
- Notice the **semicolon** after \`while (condition);\` — it is required.

**Example: still prints once even though the condition is false**

\`\`\`java
int number = 10;
do {
    System.out.println("Runs once: " + number);
    number++;
} while (number < 5);
\`\`\`

Output: \`Runs once: 10\`. The condition \`11 < 5\` is false, but the body has already executed.

## Key difference

| | \`while\` | \`do-while\` |
| --- | --- | --- |
| Where the condition is tested | Before the body | After the body |
| Minimum number of executions | 0 | 1 |
| Best used for | Repeating when the number of runs may be zero | Menus and input validation where you need to try at least once |

Both loops are **entry-controlled** vs **exit-controlled**: \`while\` is entry-controlled and \`do-while\` is exit-controlled.`,
      },
      {
        id: 'exam-2025-q1c',
        number: '1c',
        label: 'Question 1 (c)',
        title: 'Factorial of 1000 using a for loop',
        topics: [{ id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' }],
        question: `Write a Java program that will compute factorial of 1000 using a for ... loop.`,
        answer: `## Why this question is a trap

The factorial of \`n\` is:

$$
n! = 1 \\times 2 \\times 3 \\times \\cdots \\times n
$$

So \`1000!\` is a number with **2,568 digits**. The largest value an \`int\` can store is about 2.1 billion — factorials overflow \`int\` after 12! and \`long\` after 20!. A \`double\` can hold the size but only to about 15–17 significant digits, so the answer would be inaccurate.

The right tool is Java's **\`BigInteger\`** class from \`java.math\`, which stores arbitrarily large integers exactly.

## Complete program

\`\`\`java
import java.math.BigInteger;

public class Factorial1000 {
    public static void main(String[] args) {
        BigInteger factorial = BigInteger.ONE;

        for (int i = 2; i <= 1000; i++) {
            factorial = factorial.multiply(BigInteger.valueOf(i));
        }

        System.out.println("1000! = " + factorial);
        System.out.println("Number of digits: " + factorial.toString().length());
    }
}
\`\`\`

## How it works

1. \`BigInteger.ONE\` starts the accumulator at 1 (the multiplicative identity).
2. The \`for\` loop runs from \`i = 2\` through \`1000\`, inclusive.
3. \`factorial.multiply(BigInteger.valueOf(i))\` multiplies the running total by \`i\`. \`BigInteger\` objects are **immutable**, so the result must be assigned back to \`factorial\`.
4. The final \`toString().length()\` prints \`2568\`, confirming the answer has 2,568 digits.

## What if you used int or long?

\`\`\`java
int fact = 1;
for (int i = 1; i <= 1000; i++) {
    fact = fact * i;   // overflows silently and produces a meaningless value
}
\`\`\`

Java does **not** throw an error on integer overflow — it wraps around — so this program would compile and run but print a completely wrong result. For exam marks, always mention why \`BigInteger\` is required.

> If your course has not introduced \`BigInteger\`, it is still worth writing the loop with \`int\` **and** adding a note that the result overflows. A correct loop with an honest overflow note is much better than claiming an \`int\` can hold \`1000!\`.`,
      },
      {
        id: 'exam-2025-q2a',
        number: '2a',
        label: 'Question 2 (a)',
        title: 'Properties of Java classes',
        topics: [{ id: 'cos201-java-t2', label: 'Classes, Objects, Encapsulation, Constructors' }],
        question: `What are the properties of Java classes?`,
        answer: `## Definition first

A **class** in Java is a template or blueprint from which objects are created. It groups data (fields) and the methods that operate on that data into one type.

## Properties of a Java class

1. **Name and declaration** — a class is declared with the \`class\` keyword followed by a name, e.g. \`public class Student\`. The name must be a valid Java identifier and by convention starts with an uppercase letter.
2. **Fields / instance variables** — variables declared inside the class that hold the state of each object. They can be \`private\`, \`public\`, \`protected\` or package-private.
3. **Methods / behaviour** — functions declared inside the class that define what objects can do. They can be \`static\` (belong to the class) or instance methods (belong to an object).
4. **Constructors** — special methods with the same name as the class and no return type. They initialise a new object and are called with \`new\`. A class gets a default no-argument constructor only if no constructor is written.
5. **Encapsulation and access control** — fields are usually \`private\` and exposed through \`public\` getters and setters. Java provides four access levels: \`private\`, protected (default/package), \`protected\` and \`public\`.
6. **Inheritance** — one class can extend another using \`extends\`. Java supports single inheritance of classes, so a class has one direct superclass (all classes ultimately inherit from \`Object\`).
7. **Polymorphism** — methods can be overloaded (same name, different parameter lists) or overridden in subclasses; a subclass object can be referenced by its parent type.
8. **Abstraction** — a class can be declared \`abstract\` (cannot be instantiated, may contain abstract methods) or can implement one or more \`interface\`s.
9. **Composition** — a class can contain references to objects of other classes as fields (a "has-a" relationship), as an \`ArrayList\` field does inside a class.
10. **Static and final members** — \`static\` fields and methods belong to the class itself; \`final\` fields cannot be reassigned; a \`final\` class cannot be extended.
11. **\`this\` reference** — inside an instance method or constructor, \`this\` refers to the current object, which lets a constructor parameter have the same name as a field.
12. **Nested and inner classes** — a class can be declared inside another class; that is useful for helper types.
13. **One public top-level class per file** — a \`.java\` file may contain several classes, but at most one \`public\` top-level class, whose name must match the file name.
14. **Objects are accessed through references** — a variable of class type stores a reference to an object; the object itself is created in memory with \`new\` and becomes garbage-collected when no reference remains.

## Compact example showing several properties

\`\`\`java
public class Student {
    private String name;            // encapsulated field
    private int level;

    public Student(String name, int level) {  // constructor
        this.name = name;           // 'this' disambiguates fields
        this.level = level;
    }

    public String getName() {        // accessor
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public void display() {          // behaviour
        System.out.println(name + " is in " + level + "L");
    }
}
\`\`\`

## Exam tip

The question is broad, so list properties as separate points with a short explanation each. Mentioning encapsulation, constructor rules, single inheritance, access modifiers and the "one public class per file" rule will earn marks across the syllabus.`,
      },
      {
        id: 'exam-2025-q2b',
        number: '2b',
        label: 'Question 2 (b)',
        title: 'Grade-point program from registration number and scores',
        topics: [
          { id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' },
          { id: 'cos201-java-t11', label: 'Strings & Console Input' },
        ],
        question: `Write a Java program that reads your registration number, name, examination scores, test scores and computes total marks. The program should test and assign appropriate grade points based on the table below. The program should print your registration number, name, and grade points.

| Total Marks | 0 – 39 | 40 – 44 | 45 – 49 | 50 – 59 | 60 – 69 | 70 – 100 |
| --- | --- | --- | --- | --- | --- | --- |
| Grade Points | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 |`,
        answer: `## Complete program

\`\`\`java
import java.util.Scanner;

public class GradePointCalculator {

    // Map a total mark to its grade point.
    public static double gradePoint(int total) {
        if (total >= 70 && total <= 100) {
            return 5.0;
        } else if (total >= 60) {
            return 4.0;
        } else if (total >= 50) {
            return 3.0;
        } else if (total >= 45) {
            return 2.0;
        } else if (total >= 40) {
            return 1.0;
        } else {
            return 0.0;
        }
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("Enter registration number: ");
        String regNumber = input.nextLine();

        System.out.print("Enter student name: ");
        String name = input.nextLine();

        System.out.print("Enter examination score (0-100): ");
        int examScore = input.nextInt();

        System.out.print("Enter test score (0-100): ");
        int testScore = input.nextInt();

        int totalMarks = examScore + testScore;

        // If the two scores are not both out of 100, check the weighting
        // given in your exam instructions. Here we sum them out of 100.
        if (totalMarks > 100) {
            totalMarks = 100;
        }

        double gp = gradePoint(totalMarks);

        System.out.println();
        System.out.println("=== RESULT ===");
        System.out.println("Registration Number: " + regNumber);
        System.out.println("Name: " + name);
        System.out.println("Total Marks: " + totalMarks);
        System.out.println("Grade Point: " + gp);

        input.close();
    }
}
\`\`\`

## Sample run

\`\`\`text
Enter registration number: CSC/2024/001
Enter student name: Aisha Bello
Enter examination score (0-100): 54
Enter test score (0-100): 18

=== RESULT ===
Registration Number: CSC/2024/001
Name: Aisha Bello
Total Marks: 72
Grade Point: 5.0
\`\`\`

## How the grade-point chain works

The conditions are checked **top to bottom**, so each \`else if\` only needs the lower bound:

- \`total >= 70\` → 5.0
- \`total >= 60\` → 4.0 (already failed the first test, so it must be below 70)
- \`total >= 50\` → 3.0
- \`total >= 45\` → 2.0
- \`total >= 40\` → 1.0
- anything below 40 → 0.0

Putting the highest threshold first avoids gaps and overlaps. Using a separate \`gradePoint()\` method also makes the program easier to read and test.

> **Important:** read the wording of your own exam carefully. If it says the exam is out of 70 and the test is out of 30, compute \`total = examScore + testScore\` only when both are already scaled to those maxima; otherwise scale them first (for example \`examScore * 70 / examMax\`).`,
      },
      {
        id: 'exam-2025-q3a',
        number: '3a',
        label: 'Question 3 (a)',
        title: 'Dog class and TestDog driver class',
        topics: [{ id: 'cos201-java-t2', label: 'Classes, Objects, Encapsulation, Constructors' }],
        question: `Write a Java program that creates a Java class named "Dog". Where, the class attributes are breed, age, and color. The class methods are setBreed(), setAge(), setColor(), and printDetails() to assign values to the dog breed, age, color and display these attributes respectively. Create another class named "TestDog", and create an object named obj of Dog class to access its methods.`,
        answer: `## Design

- **Class \`Dog\`** — three \`private\` attributes (\`breed\`, \`age\`, \`color\`), three public setter methods, and a \`printDetails()\` method.
- **Class \`TestDog\`** — contains \`main()\`, creates one \`Dog\` object named \`obj\`, calls the setters, then prints the details.

Since both classes are shown in one file, only \`TestDog\` is declared \`public\` so the file is saved as \`TestDog.java\`. (If each class is in its own file, both can be \`public\`.)

## Code

\`\`\`java
class Dog {
    private String breed;
    private int age;
    private String color;

    public void setBreed(String breed) {
        this.breed = breed;
    }

    public void setAge(int age) {
        this.age = age;
    }

    public void setColor(String color) {
        this.color = color;
    }

    public void printDetails() {
        System.out.println("Breed: " + breed);
        System.out.println("Age: " + age + " year(s)");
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
\`\`\`

## Output

\`\`\`text
Breed: German Shepherd
Age: 3 year(s)
Color: Brown
\`\`\`

## Explanation

1. \`Dog obj = new Dog();\` creates an object of the \`Dog\` class and stores its reference in \`obj\`.
2. \`obj.setBreed("German Shepherd")\` assigns the value to the private field \`breed\`. The \`this\` keyword refers to the current object, so \`this.breed\` is the field and \`breed\` on the right is the parameter.
3. \`obj.printDetails()\` reads the stored fields and displays them.

The setters are \`void\` because they only change state; \`printDetails()\` is also \`void\` because it prints instead of returning a value.`,
      },
      {
        id: 'exam-2025-q3b',
        number: '3b',
        label: 'Question 3 (b)',
        title: 'Maximum of two integers entered by the user',
        topics: [{ id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' }],
        question: `Write a Java program that reads two integer numbers from the user. The program should test and print the maximum of the two numbers.`,
        answer: `## Using an \`if-else\` statement

\`\`\`java
import java.util.Scanner;

public class MaximumOfTwo {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("Enter first integer: ");
        int first = input.nextInt();

        System.out.print("Enter second integer: ");
        int second = input.nextInt();

        int maximum;

        if (first > second) {
            maximum = first;
        } else if (second > first) {
            maximum = second;
        } else {
            // Both numbers are equal; either one is the maximum.
            maximum = first;
        }

        System.out.println("The maximum of " + first + " and " + second + " is " + maximum);

        input.close();
    }
}
\`\`\`

## Sample run

\`\`\`text
Enter first integer: 27
Enter second integer: 14
The maximum of 27 and 14 is 27
\`\`\`

## Shorter alternative with \`Math.max\`

\`\`\`java
int maximum = Math.max(first, second);
System.out.println("Maximum: " + maximum);
\`\`\`

## Explanation

- \`Scanner.nextInt()\` reads an integer from the keyboard.
- The \`if-else\` tests the three possible cases: first is larger, second is larger, or both are equal.
- Handling equality explicitly helps if the question asks for "the maximum and whether they are equal"; otherwise \`Math.max(first, second)\` gives the same answer for equal values.`,
      },
      {
        id: 'exam-2025-q4a',
        number: '4a',
        label: 'Question 4 (a)',
        title: 'Identifiers, naming rules and reserved keywords',
        topics: [{ id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' }],
        question: `(i) What are Identifiers in JAVA, and what are the several points to remember about identifiers?

(ii) What would happen if you used Java keywords as a variable or identifier in your Java program?`,
        answer: `## (i) Identifiers in Java

An **identifier** is the name you give to a programming element — a class, interface, variable, method, package, constant, or label — so that it can be referred to in a program.

### Points to remember about identifiers

1. **Starting character** — must begin with a letter (\`A–Z\` or \`a–z\`), an underscore (\`_\`), or a dollar sign (\`$\`). It **cannot** begin with a digit.
2. **Allowed characters** — after the first character, letters, digits, underscores and dollar signs are allowed. Spaces, hyphens, and operators are not.
3. **No Java keywords** — reserved words such as \`int\`, \`class\`, \`for\`, \`while\`, \`return\` cannot be used as identifiers. \`true\`, \`false\`, \`null\` are literals and are also not valid identifiers.
4. **Case-sensitive** — \`total\`, \`Total\` and \`TOTAL\` are three different identifiers.
5. **No length limit** — Java allows identifiers of any length, but short, descriptive names are best practice.
6. **Conventions** — class names use \`PascalCase\` (\`BankAccount\`), variables and methods use \`camelCase\` (\`accountBalance\`, \`getName\`), constants use \`UPPER_SNAKE_CASE\` (\`MAX_SIZE\`), and packages use lowercase (\`com.euno.study\`).

**Valid examples:** \`studentName\`, \`_count\`, \`$price\`, \`level100\`, \`MAX_MARKS\`

**Invalid examples:** \`2ndYear\` (starts with a digit), \`student name\` (space), \`total-marks\` (hyphen), \`int\` (keyword), \`for\` (keyword)

## (ii) Using a Java keyword as a variable name

Java keywords are **reserved words** that have a fixed meaning in the language. If you try to use one as a variable or identifier, the program **fails to compile** with a compiler error.

Example:

\`\`\`java
int class = 10;   // compile-time error
int int = 5;      // compile-time error
\`\`\`

The compiler reports something like:

\`\`\`text
error: not a statement
\`\`\`

or

\`\`\`text
error: <identifier> expected
\`\`\`

No \`.class\` file is produced and the program cannot run until the names are changed. This is why identifiers must avoid all reserved keywords, even if the word feels meaningful (use \`className\`, \`intValue\` or \`number\` instead).`,
      },
      {
        id: 'exam-2025-q4b',
        number: '4b',
        label: 'Question 4 (b)',
        title: 'Output of nested for-loop fragments',
        topics: [{ id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' }],
        question: `What will be the output of the following codes?

(i)
\`\`\`java
for (int j=0; j<10; j++)
{
    For (int i=0; i<20; i++)
    {
        System.out.print("@" + " ");
    }
    System.out.println();
}
\`\`\`

(ii)
\`\`\`java
for (int j=1; j<10; j++)
{
    For (int i=0; i<j; i++)
    {
        System.out.print("@" + " ");
    }
    System.out.println();
}
\`\`\``,
        answer: `## A note on the capital \`For\`

Java is case-sensitive: \`For\` with a capital F is **not** the \`for\` keyword. Written exactly as shown, both fragments would fail to compile with a "cannot find symbol" error. We assume the capital \`For\` is a printing/OCR slip and that the intended keyword is \`for\`.

## (i) Output

The outer loop (\`j = 0\` to \`9\`) runs **10 times**. For each outer iteration, the inner loop (\`i = 0\` to \`19\`) runs **20 times** and prints \`"@ "\` (an \`@\` followed by a space). \`System.out.println()\` then moves to the next line.

So the program prints **10 identical lines**, each containing 20 \`@\` symbols separated by spaces:

\`\`\`text
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @ @
\`\`\`

*10 lines × 20 = 200 printed \`@\` symbols.*

## (ii) Output

Now the outer loop starts at \`j = 1\` and runs while \`j < 10\` — so \`j\` takes the values **1, 2, 3, 4, 5, 6, 7, 8, 9** (9 lines). The inner loop runs while \`i < j\`, so on line \`j\` it prints exactly \`j\` symbols.

\`\`\`text
@
@ @
@ @ @
@ @ @ @
@ @ @ @ @
@ @ @ @ @ @
@ @ @ @ @ @ @
@ @ @ @ @ @ @ @
@ @ @ @ @ @ @ @ @
\`\`\`

*(Each row above ends with a trailing space.)* The shape is a **triangle**, and the total number of printed \`@\` symbols is \`1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 = 45\`.

## Key takeaway

- The **outer loop** controls the number of rows.
- The **inner loop** controls how many symbols appear in each row.
- In (i) the inner limit is fixed (\`20\`); in (ii) it depends on the current outer value (\`j\`), which is what creates the growing triangle.`,
      },
      {
        id: 'exam-2025-q5a',
        number: '5a',
        label: 'Question 5 (a)',
        title: 'Rules for classes, import statements and package statements',
        topics: [{ id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' }],
        question: `What are the rules for using the Classes, import statements, and package statements in a source file?`,
        answer: `## Source-file order

A Java source file (\`.java\`) is read by the compiler in a fixed order:

1. An optional **\`package\`** statement
2. Zero or more **\`import\`** statements
3. **Type declarations** (\`class\`, \`interface\`, \`enum\`, \`record\`)

Comments and whitespace may appear anywhere. No executable statements can appear outside a type declaration.

\`\`\`java
package com.euno.demo;          // 1. package (optional, at most one)

import java.util.Scanner;        // 2. imports

public class Demo {              // 3. class declaration
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
    }
}
\`\`\`

## Rules for the package statement

- If present, the \`package\` statement must be the **first statement** in the file (only comments may come before it).
- There can be **at most one** package statement per file.
- If a file has no package statement, its classes belong to the **default (unnamed) package**.
- The package name matches the folder structure relative to the source root: \`package com.euno.demo;\` means the file lives in \`com/euno/demo/\`.
- Package names are lowercase by convention.
- A type in one package cannot be imported from the default package.

## Rules for the import statement

- Imports must come **after the package statement** and **before** any type declaration.
- Syntax: \`import java.util.Scanner;\` imports one type; \`import java.util.*;\` imports all types in that package.
- Importing the same package or \`java.lang\` is unnecessary: \`String\`, \`System\`, \`Math\` etc. are imported automatically, and classes in the same package are visible without imports.
- Imports do not copy code into the file — they are only a shorthand that saves writing the fully qualified name (e.g. \`java.util.Scanner\`).
- \`import static\` can import static members, e.g. \`import static java.lang.Math.max;\`.
- Unused or duplicate imports are allowed by the compiler but are poor style.

## Rules for class (type) declarations

- The file name must match the name of the \`public\` top-level class and end with \`.java\`: \`public class Demo\` must be saved as \`Demo.java\`.
- A source file can contain **only one public top-level class**, but any number of non-public top-level classes.
- Each class is compiled into its own \`.class\` file (\`Demo.class\`, \`BankAccount.class\`, ...).
- \`main()\` must be declared as \`public static void main(String[] args)\` inside the class you run with \`java\`. A file can contain several classes with \`main()\` if needed.
- Class names are case-sensitive and must follow identifier rules.

## Exam-summary table

| Item | Rule |
| --- | --- |
| \`package\` | Optional, at most one, must be the first statement, lowercase, matches folder path |
| \`import\` | After \`package\` and before classes; one explicit import or wildcard; \`java.lang\` and same-package classes need no import |
| \`class\` | One \`public\` top-level class per file; file name must match; multiple non-public classes allowed |
| Order | package → imports → classes |`,
      },
      {
        id: 'exam-2025-q5b',
        number: '5b',
        label: 'Question 5 (b)',
        title: 'Employee class with a name constructor, setters and getters',
        topics: [{ id: 'cos201-java-t2', label: 'Classes, Objects, Encapsulation, Constructors' }],
        question: `Write a Java program that creates a class named Employee. The class has four Java instance variables — name, age, designation and salary. The class also has one explicitly defined constructor, which takes the name parameter, and the behaviours/methods setAge(), setDesignation() and setSalary() to assign values to age, designation and salary of the employee respectively, and getName(), getAge(), getDesignation() and getSalary() to return employee details. Create another Java class named "EmployeeTest", which creates two instances of the class Employee and invokes the methods for each object to assign and return details for each variable.`,
        answer: `## Key design points

- Four **private instance variables**: \`name\`, \`age\`, \`designation\`, \`salary\`.
- **One explicit constructor** that accepts only \`name\`. Because we write a constructor, Java does not add a default constructor; any \`new Employee(...)\` must supply the name.
- \`age\`, \`designation\` and \`salary\` are assigned through their **setters**.
- **Getters** return each value. \`getName()\` returns the name set by the constructor.
- \`EmployeeTest\` creates **two** \`Employee\` objects and exercises every method on both.

## Employee.java

\`\`\`java
public class Employee {
    private String name;
    private int age;
    private String designation;
    private double salary;

    // Explicit constructor: takes only the name.
    public Employee(String name) {
        this.name = name;
    }

    public void setAge(int age) {
        this.age = age;
    }

    public void setDesignation(String designation) {
        this.designation = designation;
    }

    public void setSalary(double salary) {
        this.salary = salary;
    }

    public String getName() {
        return name;
    }

    public int getAge() {
        return age;
    }

    public String getDesignation() {
        return designation;
    }

    public double getSalary() {
        return salary;
    }
}
\`\`\`

## EmployeeTest.java

\`\`\`java
public class EmployeeTest {
    public static void main(String[] args) {
        // First employee
        Employee first = new Employee("Musa Ibrahim");
        first.setAge(32);
        first.setDesignation("Software Engineer");
        first.setSalary(450000.00);

        // Second employee
        Employee second = new Employee("Aisha Bello");
        second.setAge(28);
        second.setDesignation("Data Analyst");
        second.setSalary(380000.00);

        System.out.println("=== Employee 1 ===");
        System.out.println("Name: " + first.getName());
        System.out.println("Age: " + first.getAge());
        System.out.println("Designation: " + first.getDesignation());
        System.out.println("Salary: N" + first.getSalary());

        System.out.println();
        System.out.println("=== Employee 2 ===");
        System.out.println("Name: " + second.getName());
        System.out.println("Age: " + second.getAge());
        System.out.println("Designation: " + second.getDesignation());
        System.out.println("Salary: N" + second.getSalary());
    }
}
\`\`\`

## Output

\`\`\`text
=== Employee 1 ===
Name: Musa Ibrahim
Age: 32
Designation: Software Engineer
Salary: N450000.0

=== Employee 2 ===
Name: Aisha Bello
Age: 28
Designation: Data Analyst
Salary: N380000.0
\`\`\`

## Explanation

- \`new Employee("Musa Ibrahim")\` runs the constructor, which stores the name in \`this.name\`.
- Calling \`setAge\`, \`setDesignation\` and \`setSalary\` sets the remaining fields on that specific object.
- Because \`first\` and \`second\` are separate objects, each has its own copy of the four fields — changing one does not affect the other.
- All four getters return values, so they are called inside \`System.out.println(...)\`.`,
      },
      {
        id: 'exam-2025-q6a',
        number: '6a',
        label: 'Question 6 (a)',
        title: 'Value-returning methods versus void methods',
        topics: [{ id: 'cos201-java-t12', label: 'Methods & Parameter Passing' }],
        question: `Some methods return a value, others do not. Describe the differences between them in (i) how the methods are defined, and (ii) how the methods are called.`,
        answer: `## (i) How they are defined

**Value-returning method**

- The declaration names a **return type** (for example \`int\`, \`double\`, \`String\`, \`boolean\`, or a class type) instead of \`void\`.
- The body must execute a \`return\` statement that supplies a value of that type on every possible path.
- The \`return\` value ends the method immediately.

\`\`\`java
public int add(int a, int b) {
    return a + b;
}

public double average(double first, double second) {
    return (first + second) / 2.0;
}
\`\`\`

**void method**

- The declaration uses the keyword **\`void\`** as the return type.
- It does not return a value to the caller, so it does not need a \`return\` statement.
- It may still use a bare \`return;\` to exit early, but \`return expression;\` is a compile error.
- It usually works by side effect: printing, updating a field, modifying an array, or saving a file.

\`\`\`java
public void greet(String name) {
    System.out.println("Hello, " + name);
}

public void deposit(double amount) {
    balance = balance + amount;   // changes object state instead of returning a value
}
\`\`\`

## (ii) How they are called

A **value-returning method** produces a result, so the call can be used anywhere an expression of that type is allowed:

- **Assign it to a variable:** \`int total = add(5, 7);\`
- **Use it in an expression or condition:** \`if (getScore() >= 70) ...\`
- **Pass it as an argument:** \`System.out.println(add(2, 3));\`
- **Call it bare only if you do not need the result** (legal, but unusual).

A **void method** produces no value, so it is called as a **standalone statement**:

- \`greet("Musa");\`
- \`account.deposit(2000);\`

Trying to use a void call in an assignment — \`int x = greet("Musa");\` — is a compile-time error.

## Comparison table

| | Value-returning method | \`void\` method |
| --- | --- | --- |
| Return type | \`int\`, \`double\`, \`String\`, ... | \`void\` |
| \`return\` statement | Must return a value of the declared type | None needed; bare \`return;\` allowed |
| Call form | Used in an expression, assignment or argument | Standalone statement |
| Typical purpose | Compute and hand back a result | Perform an action / change state / print |
| Example | \`int sum = add(2, 3);\` | \`obj.printDetails();\` |

## Choosing between them

If the caller needs the answer, make the method return it and let the caller decide what to do with it. Use \`void\` for actions — printing output, updating an object, or displaying a report — where there is no single value to hand back.`,
      },
      {
        id: 'exam-2025-q6b',
        number: '6b',
        label: 'Question 6 (b)',
        title: 'Student class test program with evaluate()',
        topics: [
          { id: 'cos201-java-t2', label: 'Classes, Objects, Encapsulation, Constructors' },
          { id: 'cos201-java-t12', label: 'Methods & Parameter Passing' },
        ],
        question: `The following source code creates a Student class template:

\`\`\`java
private int id;
private String name;
private double gpa;
public Student(int id, String name, double gpa){
    this.id = id;
    this.name = name;
    this.gpa = gpa;
}
public int getId(){
    return id;
}
public String getName(){
    return name;
}
public double getGPA(){
    return gpa;
}
public void setGPA(double newGPA){
    gpa = newGPA;
}
\`\`\`

Write a test program for the Student class. Create two student objects. Test all accessor and mutator methods. Add a method called evaluate(gpa). This method will return strings "good standing" or "under probation" according to the value of gpa.`,
        answer: `## The completed Student class

Add the \`evaluate(double gpa)\` method to the template. A GPA of **2.0 or above** is treated as good standing; anything below 2.0 is probation. (If your lecturer uses a different threshold, change the single constant \`PASS_MARK\`.)

\`\`\`java
public class Student {
    private int id;
    private String name;
    private double gpa;

    public static final double PASS_MARK = 2.0;

    public Student(int id, String name, double gpa) {
        this.id = id;
        this.name = name;
        this.gpa = gpa;
    }

    public int getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public double getGPA() {
        return gpa;
    }

    public void setGPA(double newGPA) {
        gpa = newGPA;
    }

    // Returns a standing string based on the supplied GPA.
    public String evaluate(double gpa) {
        if (gpa >= PASS_MARK) {
            return "good standing";
        } else {
            return "under probation";
        }
    }
}
\`\`\`

## StudentTest program

\`\`\`java
public class StudentTest {
    public static void main(String[] args) {
        // Create two student objects
        Student first = new Student(101, "Aisha Bello", 3.45);
        Student second = new Student(102, "Musa Ibrahim", 1.75);

        // Test all accessor methods
        System.out.println("=== First student (initial) ===");
        System.out.println("ID: " + first.getId());
        System.out.println("Name: " + first.getName());
        System.out.println("GPA: " + first.getGPA());
        System.out.println("Standing: " + first.evaluate(first.getGPA()));

        System.out.println();
        System.out.println("=== Second student (initial) ===");
        System.out.println("ID: " + second.getId());
        System.out.println("Name: " + second.getName());
        System.out.println("GPA: " + second.getGPA());
        System.out.println("Standing: " + second.evaluate(second.getGPA()));

        // Test the mutator method setGPA()
        first.setGPA(3.80);
        second.setGPA(2.10);

        System.out.println();
        System.out.println("=== After setGPA() ===");
        System.out.println(first.getName() + " -> GPA " + first.getGPA()
                + ", " + first.evaluate(first.getGPA()));
        System.out.println(second.getName() + " -> GPA " + second.getGPA()
                + ", " + second.evaluate(second.getGPA()));
    }
}
\`\`\`

## Output

\`\`\`text
=== First student (initial) ===
ID: 101
Name: Aisha Bello
GPA: 3.45
Standing: good standing

=== Second student (initial) ===
ID: 102
Name: Musa Ibrahim
GPA: 1.75
Standing: under probation

=== After setGPA() ===
Aisha Bello -> GPA 3.8, good standing
Musa Ibrahim -> GPA 2.1, good standing
\`\`\`

## Explanation

- The constructor initialises all three fields. \`this.id\`, \`this.name\` and \`this.gpa\` refer to the object's fields, while the parameters have the same names.
- The three accessors (\`getId\`, \`getName\`, \`getGPA\`) return the stored values without changing them.
- \`setGPA(double newGPA)\` is the mutator required by the question; it updates \`gpa\`.
- \`evaluate(double gpa)\` is a **value-returning method**: it returns \`"good standing"\` when \`gpa >= 2.0\`, otherwise \`"under probation"\`.
- Two separate objects are created, so changing \`first\`'s GPA does not affect \`second\`.`,
      },
    ],
  },
  {
    id: 'assignment-2026-2027',
    kind: 'Assignment',
    shortLabel: '2026/2027 Assignment',
    session: '2026/2027',
    title: 'First Semester Assignment',
    courseCode: 'COS 201',
    courseTitle: 'Computer Programming I',
    institution: 'Federal University Gusau · Department of Computer Science',
    duration: 'Submitted Friday, 4 December 2026',
    units: '',
    instructions: 'Answer all questions.',
    summary:
      'The 2026/2027 COS 201 assignment — class design for RechargeAccount, a librarian borrowing checker, and a switch-based day-of-week fragment.',
    pages: [
      {
        src: '/past-questions/cos201/assignment-2026-2027-page-1.jpg',
        label: 'Assignment sheet — page 1',
        short: 'Question 1 · Q2 start',
        caption: 'Question 1 and the start of Question 2.',
      },
      {
        src: '/past-questions/cos201/assignment-2026-2027-page-2.jpg',
        label: 'Assignment sheet — page 2',
        short: 'Question 2 · end',
        caption: 'The end of Question 2.',
      },
    ],
    questions: [
      {
        id: 'assignment-2026-q1',
        number: '1',
        label: 'Question 1',
        title: 'RechargeAccount class and test program',
        topics: [
          { id: 'cos201-java-t2', label: 'Classes, Objects, Encapsulation, Constructors' },
          { id: 'cos201-java-t12', label: 'Methods & Parameter Passing' },
        ],
        question: `(a) Design a class named RechargeAccount to represent a mobile phone recharge account. The class should contain the following:
i. A variable named accountID to store the account identification number.
ii. A variable named customerName to store the customer's name.
iii. A variable named phoneNumber to store the customer's phone number.
iv. A variable named balance to store the available recharge balance.
v. A variable named bonusRate to store the recharge bonus rate.
vi. A no-argument constructor that initializes the account with default values.
vii. A parameterized constructor that initializes the account ID, customer name, phone number, balance, and bonus rate.
viii. Accessor and mutator methods for accountID, customerName, phoneNumber, and bonusRate, and an accessor method for balance.
ix. A method named recharge(double amount) that adds a specified amount to the account balance.
x. A method named makeCall(double cost) that deducts the specified call cost from the account balance, provided sufficient balance is available.

(b) Write a test program that creates a RechargeAccount object with account ID 1025347575, customer name Musa Ibrahim, phone number 0800000000, balance of N5,000, and bonus rate of 10%. The program should recharge the account with N2,000, make a call costing N750, and display the customer's name, phone number, account balance, and bonus rate.`,
        answer: `## (a) RechargeAccount.java

\`\`\`java
public class RechargeAccount {
    private String accountID;
    private String customerName;
    private String phoneNumber;
    private double balance;
    private double bonusRate;

    // No-argument constructor: default values
    public RechargeAccount() {
        this.accountID = "0000000000";
        this.customerName = "Unknown Customer";
        this.phoneNumber = "0000000000";
        this.balance = 0.0;
        this.bonusRate = 0.0;
    }

    // Parameterized constructor
    public RechargeAccount(String accountID, String customerName,
                           String phoneNumber, double balance, double bonusRate) {
        this.accountID = accountID;
        this.customerName = customerName;
        this.phoneNumber = phoneNumber;
        this.balance = balance;
        this.bonusRate = bonusRate;
    }

    // Accessors
    public String getAccountID() {
        return accountID;
    }

    public String getCustomerName() {
        return customerName;
    }

    public String getPhoneNumber() {
        return phoneNumber;
    }

    public double getBalance() {
        return balance;
    }

    public double getBonusRate() {
        return bonusRate;
    }

    // Mutators
    public void setAccountID(String accountID) {
        this.accountID = accountID;
    }

    public void setCustomerName(String customerName) {
        this.customerName = customerName;
    }

    public void setPhoneNumber(String phoneNumber) {
        this.phoneNumber = phoneNumber;
    }

    public void setBonusRate(double bonusRate) {
        this.bonusRate = bonusRate;
    }

    // Add a recharge amount to the balance.
    public void recharge(double amount) {
        if (amount > 0) {
            balance = balance + amount;
        }
    }

    // Deduct a call cost only if the balance is sufficient.
    public void makeCall(double cost) {
        if (cost <= balance) {
            balance = balance - cost;
            System.out.println("Call of N" + cost + " completed. Remaining balance: N" + balance);
        } else {
            System.out.println("Insufficient balance. Call of N" + cost + " declined.");
        }
    }
}
\`\`\`

## (b) RechargeAccountTest.java

\`\`\`java
public class RechargeAccountTest {
    public static void main(String[] args) {
        RechargeAccount account = new RechargeAccount(
                "1025347575", "Musa Ibrahim", "0800000000", 5000.0, 0.10);

        account.recharge(2000.0);
        account.makeCall(750.0);

        System.out.println("Customer Name: " + account.getCustomerName());
        System.out.println("Phone Number: " + account.getPhoneNumber());
        System.out.println("Account Balance: N" + account.getBalance());
        System.out.println("Bonus Rate: " + (account.getBonusRate() * 100) + "%");
    }
}
\`\`\`

## Output

\`\`\`text
Call of N750.0 completed. Remaining balance: N6250.0
Customer Name: Musa Ibrahim
Phone Number: 0800000000
Account Balance: N6250.0
Bonus Rate: 10.0%
\`\`\`

## Explanation

1. The **no-argument constructor** sets safe defaults (empty zero balance, zero bonus rate) so \`new RechargeAccount()\` always produces a usable object.
2. The **parameterized constructor** sets all five fields from the supplied arguments. \`bonusRate\` is stored as a decimal fraction: 10% is \`0.10\`, and displayed by multiplying by 100.
3. The **accessors** (getters) return fields; **mutators** (setters) change \`accountID\`, \`customerName\`, \`phoneNumber\` and \`bonusRate\`. There is deliberately **no setter for \`balance\`** because the balance should only change through \`recharge()\` and \`makeCall()\` — a good encapsulation practice that matches the question.
4. \`recharge(2000)\` adds N2,000: 5,000 → 7,000.
5. \`makeCall(750)\` checks \`cost <= balance\` before deducting: 7,000 → 6,250.
6. The balance is accepted and updated only when sufficient; otherwise the method prints a decline message and leaves the balance unchanged.

> **Note on the bonus rate:** the question defines \`recharge(amount)\` as adding the specified amount to the balance, so the bonus is not credited here. If your lecturer expects the recharged amount plus its bonus to be credited, add \`balance = balance + amount * bonusRate;\` inside \`recharge()\`. The final balance would then be N6,450.`,
      },
      {
        id: 'assignment-2026-q2a',
        number: '2a',
        label: 'Question 2 (a)',
        title: 'Librarian program: borrowing limit checker',
        topics: [
          { id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' },
          { id: 'cos201-java-t11', label: 'Strings & Console Input' },
        ],
        question: `Write a Java application that prompts a librarian to enter a student's name, matriculation number, and the number of books borrowed. The application should display the student's details and determine whether the student has exceeded the borrowing limit. A student is allowed to borrow a maximum of five books at a time. Your program should ensure that the number of books entered is not negative.`,
        answer: `## Complete program

\`\`\`java
import java.util.Scanner;

public class LibraryBorrowing {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("Enter student name: ");
        String name = input.nextLine();

        System.out.print("Enter matriculation number: ");
        String matricNumber = input.nextLine();

        int books;
        do {
            System.out.print("Enter number of books borrowed: ");
            books = input.nextInt();

            if (books < 0) {
                System.out.println("Invalid entry: number of books cannot be negative. Try again.");
            }
        } while (books < 0);

        System.out.println();
        System.out.println("=== Student Details ===");
        System.out.println("Name: " + name);
        System.out.println("Matriculation Number: " + matricNumber);
        System.out.println("Books Borrowed: " + books);

        if (books > 5) {
            System.out.println("Status: Borrowing limit exceeded by " + (books - 5) + " book(s).");
            System.out.println("Maximum allowed at a time: 5 books.");
        } else {
            System.out.println("Status: Within the borrowing limit (maximum 5 books).");
        }

        input.close();
    }
}
\`\`\`

## Sample runs

**Within the limit**

\`\`\`text
Enter student name: Musa Ibrahim
Enter matriculation number: CSC/2024/012
Enter number of books borrowed: 4

=== Student Details ===
Name: Musa Ibrahim
Matriculation Number: CSC/2024/012
Books Borrowed: 4
Status: Within the borrowing limit (maximum 5 books).
\`\`\`

**Exceeded limit**

\`\`\`text
Enter student name: Aisha Bello
Enter matriculation number: CSC/2024/001
Enter number of books borrowed: 7

=== Student Details ===
Name: Aisha Bello
Matriculation Number: CSC/2024/001
Books Borrowed: 7
Status: Borrowing limit exceeded by 2 book(s).
Maximum allowed at a time: 5 books.
\`\`\`

**Negative input rejected**

\`\`\`text
Enter number of books borrowed: -3
Invalid entry: number of books cannot be negative. Try again.
Enter number of books borrowed: 2
\`\`\`

## Explanation

- \`input.nextLine()\` reads names and matriculation numbers that may contain spaces.
- The **\`do-while\`** validation loop keeps asking until the librarian enters a value of 0 or more. Because the input must be checked at least once, \`do-while\` is a natural fit.
- Exactly five books is allowed: the limit is *exceeded* only when \`books > 5\`. Printing \`books - 5\` tells the librarian how many books to return.`,
      },
      {
        id: 'assignment-2026-q2b',
        number: '2b',
        label: 'Question 2 (b)',
        title: 'Switch statement for day of the week',
        topics: [{ id: 'cos201-java-t1', label: 'Java Fundamentals: Identifiers, Keywords, Primitives, Control Flow' }],
        question: `Write a fragment of Java code that accepts an integer representing the day of the week, stored in a variable named day. Use a switch statement to display the corresponding day as follows:
(i) 1: Display "Monday"
(ii) 2: Display "Tuesday"
(iii) 3: Display "Wednesday"
(iv) 4: Display "Thursday"
(v) 5: Display "Friday"
(vi) 6: Display "Saturday"
(vii) 7: Display "Sunday"
(viii) Any other value: Display "Invalid day entered."

Assume that the variable day has already been declared as type int.`,
        answer: `## The code fragment

\`\`\`java
switch (day) {
    case 1:
        System.out.println("Monday");
        break;
    case 2:
        System.out.println("Tuesday");
        break;
    case 3:
        System.out.println("Wednesday");
        break;
    case 4:
        System.out.println("Thursday");
        break;
    case 5:
        System.out.println("Friday");
        break;
    case 6:
        System.out.println("Saturday");
        break;
    case 7:
        System.out.println("Sunday");
        break;
    default:
        System.out.println("Invalid day entered.");
}
\`\`\`

## Explanation

1. The **switch expression** \`day\` is an \`int\`, which is allowed. Each \`case\` label must be a constant value compatible with the expression and must be unique.
2. If \`day\` matches a case, execution starts at that label and continues until a \`break;\` is reached.
3. **\`break;\` is essential.** Without it, control "falls through" to the next case and prints several days. For example, \`day = 2\` without a break would print Tuesday, Wednesday, Thursday, and so on.
4. \`default\` handles every value other than 1–7 (including 0 and negative numbers) and prints the required error message. It is optional syntactically but required by this question.

## Optional: reading \`day\` first

The fragment above assumes \`day\` already exists. If the full program also has to read it:

\`\`\`java
Scanner input = new Scanner(System.in);
System.out.print("Enter day number (1-7): ");
int day = input.nextInt();
\`\`\`

Then place the switch statement after those lines.`,
      },
    ],
  },
]

export const COS201_PAST_QUESTION_STATS = {
  papers: COS201_PAST_PAPERS.length,
  questions: COS201_PAST_PAPERS.reduce((total, paper) => total + paper.questions.length, 0),
}
