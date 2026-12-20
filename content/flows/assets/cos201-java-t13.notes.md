# Recursion

## A method that calls itself

**Recursion** is a problem-solving technique where a method calls itself, directly or indirectly. Each call creates a new activation record on the stack with its own parameters and local variables.

A well-defined recursive method needs exactly two parts:

1. **A base case** — the stopping condition.
2. **A recursive step** — a call with an argument that is always *closer* to the base case.

If either is missing or wrong, the calls never stop. In theory it runs forever; in practice the JVM throws a **stack overflow** error when the stack runs out.

## Example 1: factorial

$$n! = \begin{cases} n\cdot(n-1)! & n>0\\ 1 & n=0\end{cases}$$

```java
public static long factorial(int n) {
    if (n == 0)
        return 1L;              // base case
    else
        return n * factorial(n - 1);   // recursive step
}
```

Execution trace for `factorial(6)`:

```
factorial(6) = 6 * factorial(5)
             = 6 * (5 * factorial(4))
             = 6 * (5 * (4 * factorial(3)))
             = 6 * (5 * (4 * (3 * factorial(2))))
             = 6 * (5 * (4 * (3 * (2 * factorial(1)))))
             = 6 * (5 * (4 * (3 * (2 * 1))))
             = ... = 720
```

The multiplications happen on the way *back up* after the base case returns.

```mermaid
graph TD
    F4["factorial(4)"] --> F3["factorial(3)"]
    F3 --> F2["factorial(2)"]
    F2 --> F1["factorial(1)"]
    F1 --> F0["factorial(0) = 1"]
    F0 -->|"1 × 1 = 1"| R1["returns 1"]
    R1 -->|"2 × 1 = 2"| R2["returns 2"]
    R2 -->|"3 × 2 = 6"| R3["returns 6"]
    R3 -->|"4 × 6 = 24"| R4["returns 24"]
```

## Example 2: reversing a string

```java
public void reverseString(String str, int i) {
    if (i < str.length()) {
        reverseString(str, i + 1);   // recurse first
        System.out.print(str.charAt(i)); // print on the way back
    }
}
```

For `"abc"`, the recursion reaches the end before printing, so the characters print as `cba`.

## Example 3: Fibonacci

$$fib(n)=\begin{cases}fib(n-1)+fib(n-2) & n\ge 2\\ 1 & n<2\end{cases}$$

```java
public static long fibonacci(int n) {
    if (n < 2)
        return 1L;
    else
        return fibonacci(n - 1) + fibonacci(n - 2);
}
```

The call tree for `fibonacci(4)` computes `fibonacci(2)` more than once. This naive version is exponential; memoization or iteration fixes it.

## Practice drills

Write recursive methods for:

1. `sumUpTo(n)` → sum of 1..n.
2. `multiply(x, y)` → x·y using repeated addition only.
3. `decimalToBinary(n)` → print the binary form of n.
4. `isPalindrome(str)` → true if the string reads the same both ways (`eye`, `radar`, `202`).

Hint for 4: compare the first and last characters, then recurse on the substring without them.

## Check yourself

1. What two parts must every recursive method have?
2. Why does `factorial` multiply on the way back rather than the way down?
3. Draw the call tree for `fibonacci(4)`. How many calls are made?
4. What causes a stack overflow?
