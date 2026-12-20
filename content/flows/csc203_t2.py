import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t2-product-sum",
    "foundation": {
        "title": "Foundation: count by breaking a choice into steps or cases",
        "explanation": "Most counting problems are one of two shapes: do this and then that (multiply), or do this or that (add). Once you can see which shape a problem has, the formulas for permutations and combinations are just careful applications of it.",
        "sections": [
            {
                "kind": "formal",
                "title": "The two rules",
                "content": r"**Product rule:** if a task has $m$ outcomes for the first step and $n$ for the second, it has $mn$ outcomes. **Sum rule:** if two cases cannot happen together and have $m$ and $n$ outcomes, the total is $m+n$.",
            },
            {
                "kind": "why",
                "title": "Ask two questions",
                "content": "Does order matter? Is repetition allowed? The answers choose between permutations, combinations, powers and multiset formulas.",
            },
        ],
        "visual": {
            "kind": "comparison",
            "title": "Multiply or add?",
            "items": [
                {"label": "AND (steps)", "content": "Multiply: 3 starters and 4 mains → 12 meals"},
                {"label": "OR (cases)", "content": "Add: 3 vegetarian or 4 meat mains → 7 mains"},
            ],
        },
        "keywords": ["product rule", "sum rule", "permutation", "combination", "counting"],
    },
    "nodes": [
        {
            "id": "t2-product-sum",
            "conceptId": "product-sum-rules",
            "title": "Multiply for steps, add for cases",
            "explanation": "A sequence of independent choices multiplies: each first choice can pair with every second choice. Alternatives that cannot overlap add.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Recognise the words",
                    "content": "“And then”, “for each”, “with” usually signal the product rule. “Either”, “or”, “at least one of the disjoint cases” signal the sum rule.",
                },
                {
                    "kind": "why",
                    "title": "Why adding can be wrong",
                    "content": "If two cases overlap, adding counts the overlap twice. That is exactly what inclusion–exclusion corrects.",
                },
            ],
            "example": r"A menu has 3 starters and 4 mains: $3\cdot4=12$ two-course meals. But 3 vegetarian mains or 4 meat mains gives $3+4=7$ mains, because a main is one choice from disjoint categories.",
            "question": {
                "prompt": "A menu has 3 starters and 4 mains. How many two-course meals (one starter and one main) are possible?",
                "choices": [
                    {"id": "twelve", "text": "12"},
                    {"id": "seven", "text": "7"},
                    {"id": "thirtyfour", "text": "34"},
                ],
            },
            "outcomes": {
                "twelve": {
                    "feedback": r"Right: each of the 3 starters pairs with each of the 4 mains.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-permutations",
                },
                "seven": {
                    "feedback": r"Not quite: 7 is $3+4$, which counts single dishes, not pairs.",
                    "remediation": r"For each starter there are 4 mains: $3\cdot4$, not $3+4$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adds-instead-of-multiplies",
                    "nextNodeId": "t2-product-sum",
                    "reexplainNodeId": "t2-product-sum-reexplain",
                },
                "thirtyfour": {
                    "feedback": r"Not quite: combining the numbers as digits (34) is not a counting rule.",
                    "remediation": r"List the structure: starter × main, so multiply the counts.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adds-instead-of-multiplies",
                    "nextNodeId": "t2-product-sum",
                    "reexplainNodeId": "t2-product-sum-reexplain",
                },
            },
            "keywords": ["product rule", "sum rule"],
            "choiceExplanations": {
                "twelve": r"Correct: $3\cdot4=12$.",
                "seven": "Not quite: the sizes add only for alternative cases.",
                "thirtyfour": "Not quite: no counting rule concatenates the numbers.",
            },
        },
        {
            "id": "t2-product-sum-reexplain",
            "kind": "reexplain",
            "conceptId": "product-sum-rules",
            "title": "Breaking it down: build each outcome in steps",
            "explanation": "Picture a two-column table: one row for each starter, one column for each main. The number of cells is the number of meals, and a table with 3 rows and 4 columns has 12 cells.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Rows times columns",
                    "content": r"Steps multiply: $m$ choices then $n$ choices gives $mn$ paths.",
                },
            ],
            "example": r"2 shirts and 3 trousers: $2\cdot3=6$ outfits, not 5.",
            "question": {
                "prompt": "2 shirts and 3 trousers: how many outfits?",
                "choices": [
                    {"id": "six", "text": "6"},
                    {"id": "five", "text": "5"},
                ],
            },
            "outcomes": {
                "six": {
                    "feedback": r"Right: $2\cdot3=6$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-permutations",
                },
                "five": {
                    "feedback": r"Careful: $5$ is the sum, which would count shirts and trousers separately.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "adds-instead-of-multiplies",
                    "nextNodeId": "t2-permutations",
                },
            },
            "keywords": ["product rule"],
            "choiceExplanations": {
                "six": r"Correct: $2\cdot3$.",
                "five": "Not quite: an outfit combines both choices.",
            },
        },
        {
            "id": "t2-permutations",
            "conceptId": "permutations",
            "title": "Permutations arrange: order matters",
            "explanation": r"Arranging $k$ of $n$ distinct objects in order gives $P(n,k)=n(n-1)\cdots(n-k+1)=\frac{n!}{(n-k)!}$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Why the factors shrink",
                    "content": "After choosing the first object, only $n-1$ remain for the second, then $n-2$, and so on: no repetition because objects are used once.",
                },
            ],
            "example": r"Arranging 3 of 5 books in a row: $5\cdot4\cdot3=60=P(5,3)$.",
            "question": {
                "prompt": "How many ways can 3 of 5 distinct books be arranged in a row?",
                "choices": [
                    {"id": "sixty", "text": "60"},
                    {"id": "ten", "text": "10"},
                    {"id": "hundredtwentyfive", "text": "125"},
                ],
            },
            "outcomes": {
                "sixty": {
                    "feedback": r"Right: $5\cdot4\cdot3=60$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-combinations",
                },
                "ten": {
                    "feedback": r"Not quite: 10 is $C(5,3)$, the unordered count. The books are in a row, so order matters.",
                    "remediation": r"Arrange means order matters: first position has 5 choices, then 4, then 3.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "order-ignored",
                    "nextNodeId": "t2-permutations",
                    "reexplainNodeId": "t2-permutations-reexplain",
                },
                "hundredtwentyfive": {
                    "feedback": r"Not quite: $125=5^3$ allows reusing a book, which arranging does not.",
                    "remediation": r"Each book is used at most once, so the number of choices decreases at each position.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "repetition-allowed-by-default",
                    "nextNodeId": "t2-permutations",
                    "reexplainNodeId": "t2-permutations-reexplain",
                },
            },
            "keywords": ["permutation", "factorial", "arrangement"],
            "choiceExplanations": {
                "sixty": r"Correct: $P(5,3)=60$.",
                "ten": r"Not quite: that is $C(5,3)$.",
                "hundredtwentyfive": r"Not quite: that allows reuse ($5^3$).",
            },
        },
        {
            "id": "t2-permutations-reexplain",
            "kind": "reexplain",
            "conceptId": "permutations",
            "title": "Breaking it down: one fewer choice each position",
            "explanation": "Fill positions left to right. The first has n options, the second n−1 (one object is used), and so on for k positions. Multiply the k factors.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Slots",
                    "content": r"3 positions from 5 books: $5\cdot4\cdot3$.",
                },
            ],
            "example": r"2 of 4 runners finishing first and second: $4\cdot3=12$.",
            "question": {
                "prompt": "How many 2-letter arrangements from {a,b,c,d} without repeating a letter?",
                "choices": [
                    {"id": "twelve", "text": "12"},
                    {"id": "six", "text": "6"},
                ],
            },
            "outcomes": {
                "twelve": {
                    "feedback": r"Right: $4\cdot3=12$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-combinations",
                },
                "six": {
                    "feedback": r"Careful: 6 is the unordered count $C(4,2)$; “ab” and “ba” are different arrangements.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "order-ignored",
                    "nextNodeId": "t2-combinations",
                },
            },
            "keywords": ["permutation"],
            "choiceExplanations": {
                "twelve": r"Correct: $4\cdot3$.",
                "six": "Not quite: order distinguishes the arrangements.",
            },
        },
        {
            "id": "t2-combinations",
            "conceptId": "combinations",
            "title": "Combinations choose: order does not matter",
            "explanation": r"Choosing $k$ of $n$ objects without regard to order gives $C(n,k)=\frac{n!}{k!(n-k)!}$. Each unordered set corresponds to $k!$ orderings, so divide the permutation count by $k!$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "From permutations to combinations",
                    "content": r"$C(n,k)=\frac{P(n,k)}{k!}$. Choosing a team is different from awarding gold and silver medals.",
                },
            ],
            "example": r"Choosing 2 students from 5 for an unordered pair: $\frac{5\cdot4}{2}=10$.",
            "question": {
                "prompt": "How many ways to choose 2 students from 5 when the pair is unordered?",
                "choices": [
                    {"id": "ten", "text": "10"},
                    {"id": "twenty", "text": "20"},
                    {"id": "twentyfive", "text": "25"},
                ],
            },
            "outcomes": {
                "ten": {
                    "feedback": r"Right: $C(5,2)=10$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-choose-tool",
                },
                "twenty": {
                    "feedback": r"Not quite: 20 is $P(5,2)$, which counts the two orders of each pair separately.",
                    "remediation": r"Each pair was counted twice (AB and BA), so divide by $2!$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "permutation-used-for-combination",
                    "nextNodeId": "t2-combinations",
                    "reexplainNodeId": "t2-combinations-reexplain",
                },
                "twentyfive": {
                    "feedback": r"Not quite: $25=5^2$ would allow choosing the same student twice.",
                    "remediation": r"Choose without replacement and ignore order: $C(5,2)$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "repetition-allowed-by-default",
                    "nextNodeId": "t2-combinations",
                    "reexplainNodeId": "t2-combinations-reexplain",
                },
            },
            "keywords": ["combination", "choose", "binomial coefficient"],
            "choiceExplanations": {
                "ten": r"Correct: $C(5,2)=10$.",
                "twenty": r"Not quite: that is $P(5,2)$.",
                "twentyfive": r"Not quite: that allows repetition.",
            },
        },
        {
            "id": "t2-combinations-reexplain",
            "kind": "reexplain",
            "conceptId": "combinations",
            "title": "Breaking it down: divide the orderings away",
            "explanation": "A permutation counts ordered selections. If you only care which objects were selected, every set of k objects has been counted k! times, once per ordering. Divide by k!.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "A pair is counted twice",
                    "content": r"$\{A,B\}$ appears as AB and BA, so $C(5,2)=P(5,2)/2=10$.",
                },
            ],
            "example": r"Choose 3 of 6: $C(6,3)=20$.",
            "question": {
                "prompt": "How many 3-person committees from 6 people?",
                "choices": [
                    {"id": "twenty", "text": "20"},
                    {"id": "hundredtwenty", "text": "120"},
                ],
            },
            "outcomes": {
                "twenty": {
                    "feedback": r"Right: $C(6,3)=20$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-choose-tool",
                },
                "hundredtwenty": {
                    "feedback": r"Careful: 120 is $P(6,3)$; a committee has no order.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "permutation-used-for-combination",
                    "nextNodeId": "t2-choose-tool",
                },
            },
            "keywords": ["combination"],
            "choiceExplanations": {
                "twenty": r"Correct: $20$.",
                "hundredtwenty": r"Not quite: divide by $3!$.",
            },
        },
        {
            "id": "t2-choose-tool",
            "conceptId": "counting-tool-choice",
            "title": "Pick the tool from two questions",
            "explanation": "Ask whether order matters and whether repetition is allowed. The four answers select permutations, combinations, powers, or a multiset formula.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The decision table",
                    "content": r"Order matters, no repetition: $P(n,k)$. Order not relevant, no repetition: $C(n,k)$. Order matters, repetition allowed: $n^k$. Order not relevant, repetition allowed: $C(n+k-1,k)$.",
                },
            ],
            "example": "A 4-digit password with repetition: order matters (digits are positional) and repetition is allowed, so 10^4 = 10000.",
            "question": {
                "prompt": "A 4-digit password may repeat digits. How many passwords?",
                "choices": [
                    {"id": "tenk", "text": "10,000"},
                    {"id": "p10-4", "text": "5,040"},
                    {"id": "c10-4", "text": "210"},
                ],
            },
            "outcomes": {
                "tenk": {
                    "feedback": r"Right: $10^4$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-pigeonhole",
                },
                "p10-4": {
                    "feedback": r"Not quite: 5040 is $P(10,4)$, which forbids repetition.",
                    "remediation": r"Repetition is allowed, so each of the 4 positions has all 10 choices: $10^4$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "repetition-allowed-by-default",
                    "nextNodeId": "t2-choose-tool",
                    "reexplainNodeId": "t2-choose-tool-reexplain",
                },
                "c10-4": {
                    "feedback": r"Not quite: 210 is $C(10,4)$, which ignores position order.",
                    "remediation": r"Digits in different positions give different passwords, so order matters: $10^4$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "order-ignored",
                    "nextNodeId": "t2-choose-tool",
                    "reexplainNodeId": "t2-choose-tool-reexplain",
                },
            },
            "keywords": ["decision", "repetition", "order"],
            "choiceExplanations": {
                "tenk": r"Correct: $10^4$.",
                "p10-4": "Not quite: that forbids repetition.",
                "c10-4": "Not quite: that ignores order.",
            },
        },
        {
            "id": "t2-choose-tool-reexplain",
            "kind": "reexplain",
            "conceptId": "counting-tool-choice",
            "title": "Breaking it down: answer the two questions explicitly",
            "explanation": "Write “order matters?” and “repetition allowed?” at the top of your solution before computing. The wrong formula usually comes from answering one of them implicitly.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Password versus committee",
                    "content": r"Password: order matters, repetition allowed → $n^k$. Committee: order irrelevant, no repetition → $C(n,k)$.",
                },
            ],
            "example": "Choosing 2 toppings from 8: order irrelevant, no repetition → C(8,2)=28.",
            "question": {
                "prompt": "Choosing 2 toppings from 8: which formula?",
                "choices": [
                    {"id": "comb", "text": r"$C(8,2)$"},
                    {"id": "perm", "text": r"$P(8,2)$"},
                ],
            },
            "outcomes": {
                "comb": {
                    "feedback": "Right: a topping pair has no order.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t2-pigeonhole",
                },
                "perm": {
                    "feedback": "Careful: pepperoni-then-cheese is the same pair as cheese-then-pepperoni.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "permutation-used-for-combination",
                    "nextNodeId": "t2-pigeonhole",
                },
            },
            "keywords": ["combination", "permutation"],
            "choiceExplanations": {
                "comb": "Correct: unordered.",
                "perm": "Not quite: order is irrelevant here.",
            },
        },
        {
            "id": "t2-pigeonhole",
            "conceptId": "pigeonhole",
            "title": "Pigeonhole: more items than categories forces a collision",
            "explanation": "If n items are placed into m categories and n > m, at least one category holds two or more items. It is a guaranteed-existence argument, not a count of which category.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "The principle",
                    "content": r"If $n$ objects go into $m$ boxes and $n>m$, some box has at least $\lceil n/m\rceil$ objects. Generalized form: some box has at least the ceiling.",
                },
            ],
            "example": "13 people and 12 birth months guarantee at least two people share a month.",
            "question": {
                "prompt": "13 people, 12 possible birth months. What is guaranteed?",
                "choices": [
                    {"id": "share", "text": "At least two people share a birth month"},
                    {"id": "all", "text": "Every month is used"},
                    {"id": "one", "text": "At most one person per month"},
                ],
            },
            "outcomes": {
                "share": {
                    "feedback": "Right: 13 items into 12 boxes forces a collision.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "all": {
                    "feedback": "Not quite: the principle guarantees a collision, not that every month appears.",
                    "remediation": "With more items than boxes, some box must repeat; others may stay empty.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pigeonhole-alls",
                    "nextNodeId": "t2-pigeonhole",
                    "reexplainNodeId": "t2-pigeonhole-reexplain",
                },
                "one": {
                    "feedback": "Not quite: that is impossible with 13 people in 12 months.",
                    "remediation": "Count: 13 > 12, so a repeat is forced.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pigeonhole-alls",
                    "nextNodeId": "t2-pigeonhole",
                    "reexplainNodeId": "t2-pigeonhole-reexplain",
                },
            },
            "keywords": ["pigeonhole principle", "existence"],
            "choiceExplanations": {
                "share": "Correct: a collision is forced.",
                "all": "Not quite: no month need be used.",
                "one": "Not quite: impossible.",
            },
        },
        {
            "id": "t2-pigeonhole-reexplain",
            "kind": "reexplain",
            "conceptId": "pigeonhole",
            "title": "Breaking it down: count objects and boxes",
            "explanation": "Identify what plays the role of pigeons (objects) and holes (categories). If pigeons outnumber holes, a hole must contain two pigeons.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The worst case",
                    "content": "Spread items as evenly as possible: with 13 items and 12 boxes, one extra must double up somewhere.",
                },
            ],
            "example": "5 socks in 3 colours: at least two socks match.",
            "question": {
                "prompt": "5 socks, 3 colours: what is guaranteed?",
                "choices": [
                    {"id": "match", "text": "At least two socks share a colour"},
                    {"id": "each", "text": "Every colour appears"},
                ],
            },
            "outcomes": {
                "match": {
                    "feedback": "Right: 5 > 3.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "each": {
                    "feedback": "Careful: one colour could be unused; only a repeated colour is forced.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "pigeonhole-alls",
                    "nextNodeId": None,
                },
            },
            "keywords": ["pigeonhole"],
            "choiceExplanations": {
                "match": "Correct: a repeat is forced.",
                "each": "Not quite: a colour may be empty.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t2.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t2", **enc}, f, ensure_ascii=False)
    print("csc203-t2 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
