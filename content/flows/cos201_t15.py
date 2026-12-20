import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t15-access",
    "foundation": {
        "title": "Foundation: a table is an array of row references",
        "explanation": "A 2-D array holds values in rows and columns, indexed from 0 on both axes. In Java it is really a 1-D array whose elements are references to 1-D row arrays, so each row can even have a different length.",
        "sections": [
            {
                "kind": "formal",
                "title": "The shape",
                "content": "`int[][] matrix = new int[3][4];` has 3 rows and 4 columns. `matrix.length` is 3 (rows); `matrix[1].length` is 4 (columns of row 1).",
            },
            {
                "kind": "concept",
                "title": "Access order",
                "content": "Row index first, column second: `matrix[2][3]` is the last cell of a 3x4 matrix.",
            },
        ],
        "keywords": ["2-D array", "row", "column", "ragged array", "nested loop"],
    },
    "nodes": [
        {
            "id": "t15-access",
            "conceptId": "2d-indexing",
            "title": "Row first, column second, both from 0",
            "explanation": "For `int[][] m = new int[3][4]`, valid rows are 0 to 2 and valid columns 0 to 3. `m[2][3]` is the last cell; `m[2][4]` and `m[3][0]` are out of bounds.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Bounds",
                    "content": "`m[i][j]` needs $0 \\le i < m.length$ and $0 \\le j < m[i].length$.",
                },
                {
                    "kind": "why",
                    "title": "Run-time check",
                    "content": "As with 1-D arrays, an illegal index compiles and fails at run time.",
                },
            ],
            "example": "`matrix[2][3] = 64;` is legal; `matrix[2][4] = 1;` throws.",
            "question": {
                "prompt": "For `int[][] m = new int[3][4]`, which access is legal?",
                "choices": [
                    {"id": "ok", "text": "`m[2][3]`"},
                    {"id": "row", "text": "`m[3][0]`"},
                    {"id": "col", "text": "`m[0][4]`"},
                ],
            },
            "outcomes": {
                "ok": {
                    "feedback": "Right: last row, last column.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-length",
                },
                "row": {
                    "feedback": "Not quite: rows are 0 to 2; row 3 does not exist.",
                    "remediation": "The last row index is m.length - 1 = 2.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-index-equals-dimension",
                    "nextNodeId": "t15-access",
                    "reexplainNodeId": "t15-access-reexplain",
                },
                "col": {
                    "feedback": "Not quite: columns are 0 to 3; column 4 does not exist.",
                    "remediation": "The last column index is m[row].length - 1 = 3.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-index-equals-dimension",
                    "nextNodeId": "t15-access",
                    "reexplainNodeId": "t15-access-reexplain",
                },
            },
            "keywords": ["index", "row", "column", "bounds"],
            "choiceExplanations": {
                "ok": "Correct: 2 and 3 are in range.",
                "row": "Not quite: row 3 is out of bounds.",
                "col": "Not quite: column 4 is out of bounds.",
            },
        },
        {
            "id": "t15-access-reexplain",
            "kind": "reexplain",
            "conceptId": "2d-indexing",
            "title": "Breaking it down: dimension n means indices 0 to n - 1",
            "explanation": "Each dimension of size n gives n labels: 0 through n - 1. Check each bracket separately.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two separate checks",
                    "content": "First bracket against the row count, second against that row's column count.",
                },
            ],
            "example": "`new int[2][5]`: rows 0-1, columns 0-4.",
            "question": {
                "prompt": "For `new int[2][5]`, what is the largest legal row index?",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "two", "text": "2"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": "Right: two rows are labelled 0 and 1.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-length",
                },
                "two": {
                    "feedback": "Not quite: 2 is the number of rows, not a valid index.",
                    "remediation": "Two rows are labelled 0 and 1: last = dimension - 1.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-index-equals-dimension",
                    "nextNodeId": "t15-length",
                },
            },
            "keywords": ["bounds"],
            "choiceExplanations": {
                "one": "Correct: 0-1.",
                "two": "Not quite: out of range.",
            },
        },
        {
            "id": "t15-length",
            "conceptId": "2d-length",
            "title": "length means rows; row.length means columns",
            "explanation": "`matrix.length` counts rows. `matrix[row].length` counts the columns in that row. They are not interchangeable.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two questions, two fields",
                    "content": "Rows: `matrix.length`. Columns of row r: `matrix[r].length`.",
                },
                {
                    "kind": "why",
                    "title": "Ragged rows",
                    "content": "If rows differ in length there is no single column count, so always ask the row.",
                },
            ],
            "example": "`int[][] m = new int[3][4];` gives `m.length == 3` and `m[1].length == 4`.",
            "question": {
                "prompt": "For `int[][] m = new int[3][4]`, what is `m.length`?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "four", "text": "4"},
                    {"id": "twelve", "text": "12"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": "Right: three rows.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-loops",
                },
                "four": {
                    "feedback": "Not quite: 4 is the number of columns, m[0].length.",
                    "remediation": "The outer array has one element per row: 3.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-length-is-columns",
                    "nextNodeId": "t15-length",
                    "reexplainNodeId": "t15-length-reexplain",
                },
                "twelve": {
                    "feedback": "Not quite: 12 is the total cells; length counts rows.",
                    "remediation": "m.length counts rows only: 3.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-length-is-cells",
                    "nextNodeId": "t15-length",
                    "reexplainNodeId": "t15-length-reexplain",
                },
            },
            "keywords": ["length", "rows", "columns"],
            "choiceExplanations": {
                "three": "Correct: rows.",
                "four": "Not quite: that is columns.",
                "twelve": "Not quite: that is cells.",
            },
        },
        {
            "id": "t15-length-reexplain",
            "kind": "reexplain",
            "conceptId": "2d-length",
            "title": "Breaking it down: the outer array holds rows",
            "explanation": "`new int[3][4]` builds one array of 3 row references, and each row is an array of 4 ints. Outer length 3, inner length 4.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Which array?",
                    "content": "`m` is the row array; `m[i]` is a row.",
                },
            ],
            "example": "`m[0].length` is 4 for every row in a rectangular 3x4 array.",
            "question": {
                "prompt": "For `int[][] m = new int[5][2]`, what is `m[3].length`?",
                "choices": [
                    {"id": "two", "text": "2"},
                    {"id": "five", "text": "5"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": "Right: each row has 2 columns.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-loops",
                },
                "five": {
                    "feedback": "Not quite: 5 is the number of rows.",
                    "remediation": "Row 3 has 2 columns; 5 is m.length.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-length-is-columns",
                    "nextNodeId": "t15-loops",
                },
            },
            "keywords": ["rows", "columns"],
            "choiceExplanations": {
                "two": "Correct: row length.",
                "five": "Not quite: that is the row count.",
            },
        },
        {
            "id": "t15-loops",
            "conceptId": "nested-loops-2d",
            "title": "Row-wise: outer over rows, inner over that row",
            "explanation": "The standard traversal is `for (row = 0; row < a.length; row++)` then `for (col = 0; col < a[row].length; col++)`. Using `a.length` for columns works only when rows are equal in length.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The pattern",
                    "content": "```java\nfor (int row = 0; row < a.length; row++)\n    for (int col = 0; col < a[row].length; col++)\n        process(a[row][col]);\n```",
                },
                {
                    "kind": "why",
                    "title": "Column-wise",
                    "content": "Swap the loops only when every row has the same length; otherwise `a[row][col]` can be out of bounds for short rows.",
                },
            ],
            "example": "`for (col = 0; col < matrix[2].length; col++) sumRow2 += matrix[2][col];` sums row 2.",
            "question": {
                "prompt": "In a row-wise nested loop over `int[][] a`, what should bound the inner loop?",
                "choices": [
                    {"id": "rowlen", "text": "`col < a[row].length`"},
                    {"id": "outer", "text": "`col < a.length`"},
                    {"id": "zero", "text": "`col < a[0].length`"},
                ],
            },
            "outcomes": {
                "rowlen": {
                    "feedback": "Right: ask the current row.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-representation",
                },
                "outer": {
                    "feedback": "Not quite: a.length is the number of rows, not columns.",
                    "remediation": "Ask the current row how many columns it has: a[row].length.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inner-loop-uses-rows",
                    "nextNodeId": "t15-loops",
                    "reexplainNodeId": "t15-loops-reexplain",
                },
                "zero": {
                    "feedback": "Not quite: a[0].length is right only if every row matches row 0.",
                    "remediation": "On a ragged array, use a[row].length for the current row.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inner-loop-assumes-rectangular",
                    "nextNodeId": "t15-loops",
                    "reexplainNodeId": "t15-loops-reexplain",
                },
            },
            "keywords": ["nested loops", "row-wise", "traversal"],
            "choiceExplanations": {
                "rowlen": "Correct: per-row bound.",
                "outer": "Not quite: that is rows.",
                "zero": "Not quite: only safe when rectangular.",
            },
        },
        {
            "id": "t15-loops-reexplain",
            "kind": "reexplain",
            "conceptId": "nested-loops-2d",
            "title": "Breaking it down: who knows the column count?",
            "explanation": "Each row is its own array and knows its own length. The outer array knows only how many rows there are.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Match the loop to the array",
                    "content": "Outer loop walks the row array; inner loop walks one row.",
                },
            ],
            "example": "`a` has 3 rows and `a[1]` has 2 columns.",
            "question": {
                "prompt": "Which bound is safe for visiting row 1?",
                "choices": [
                    {"id": "two", "text": "`col < a[1].length`"},
                    {"id": "three", "text": "`col < a.length`"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": "Right: row 1 has 2 columns.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-representation",
                },
                "three": {
                    "feedback": "Not quite: a.length is 3 rows; row 1 has only 2 columns.",
                    "remediation": "The inner loop must use the current row's length.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "inner-loop-uses-rows",
                    "nextNodeId": "t15-representation",
                },
            },
            "keywords": ["nested loops"],
            "choiceExplanations": {
                "two": "Correct: current row's length.",
                "three": "Not quite: that is the row count.",
            },
        },
        {
            "id": "t15-representation",
            "conceptId": "array-of-arrays",
            "title": "new int[3][] makes rows null until you allocate them",
            "explanation": "Creating a 2-D array takes three steps: the reference, the row-reference array, then each row. `new int[3][]` does only the first two, so every row is `null`.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Three steps",
                    "content": "```java\nint[][] matrix;              // 1. reference\nmatrix = new int[3][];        // 2. row references (all null)\nfor (int i = 0; i < matrix.length; i++)\n    matrix[i] = new int[4];   // 3. each row\n```",
                },
                {
                    "kind": "notation",
                    "title": "Shorthand",
                    "content": "`new int[3][4]` performs steps 2 and 3 automatically.",
                },
            ],
            "example": "After `new int[3][]`, `matrix[0]` is null; `matrix[0][0]` throws NullPointerException.",
            "question": {
                "prompt": "After `int[][] m = new int[3][];`, what is `m[0]`?",
                "choices": [
                    {"id": "null", "text": "`null`"},
                    {"id": "row", "text": "A row array of length 4"},
                    {"id": "zero", "text": "`0`"},
                ],
            },
            "outcomes": {
                "null": {
                    "feedback": "Right: rows are not allocated yet.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-ragged",
                },
                "row": {
                    "feedback": "Not quite: no row arrays were allocated yet.",
                    "remediation": "`new int[3][]` allocates only the row-reference array; assign `m[i] = new int[4];` per row.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-created-with-rows",
                    "nextNodeId": "t15-representation",
                    "reexplainNodeId": "t15-representation-reexplain",
                },
                "zero": {
                    "feedback": "Not quite: m[0] is a reference, and unassigned references are null.",
                    "remediation": "An int[] element defaults to null, not 0.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-element-defaults-zero",
                    "nextNodeId": "t15-representation",
                    "reexplainNodeId": "t15-representation-reexplain",
                },
            },
            "keywords": ["array of arrays", "row reference", "null"],
            "choiceExplanations": {
                "null": "Correct: unallocated row.",
                "row": "Not quite: no row was created.",
                "zero": "Not quite: references default to null.",
            },
        },
        {
            "id": "t15-representation-reexplain",
            "kind": "reexplain",
            "conceptId": "array-of-arrays",
            "title": "Breaking it down: arrays of references",
            "explanation": "`int[][]` means array of `int[]`. The outer allocation creates slots that can hold row references; each slot starts as null.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Allocate before use",
                    "content": "`m[1] = new int[4];` then `m[1][0] = 5;`.",
                },
            ],
            "example": "`new int[2][]` has two null slots.",
            "question": {
                "prompt": "Before allocating rows, what happens on `m[1][0] = 5;`?",
                "choices": [
                    {"id": "npe", "text": "NullPointerException, because m[1] is null"},
                    {"id": "works", "text": "It stores 5 in row 1"},
                ],
            },
            "outcomes": {
                "npe": {
                    "feedback": "Right: you cannot index a null row.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t15-ragged",
                },
                "works": {
                    "feedback": "Not quite: the row reference is still null.",
                    "remediation": "Allocate the row first: `m[1] = new int[4];`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-created-with-rows",
                    "nextNodeId": "t15-ragged",
                },
            },
            "keywords": ["null row"],
            "choiceExplanations": {
                "npe": "Correct: no row object.",
                "works": "Not quite: m[1] is null.",
            },
        },
        {
            "id": "t15-ragged",
            "conceptId": "ragged-arrays",
            "title": "Ragged rows: every row may have its own length",
            "explanation": "Because each row is a separate array, rows can differ in length. That saves memory for irregular shapes such as Pascal's triangle, but it breaks code that assumes one common column count.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Ragged creation",
                    "content": "```java\nint[][] m = new int[3][];\nm[0] = new int[4];\nm[1] = new int[2];\nm[2] = new int[3];\n```",
                },
                {
                    "kind": "why",
                    "title": "Pascal's triangle",
                    "content": "Row i needs only i + 1 cells: `b[i] = new int[i + 1];`.",
                },
            ],
            "example": "```java\nfor (int i = 0; i < n; i++) {\n    b[i] = new int[i + 1];\n    b[i][0] = 1; b[i][i] = 1;\n    for (int k = 1; k < i; k++)\n        b[i][k] = b[i - 1][k - 1] + b[i - 1][k];\n}\n```",
            "question": {
                "prompt": "Why can a column-wise loop fail on a ragged 2-D array?",
                "choices": [
                    {"id": "rowlen", "text": "It uses a fixed column count such as a[0].length, but shorter rows have fewer columns"},
                    {"id": "never", "text": "Because rows are always null"},
                    {"id": "index", "text": "Because columns are indexed from 1"},
                ],
            },
            "outcomes": {
                "rowlen": {
                    "feedback": "Right: row 0's length is not every row's length.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "never": {
                    "feedback": "Not quite: rows are allocated, just with different lengths.",
                    "remediation": "The danger is assuming all rows share row 0's length.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ragged-column-assumption",
                    "nextNodeId": "t15-ragged",
                    "reexplainNodeId": "t15-ragged-reexplain",
                },
                "index": {
                    "feedback": "Not quite: both indices start at 0; the issue is differing row lengths.",
                    "remediation": "Column-wise access must respect each row's length.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "2d-index-from-one",
                    "nextNodeId": "t15-ragged",
                    "reexplainNodeId": "t15-ragged-reexplain",
                },
            },
            "keywords": ["ragged array", "Pascal's triangle"],
            "choiceExplanations": {
                "rowlen": "Correct: fixed column bound breaks.",
                "never": "Not quite: rows exist.",
                "index": "Not quite: indexing starts at 0.",
            },
        },
        {
            "id": "t15-ragged-reexplain",
            "kind": "reexplain",
            "conceptId": "ragged-arrays",
            "title": "Breaking it down: ask each row, not row 0",
            "explanation": "A column-wise loop fixes col, then visits every row. If row 0 has 5 columns but row 1 has 2, col = 3 fails in row 1.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The safe bound",
                    "content": "Visit only columns that exist in every row, or process row-wise instead.",
                },
            ],
            "example": "Shortest row 2: columns 0 and 1 are safe column-wise.",
            "question": {
                "prompt": "Row 0 has 5 columns, row 1 has 2. Which column-wise bound is safe for all rows?",
                "choices": [
                    {"id": "min", "text": "`col < 2` (the shortest row)"},
                    {"id": "five", "text": "`col < 5` (row 0's length)"},
                ],
            },
            "outcomes": {
                "min": {
                    "feedback": "Right: only shared columns are safe.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "five": {
                    "feedback": "Not quite: row 1 throws for col = 2 to 4.",
                    "remediation": "Use the shortest row's length, or loop row-wise.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "ragged-column-assumption",
                    "nextNodeId": None,
                },
            },
            "keywords": ["ragged array", "column-wise"],
            "choiceExplanations": {
                "min": "Correct: common columns only.",
                "five": "Not quite: out of bounds for row 1.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t15.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t15", **enc}, f, ensure_ascii=False)
    print("cos201-java-t15 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
