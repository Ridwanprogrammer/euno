import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t7-streams",
    "foundation": {
        "title": "Foundation: I/O moves data across a boundary",
        "explanation": "A program receives and produces data by reading files, printing results, or sending bytes over a network. Java models these operations as streams: ordered flows of data from a source to a destination. The two big decisions are what kind of data you are moving (text or raw bytes) and how you manage the resources and failures around it.",
        "sections": [
            {
                "kind": "formal",
                "title": "Two stream families",
                "content": "**Byte streams** (`InputStream`, `OutputStream`) move raw bytes and suit images or other binary files. **Character streams** (`Reader`, `Writer`) move text and apply a character encoding.",
            },
            {
                "kind": "concept",
                "title": "The safe routine",
                "content": "Choose the path, choose byte or character APIs, decide create/replace/append, close with try-with-resources, and handle `IOException`.",
            },
        ],
        "keywords": ["stream", "byte stream", "character stream", "BufferedReader", "try-with-resources", "IOException", "encoding"],
    },
    "nodes": [
        {
            "id": "t7-streams",
            "conceptId": "streams-byte-character",
            "title": "Streams move data; text and bytes are different",
            "explanation": "Java models input and output as streams: ordered flows of data from a source to a destination. Byte streams handle raw bytes and are right for images and other binary files. Character streams handle text and its character encoding. Choose the family that matches the data, because reading arbitrary binary data through a text reader can corrupt it.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Two families",
                    "content": "`InputStream` / `OutputStream`: bytes. `Reader` / `Writer`: characters. `Files.newBufferedReader(path)` gives a character reader; `Files.newInputStream(path)` gives a byte stream.",
                },
                {
                    "kind": "why",
                    "title": "Match the data",
                    "content": "A `.txt` file is text, so a reader plus a known charset works. A PNG is bytes that are not characters, so it needs a byte stream.",
                },
            ],
            "example": "Copying an image: read with `InputStream` and write with `OutputStream`; a `BufferedReader` would try to decode the bytes as characters.",
            "question": {
                "prompt": "You are copying an image file. Which stream family should you use?",
                "choices": [
                    {"id": "bytes", "text": "Byte streams (`InputStream` / `OutputStream`)"},
                    {"id": "chars", "text": "Character streams (`Reader` / `Writer`)"},
                    {"id": "either", "text": "Either one: images are files too"},
                ],
            },
            "outcomes": {
                "bytes": {
                    "feedback": "Right: image content is raw bytes, and a byte stream preserves it exactly.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-read-text",
                },
                "chars": {
                    "feedback": "Not quite: a character reader decodes the bytes as text, which can corrupt an image.",
                    "remediation": "Use `InputStream` / `OutputStream` for binary content and reserve readers for text.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "binary-as-text",
                    "nextNodeId": "t7-streams",
                    "reexplainNodeId": "t7-streams-reexplain",
                },
                "either": {
                    "feedback": "Not quite: either one opens the file, but only byte streams preserve arbitrary binary data.",
                    "remediation": "Choose byte streams when the content is not text.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "streams-interchangeable",
                    "nextNodeId": "t7-streams",
                    "reexplainNodeId": "t7-streams-reexplain",
                },
            },
            "keywords": ["stream", "byte stream", "character stream", "binary"],
            "choiceExplanations": {
                "bytes": "Correct: binary data needs byte streams.",
                "chars": "Not quite: readers decode text.",
                "either": "Not quite: the stream family matters.",
            },
        },
        {
            "id": "t7-streams-reexplain",
            "kind": "reexplain",
            "conceptId": "streams-byte-character",
            "title": "Breaking it down: what kind of data is it?",
            "explanation": "Ask one question first: is the content text, or arbitrary bytes? Text goes through a character stream with an encoding. Anything that is not text goes through a byte stream.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The test",
                    "content": "Can you read it as lines of characters? Then `Reader` / `Writer`. Otherwise `InputStream` / `OutputStream`.",
                },
            ],
            "example": "A `.java` source file is text; a `.class` file is bytecode, so it needs a byte stream.",
            "question": {
                "prompt": "A file contains raw sensor bytes that are not text. Which API family fits?",
                "choices": [
                    {"id": "byte", "text": "`InputStream` / `OutputStream`"},
                    {"id": "char", "text": "`Reader` / `Writer`"},
                ],
            },
            "outcomes": {
                "byte": {
                    "feedback": "Right: non-text bytes need a byte stream.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-read-text",
                },
                "char": {
                    "feedback": "Careful: a reader assumes the bytes are encoded characters.",
                    "remediation": "Use byte streams for arbitrary binary data.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "binary-as-text",
                    "nextNodeId": "t7-read-text",
                },
            },
            "keywords": ["byte stream", "character stream"],
            "choiceExplanations": {
                "byte": "Correct: bytes stay bytes.",
                "char": "Not quite: readers interpret bytes as text.",
            },
        },
        {
            "id": "t7-read-text",
            "conceptId": "reading-text",
            "title": "Read text line by line with a buffered reader",
            "explanation": "`Path` represents a file-system path and `Files` provides common operations. A buffered reader reads text efficiently. `readLine()` returns the next line, or `null` at end of file. Try-with-resources closes the reader even if reading fails.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The idiom",
                    "content": """```java
Path path = Path.of("notes.txt");
try (BufferedReader reader = Files.newBufferedReader(path)) {
    String line;
    while ((line = reader.readLine()) != null) {
        System.out.println(line);
    }
}
```""",
                },
                {
                    "kind": "why",
                    "title": "Why null, not an empty string",
                    "content": "A blank line is `\"\"`, which is still a line. End of file is `null`, so the loop condition tests for `null`.",
                },
            ],
            "example": "For a file with three lines, `readLine()` returns line 1, line 2, line 3, then `null`.",
            "question": {
                "prompt": "What does `readLine()` return when the reader reaches end of file?",
                "choices": [
                    {"id": "null", "text": "`null`"},
                    {"id": "empty", "text": "An empty string `\"\"`"},
                    {"id": "minusone", "text": "`-1`"},
                ],
            },
            "outcomes": {
                "null": {
                    "feedback": "Right: end of file is signalled by `null`.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-write-text",
                },
                "empty": {
                    "feedback": "Not quite: `\"\"` is a blank line, which is still a line.",
                    "remediation": "Test for `null`: `while ((line = reader.readLine()) != null)`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "eof-is-empty-string",
                    "nextNodeId": "t7-read-text",
                    "reexplainNodeId": "t7-read-text-reexplain",
                },
                "minusone": {
                    "feedback": "Not quite: `-1` is what byte-oriented `read()` returns at end of stream.",
                    "remediation": "`readLine()` signals end of file with `null`.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "eof-is-minus-one",
                    "nextNodeId": "t7-read-text",
                    "reexplainNodeId": "t7-read-text-reexplain",
                },
            },
            "keywords": ["Path", "Files", "BufferedReader", "readLine", "try-with-resources"],
            "choiceExplanations": {
                "null": "Correct: null means no more lines.",
                "empty": "Not quite: an empty string is a blank line.",
                "minusone": "Not quite: -1 belongs to byte streams.",
            },
        },
        {
            "id": "t7-read-text-reexplain",
            "kind": "reexplain",
            "conceptId": "reading-text",
            "title": "Breaking it down: how does the read loop stop?",
            "explanation": "The loop reads first, assigns to `line`, and compares the result. The body runs once per real line; the final read returns `null`, the condition is false, and the body is skipped.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count the passes",
                    "content": "A 3-line file: reads 1-3 return text and run the body; read 4 returns `null` and stops.",
                },
            ],
            "example": "A file with `a`, an empty line, then `b` has three lines; the middle read returns `\"\"`, not `null`.",
            "question": {
                "prompt": "A file has exactly 3 lines. How many times does the body of `while ((line = reader.readLine()) != null) { ... }` run?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "four", "text": "4"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": "Right: once per line; the null read does not enter the body.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-write-text",
                },
                "four": {
                    "feedback": "Not quite: the fourth read returns `null`, so the condition fails before the body.",
                    "remediation": "The condition is checked before each pass; a null result skips the body.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "eof-enters-loop",
                    "nextNodeId": "t7-write-text",
                },
            },
            "keywords": ["readLine", "end of file"],
            "choiceExplanations": {
                "three": "Correct: one pass per line.",
                "four": "Not quite: the null read fails the condition.",
            },
        },
        {
            "id": "t7-write-text",
            "conceptId": "writing-text",
            "title": "Writing replaces content unless you ask to append",
            "explanation": "`Files.newBufferedWriter(path)` returns a writer for text. Creating a new file, truncating an existing file, and appending are different behaviours. With no options, the writer creates the file if needed and replaces existing content; `StandardOpenOption.APPEND` adds to the end instead. Never assume an append when the API defaults to replacing.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Choose the option",
                    "content": """```java
Files.writeString(path, "new");                            // replaces
Files.writeString(path, "new", StandardOpenOption.APPEND); // appends
```""",
                },
                {
                    "kind": "why",
                    "title": "The default is destructive",
                    "content": "Silently truncating a log or data file loses everything written before.",
                },
            ],
            "example": "An existing log has 100 lines; opening it with the default writer and writing one line leaves 1 line, not 101.",
            "question": {
                "prompt": "You want to add one line to an existing log file without losing earlier entries. What do you use?",
                "choices": [
                    {"id": "append", "text": "A writer opened with `StandardOpenOption.APPEND`"},
                    {"id": "default", "text": "`Files.newBufferedWriter(path)` with no options"},
                    {"id": "delete", "text": "Delete the file first, then write the new line"},
                ],
            },
            "outcomes": {
                "append": {
                    "feedback": "Right: append keeps the old content and adds after it.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-bytes",
                },
                "default": {
                    "feedback": "Not quite: the default writer truncates the existing file.",
                    "remediation": "Open with `StandardOpenOption.APPEND` to keep earlier entries.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "append-by-default",
                    "nextNodeId": "t7-write-text",
                    "reexplainNodeId": "t7-write-text-reexplain",
                },
                "delete": {
                    "feedback": "Not quite: deleting loses the earlier entries you wanted to keep.",
                    "remediation": "Append instead of deleting and rewriting.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "append-by-delete",
                    "nextNodeId": "t7-write-text",
                    "reexplainNodeId": "t7-write-text-reexplain",
                },
            },
            "keywords": ["writer", "append", "truncate", "StandardOpenOption"],
            "choiceExplanations": {
                "append": "Correct: append preserves the old lines.",
                "default": "Not quite: the default replaces the file.",
                "delete": "Not quite: deletion destroys the log.",
            },
        },
        {
            "id": "t7-write-text-reexplain",
            "kind": "reexplain",
            "conceptId": "writing-text",
            "title": "Breaking it down: replace vs append",
            "explanation": "Think about the writer's starting position. Replace mode starts at position 0 and discards the old length. Append mode starts at the end and keeps the old bytes.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Same call, different option",
                    "content": "Default: create/truncate. `APPEND`: open at the end.",
                },
            ],
            "example": "File has `A`; default writer writes `B` -> `B`. Append writer writes `B` -> `AB`.",
            "question": {
                "prompt": "A file already contains 100 lines. You open it with the default writer and write 1 line. How many lines are in the file now?",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "hundredone", "text": "101"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": "Right: the default truncates, so only the new line remains.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-bytes",
                },
                "hundredone": {
                    "feedback": "Not quite: that would require append mode.",
                    "remediation": "Default mode replaces the file; use APPEND to keep the 100 old lines.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "append-by-default",
                    "nextNodeId": "t7-bytes",
                },
            },
            "keywords": ["append", "truncate"],
            "choiceExplanations": {
                "one": "Correct: truncation leaves one line.",
                "hundredone": "Not quite: no append happened.",
            },
        },
        {
            "id": "t7-bytes",
            "conceptId": "byte-streams",
            "title": "Byte streams for binary data, in chunks",
            "explanation": "`InputStream` and `OutputStream` work with bytes. Use them for binary content and close them with try-with-resources. For larger files, process chunks with a buffer rather than loading the entire file into memory.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The copy loop",
                    "content": """```java
try (InputStream in = Files.newInputStream(src);
     OutputStream out = Files.newOutputStream(dst)) {
    byte[] buffer = new byte[8192];
    int n;
    while ((n = in.read(buffer)) != -1) {
        out.write(buffer, 0, n);
    }
}
```""",
                },
                {
                    "kind": "why",
                    "title": "Bounded memory",
                    "content": "The buffer fixes memory use; the file can be gigabytes.",
                },
            ],
            "example": "`in.read(buffer)` returns the number of bytes read, or `-1` at end of stream.",
            "question": {
                "prompt": "Why copy a large binary file in chunks instead of reading it all into one array?",
                "choices": [
                    {"id": "memory", "text": "Memory use stays bounded no matter how large the file is"},
                    {"id": "only", "text": "Chunks are the only way to read bytes"},
                    {"id": "encoding", "text": "It changes the character encoding"},
                ],
            },
            "outcomes": {
                "memory": {
                    "feedback": "Right: a fixed buffer keeps memory bounded.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-encoding",
                },
                "only": {
                    "feedback": "Not quite: a single read can return the whole file, but that defeats the point for large files.",
                    "remediation": "Chunking bounds memory; it is not the only way to read bytes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "chunk-only-way",
                    "nextNodeId": "t7-bytes",
                    "reexplainNodeId": "t7-bytes-reexplain",
                },
                "encoding": {
                    "feedback": "Not quite: byte streams do not decode characters, so there is no encoding to change.",
                    "remediation": "Encoding belongs to character streams; chunking is about memory.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "bytes-need-encoding",
                    "nextNodeId": "t7-bytes",
                    "reexplainNodeId": "t7-bytes-reexplain",
                },
            },
            "keywords": ["InputStream", "OutputStream", "buffer", "binary"],
            "choiceExplanations": {
                "memory": "Correct: bounded memory.",
                "only": "Not quite: chunking is a memory choice.",
                "encoding": "Not quite: bytes have no charset step.",
            },
        },
        {
            "id": "t7-bytes-reexplain",
            "kind": "reexplain",
            "conceptId": "byte-streams",
            "title": "Breaking it down: what does read() return?",
            "explanation": "For byte streams, `read()` returns the next byte as an `int` (0-255), or `-1` at end of stream. `read(buffer)` returns how many bytes it placed in the buffer, or `-1` at the end.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Two different sentinels",
                    "content": "Byte streams use `-1`; `BufferedReader.readLine()` uses `null`.",
                },
            ],
            "example": "`int b = in.read();` is `-1` after the last byte.",
            "question": {
                "prompt": "What does `InputStream.read()` return at end of stream?",
                "choices": [
                    {"id": "minusone", "text": "`-1`"},
                    {"id": "null", "text": "`null`"},
                ],
            },
            "outcomes": {
                "minusone": {
                    "feedback": "Right: byte streams signal the end with `-1`.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-encoding",
                },
                "null": {
                    "feedback": "Not quite: `null` belongs to `readLine()` on a text reader.",
                    "remediation": "Byte streams return `-1` at end of stream.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "eof-is-null-bytes",
                    "nextNodeId": "t7-encoding",
                },
            },
            "keywords": ["read", "end of stream"],
            "choiceExplanations": {
                "minusone": "Correct: -1 means end.",
                "null": "Not quite: that is readLine.",
            },
        },
        {
            "id": "t7-encoding",
            "conceptId": "encoding-and-exceptions",
            "title": "Encoding and checked I/O failures",
            "explanation": "Text is bytes plus a character set such as UTF-8. Decoding with the wrong charset produces unreadable text even when the file is intact. File operations can also fail: the path may not exist, permissions may be insufficient, or storage may be unavailable. These are checked exceptions such as `IOException`; callers must handle or declare them rather than pretend the operation succeeded.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Failures are part of the API",
                    "content": """```java
try {
    String text = Files.readString(path);
} catch (IOException e) {
    System.err.println("Could not read " + path + ": " + e.getMessage());
}
```""",
                },
                {
                    "kind": "why",
                    "title": "Wrong charset, intact file",
                    "content": "The bytes are fine; only the mapping from bytes to characters is wrong.",
                },
            ],
            "example": "A UTF-8 file read as Latin-1 shows `Ã©` where `é` should be.",
            "question": {
                "prompt": "A file is intact, but the program shows garbled characters. What is the most likely cause?",
                "choices": [
                    {"id": "charset", "text": "The text was decoded with the wrong character set"},
                    {"id": "corrupt", "text": "The file is corrupted"},
                    {"id": "disk", "text": "The disk is full"},
                ],
            },
            "outcomes": {
                "charset": {
                    "feedback": "Right: the bytes are fine, the decoding is wrong.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "corrupt": {
                    "feedback": "Not quite: garbled text usually means the bytes were decoded with the wrong charset.",
                    "remediation": "Check the charset before assuming the file is damaged.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "garbled-means-corrupt",
                    "nextNodeId": "t7-encoding",
                    "reexplainNodeId": "t7-encoding-reexplain",
                },
                "disk": {
                    "feedback": "Not quite: a full disk causes an `IOException`, not garbled characters.",
                    "remediation": "Garbling is a decoding problem; I/O failure is a separate checked exception.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "garbled-means-io-error",
                    "nextNodeId": "t7-encoding",
                    "reexplainNodeId": "t7-encoding-reexplain",
                },
            },
            "keywords": ["encoding", "UTF-8", "IOException", "checked exception"],
            "choiceExplanations": {
                "charset": "Correct: wrong charset.",
                "corrupt": "Not quite: intact bytes can still decode badly.",
                "disk": "Not quite: that would be an I/O error.",
            },
        },
        {
            "id": "t7-encoding-reexplain",
            "kind": "reexplain",
            "conceptId": "encoding-and-exceptions",
            "title": "Breaking it down: bytes are fine; decoding is a guess",
            "explanation": "A text file is bytes. To display characters, the program chooses a charset. UTF-8 and Latin-1 map the same bytes to different characters, so the wrong choice garbles the display without touching the data.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Separate the two layers",
                    "content": "Bytes on disk: unchanged. Charset used to decode: a choice.",
                },
            ],
            "example": "The same bytes may read as `é` in one charset and `Ã©` in another.",
            "question": {
                "prompt": "The same bytes are decoded once as UTF-8 and once as Latin-1, giving different text. What changed?",
                "choices": [
                    {"id": "decoding", "text": "The decoding charset"},
                    {"id": "bytes", "text": "The bytes in the file"},
                ],
            },
            "outcomes": {
                "decoding": {
                    "feedback": "Right: only the byte-to-character mapping changed.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "bytes": {
                    "feedback": "Not quite: the file did not change; the interpretation did.",
                    "remediation": "Garbling comes from decoding, not from the stored bytes.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "garbled-means-corrupt",
                    "nextNodeId": None,
                },
            },
            "keywords": ["charset", "decode"],
            "choiceExplanations": {
                "decoding": "Correct: charset choice.",
                "bytes": "Not quite: bytes are unchanged.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("cos201-java-t7.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "cos201-java-t7", **enc}, f, ensure_ascii=False)
    print("cos201-java-t7 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
