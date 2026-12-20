import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t7-capacity",
    "foundation": {
        "title": "Foundation: memory is addressed storage",
        "explanation": "Memory stores binary words at numbered locations. The number of address lines decides how many locations exist, and the number of data lines decides how wide each word is. Everything else in this topic is a variation on that picture.",
        "sections": [
            {
                "kind": "formal",
                "title": "Address and data",
                "content": r"$n$ address lines select $2^n$ locations; $m$ data lines carry an $m$-bit word. Capacity is words × word size: a $16\mathrm K\times8$ memory holds $2^{14}$ words of 8 bits, or 16 KiB.",
            },
            {
                "kind": "notation",
                "title": "Units",
                "content": r"1 byte = 8 bits; 1 KiB = $2^{10}$ bytes; 1 MiB = $2^{20}$; 1 GiB = $2^{30}$. Memory sizes use powers of two, not powers of ten.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Two independent dimensions",
            "items": [
                {"label": "Address lines", "content": "How many locations"},
                {"label": "Data lines", "content": "How many bits per location"},
            ],
        },
        "keywords": ["memory", "address", "word", "capacity", "byte"],
    },
    "nodes": [
        {
            "id": "t7-capacity",
            "conceptId": "memory-capacity",
            "title": "Address lines choose locations; data lines carry words",
            "explanation": r"Each address line doubles the number of locations, because each is one more binary choice. The data width is separate: it says how many bits are delivered per location.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The capacity formula",
                    "content": r"Locations $=2^n$; capacity in bits $=2^n\times m$; capacity in bytes $=2^n\times m/8$.",
                },
            ],
            "example": r"A memory with 12 address lines and 8 data lines has $2^{12}=4096$ locations of one byte: 4 KiB.",
            "question": {
                "answerType": "numeric",
                "prompt": "A memory has 10 address lines and 8 data lines. How many bytes can it hold?",
                "numericAnswer": "1024",
            },
            "outcomes": {
                "correct": {
                    "feedback": r"Right: $2^{10}=1024$ locations × 8 bits = 1024 bytes (1 KiB).",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-ram-rom",
                },
                "incorrect": {
                    "feedback": r"Not quite. Count locations first: $2^{10}=1024$, each holding one byte.",
                    "remediation": r"$n$ address lines give $2^n$ words; with 8 data lines each word is a byte, so the byte count equals the location count.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "capacity-counts-bits-only",
                    "nextNodeId": "t7-capacity",
                    "reexplainNodeId": "t7-capacity-reexplain",
                },
            },
            "keywords": ["capacity", "address lines", "data lines", "KiB"],
            "choiceExplanations": {
                "correct": r"Correct: $2^{10}$ bytes = 1024.",
                "incorrect": r"Not quite: $2^{10}=1024$ locations, one byte each.",
            },
        },
        {
            "id": "t7-capacity-reexplain",
            "kind": "reexplain",
            "conceptId": "memory-capacity",
            "title": "Breaking it down: locations first, then width",
            "explanation": "Think of a shelf: the address lines number the slots, the data lines say how big each slot is. Compute the number of slots, then multiply by the slot size.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "One line at a time",
                    "content": r"1 line → 2 slots; 2 → 4; 3 → 8; …; 10 → 1024. Eight data lines make each slot one byte.",
                },
            ],
            "example": r"9 address lines and 4 data lines: $2^9=512$ words of 4 bits = 2048 bits = 256 bytes.",
            "question": {
                "prompt": "How many locations do 8 address lines select?",
                "choices": [
                    {"id": "256", "text": "256"},
                    {"id": "8", "text": "8"},
                ],
            },
            "outcomes": {
                "256": {
                    "feedback": r"Right: $2^8=256$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-ram-rom",
                },
                "8": {
                    "feedback": "Careful: each line doubles the count; 8 lines give 256, not 8.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "capacity-counts-bits-only",
                    "nextNodeId": "t7-ram-rom",
                },
            },
            "keywords": ["address lines"],
            "choiceExplanations": {
                "256": r"Correct: $2^8=256$.",
                "8": "Not quite: that is the number of lines.",
            },
        },
        {
            "id": "t7-ram-rom",
            "conceptId": "ram-rom",
            "title": "RAM is volatile; ROM keeps its data",
            "explanation": "RAM can be read and written but loses its contents without power. ROM is read-only in normal use and keeps data when power is removed. SRAM and DRAM are two RAM technologies with different cells.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Cells and refresh",
                    "content": "SRAM stores each bit with a flip-flop-like cross-coupled inverter pair (fast, low density). DRAM stores charge on a capacitor (dense, cheap, needs periodic refresh because the capacitor leaks).",
                },
                {
                    "kind": "notation",
                    "title": "ROM family",
                    "content": "Mask ROM is programmed at manufacture; PROM once; EPROM erasable with UV light; EEPROM electrically erasable.",
                },
            ],
            "example": "Main memory is DRAM because density matters; cache is SRAM because speed matters; firmware lives in flash ROM because it must survive power-off.",
            "question": {
                "prompt": "Which memory needs periodic refreshing?",
                "choices": [
                    {"id": "dram", "text": "DRAM"},
                    {"id": "sram", "text": "SRAM"},
                    {"id": "rom", "text": "ROM"},
                ],
            },
            "outcomes": {
                "dram": {
                    "feedback": "Right: the capacitor leaks, so each row is read and rewritten periodically.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-decoding",
                },
                "sram": {
                    "feedback": "Not quite: SRAM holds its state with active transistors as long as power is applied.",
                    "remediation": "Refresh exists because DRAM stores charge on a capacitor. SRAM uses a bistable circuit, which holds itself.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sram-needs-refresh",
                    "nextNodeId": "t7-ram-rom",
                    "reexplainNodeId": "t7-ram-rom-reexplain",
                },
                "rom": {
                    "feedback": "Not quite: ROM is non-volatile and needs no refresh.",
                    "remediation": "Only charge-based DRAM leaks; ROM stores its value permanently or semi-permanently.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "rom-needs-refresh",
                    "nextNodeId": "t7-ram-rom",
                    "reexplainNodeId": "t7-ram-rom-reexplain",
                },
            },
            "keywords": ["RAM", "ROM", "SRAM", "DRAM", "volatile", "refresh"],
            "choiceExplanations": {
                "dram": "Correct: capacitor charge leaks away.",
                "sram": "Not quite: SRAM holds its state without refresh.",
                "rom": "Not quite: ROM is non-volatile.",
            },
        },
        {
            "id": "t7-ram-rom-reexplain",
            "kind": "reexplain",
            "conceptId": "ram-rom",
            "title": "Breaking it down: capacitors leak, flip-flops do not",
            "explanation": "DRAM keeps a bit as charge in a tiny capacitor; charge drains away, so it must be restored. SRAM keeps a bit as a stable feedback loop, which stays as long as power is on. ROM is not written during normal operation at all.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Volatile versus not",
                    "content": "Both SRAM and DRAM are volatile (data is lost without power). ROM is non-volatile.",
                },
            ],
            "example": "A laptop's working memory is DRAM (refreshed constantly); its firmware is flash ROM (persistent).",
            "question": {
                "prompt": "Which RAM type is denser and cheaper per bit?",
                "choices": [
                    {"id": "dram", "text": "DRAM"},
                    {"id": "sram", "text": "SRAM"},
                ],
            },
            "outcomes": {
                "dram": {
                    "feedback": "Right: one transistor plus a capacitor per bit is much smaller than SRAM's cell.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-decoding",
                },
                "sram": {
                    "feedback": "Careful: SRAM is faster but its cell is larger, so it is less dense and more expensive.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "sram-denser",
                    "nextNodeId": "t7-decoding",
                },
            },
            "keywords": ["DRAM", "SRAM", "density"],
            "choiceExplanations": {
                "dram": "Correct: DRAM is denser and cheaper.",
                "sram": "Not quite: SRAM is faster, not denser.",
            },
        },
        {
            "id": "t7-decoding",
            "conceptId": "address-decoding",
            "title": "Address decoding selects a chip",
            "explanation": "A memory chip receives address lines plus control signals: Chip Select (CS), Output Enable (OE) and Write Enable (WE). Decoding logic turns part of the address bus into CS, deciding which chip answers.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Match the chip to its address range",
                    "content": r"A $64\mathrm K\times8$ ROM needs 16 address lines. If it is mapped at 0x8000–0xFFFF, then CS is $A_{15}$; at 0xC000–0xFFFF, CS is $A_{15}A_{14}$.",
                },
                {
                    "kind": "why",
                    "title": "Why decode at all?",
                    "content": "Several chips share the bus. Only the selected one may drive the data lines, so CS must be unique to each chip's range.",
                },
            ],
            "example": r"A $16\mathrm K\times8$ chip needs $2^{14}$ locations, hence 14 address lines; the remaining high lines feed the decoder.",
            "question": {
                "prompt": "How many address lines does a 16K×8 memory chip need?",
                "choices": [
                    {"id": "fourteen", "text": "14"},
                    {"id": "sixteen", "text": "16"},
                    {"id": "eight", "text": "8"},
                ],
            },
            "outcomes": {
                "fourteen": {
                    "feedback": r"Right: $2^{14}=16\mathrm K$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-cache",
                },
                "sixteen": {
                    "feedback": "Not quite: 16 lines would select 64K locations; this chip holds 16K.",
                    "remediation": r"Solve $2^n=16\mathrm K=16384$: the answer is 14.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "address-lines-from-data-width",
                    "nextNodeId": "t7-decoding",
                    "reexplainNodeId": "t7-decoding-reexplain",
                },
                "eight": {
                    "feedback": "Not quite: 8 is the number of data lines, not address lines.",
                    "remediation": r"Address lines come from the number of locations: $2^n=16\mathrm K$ gives $n=14$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "address-lines-from-data-width",
                    "nextNodeId": "t7-decoding",
                    "reexplainNodeId": "t7-decoding-reexplain",
                },
            },
            "keywords": ["address decoding", "chip select", "OE", "WE"],
            "choiceExplanations": {
                "fourteen": r"Correct: $2^{14}=16384$.",
                "sixteen": r"Not quite: that selects 64K.",
                "eight": "Not quite: 8 is the data width.",
            },
        },
        {
            "id": "t7-decoding-reexplain",
            "kind": "reexplain",
            "conceptId": "address-decoding",
            "title": "Breaking it down: locations are powers of two",
            "explanation": r"Count how many words the chip stores, then find the exponent of two: $16\mathrm K=16384=2^{14}$, so 14 address lines.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The K shortcut",
                    "content": r"$1\mathrm K=2^{10}$, so $16\mathrm K=2^4\cdot2^{10}=2^{14}$.",
                },
            ],
            "example": r"$32\mathrm K\times8$ needs 15 address lines and has 8 data lines.",
            "question": {
                "prompt": "How many address lines for a 32K×8 chip?",
                "choices": [
                    {"id": "fifteen", "text": "15"},
                    {"id": "thirtytwo", "text": "32"},
                ],
            },
            "outcomes": {
                "fifteen": {
                    "feedback": r"Right: $32\mathrm K=2^{15}$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-cache",
                },
                "thirtytwo": {
                    "feedback": "Careful: 32K is the number of locations, not the number of address lines.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "address-lines-from-data-width",
                    "nextNodeId": "t7-cache",
                },
            },
            "keywords": ["address lines"],
            "choiceExplanations": {
                "fifteen": r"Correct: $2^{15}=32\mathrm K$.",
                "thirtytwo": "Not quite: find the exponent of two.",
            },
        },
        {
            "id": "t7-cache",
            "conceptId": "cache-basics",
            "title": "Cache turns locality into speed",
            "explanation": r"A cache is a small fast memory holding recently used blocks. A hit costs the cache time; a miss also pays the memory time. The average access time is $t_{avg}=h\,t_{cache}+(1-h)\,t_{memory}$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Hit rate and average time",
                    "content": r"Hit rate $h=\frac{\text{hits}}{\text{hits}+\text{misses}}$. Mapping can be direct (one line per block), fully associative (any line), or set associative (a set of lines).",
                },
                {
                    "kind": "why",
                    "title": "Why it works",
                    "content": "Programs reuse data and nearby data (temporal and spatial locality), so a small cache serves most requests.",
                },
            ],
            "example": r"$t_{cache}=1$ ns, $t_{memory}=101$ ns, $h=0.9$: $t_{avg}=0.9\cdot1+0.1\cdot101=0.9+10.1=11$ ns, instead of 101 ns.",
            "question": {
                "prompt": r"With $t_{cache}=1$ ns, $t_{memory}=101$ ns and hit rate $0.9$, what is the average access time?",
                "choices": [
                    {"id": "eleven", "text": "11 ns"},
                    {"id": "ten", "text": "10 ns"},
                    {"id": "hundred-one", "text": "101 ns"},
                ],
            },
            "outcomes": {
                "eleven": {
                    "feedback": r"Right: $0.9\cdot1+0.1\cdot101=11$ ns.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-parity",
                },
                "ten": {
                    "feedback": "Not quite: that ignores the cache time term (0.9 ns) and rounds the miss term.",
                    "remediation": r"Compute both terms: $h\,t_{cache}=0.9$ and $(1-h)t_{memory}=10.1$; add them.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "average-time-missing-cache-term",
                    "nextNodeId": "t7-cache",
                    "reexplainNodeId": "t7-cache-reexplain",
                },
                "hundred-one": {
                    "feedback": "Not quite: that is the time with no cache at all.",
                    "remediation": r"Most accesses hit: weight each time by its probability.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "average-time-ignores-hit-rate",
                    "nextNodeId": "t7-cache",
                    "reexplainNodeId": "t7-cache-reexplain",
                },
            },
            "keywords": ["cache", "hit rate", "average access time", "associativity"],
            "choiceExplanations": {
                "eleven": r"Correct: $0.9+10.1=11$ ns.",
                "ten": "Not quite: both terms must be included.",
                "hundred-one": "Not quite: that ignores hits.",
            },
        },
        {
            "id": "t7-cache-reexplain",
            "kind": "reexplain",
            "conceptId": "cache-basics",
            "title": "Breaking it down: a weighted average of two times",
            "explanation": "Each access either hits (probability h) or misses (probability 1−h). Multiply each outcome's time by its probability and add.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Keep both terms",
                    "content": r"$h\,t_{cache}+(1-h)\,t_{memory}$. With $h=0.9$: $0.9\cdot1+0.1\cdot101$.",
                },
            ],
            "example": r"With $h=0.5$: $0.5\cdot1+0.5\cdot101=51$ ns.",
            "question": {
                "prompt": r"$h=0.5$, $t_{cache}=1$, $t_{memory}=101$: average time?",
                "choices": [
                    {"id": "fiftyone", "text": "51 ns"},
                    {"id": "hundredone", "text": "101 ns"},
                ],
            },
            "outcomes": {
                "fiftyone": {
                    "feedback": "Right: half hits, half misses.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t7-parity",
                },
                "hundredone": {
                    "feedback": "Careful: that ignores the 50% of accesses that hit.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "average-time-ignores-hit-rate",
                    "nextNodeId": "t7-parity",
                },
            },
            "keywords": ["average access time"],
            "choiceExplanations": {
                "fiftyone": r"Correct: $0.5+50.5=51$ ns.",
                "hundredone": "Not quite: weight by the hit rate.",
            },
        },
        {
            "id": "t7-parity",
            "conceptId": "error-detection",
            "title": "Parity detects a single-bit error",
            "explanation": "A parity bit is chosen so the total number of 1s is even (even parity) or odd (odd parity). A single bit error flips the parity, so it is detected; parity cannot correct the error or detect all multi-bit errors.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Choosing the bit",
                    "content": r"For even parity, the parity bit equals the XOR of the data bits. With data `1011` (three 1s), the parity bit is 1, giving four 1s.",
                },
                {
                    "kind": "why",
                    "title": "Detection versus correction",
                    "content": "Hamming codes add several parity bits so the syndrome points to the error position, enabling correction.",
                },
            ],
            "example": "Data `1011` with even parity is stored as `10111`; receiving `10011` has an odd number of 1s, so an error is flagged.",
            "question": {
                "prompt": "What is the even-parity bit for data `1011`?",
                "choices": [
                    {"id": "one", "text": "1"},
                    {"id": "zero", "text": "0"},
                ],
            },
            "outcomes": {
                "one": {
                    "feedback": "Right: three 1s is odd, so append 1 to make four (even).",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "zero": {
                    "feedback": "Not quite: appending 0 leaves three 1s, which is odd.",
                    "remediation": "Count the 1s in the data; choose the parity bit that makes the total even.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "parity-bit-inverted",
                    "nextNodeId": "t7-parity",
                    "reexplainNodeId": "t7-parity-reexplain",
                },
            },
            "keywords": ["parity", "error detection", "hamming code"],
            "choiceExplanations": {
                "one": "Correct: 1011 has three 1s; add 1 to reach four.",
                "zero": "Not quite: that leaves an odd count.",
            },
        },
        {
            "id": "t7-parity-reexplain",
            "kind": "reexplain",
            "conceptId": "error-detection",
            "title": "Breaking it down: make the count of 1s even",
            "explanation": "Even parity means the total count of 1s, data plus parity bit, is even. Count first, then decide.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Count, then choose",
                    "content": "`1011` has three 1s (odd) → parity 1. `1010` has two (even) → parity 0.",
                },
            ],
            "example": "`1100` has two 1s, so even parity is 0 and the stored word is `11000`.",
            "question": {
                "prompt": "Even-parity bit for `1100`?",
                "choices": [
                    {"id": "zero", "text": "0"},
                    {"id": "one", "text": "1"},
                ],
            },
            "outcomes": {
                "zero": {
                    "feedback": "Right: two 1s is already even.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "one": {
                    "feedback": "Careful: adding 1 would make three 1s, which is odd.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "parity-bit-inverted",
                    "nextNodeId": None,
                },
            },
            "keywords": ["parity"],
            "choiceExplanations": {
                "zero": "Correct: keep the count even.",
                "one": "Not quite: that makes it odd.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc215-t7.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc215-t7", **enc}, f, ensure_ascii=False)
    print("csc215-t7 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
