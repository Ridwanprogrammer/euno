import json
from flowlib import encode

FLOW = {
    "version": 3,
    "startNodeId": "t8-degree",
    "foundation": {
        "title": "Foundation: a graph is vertices plus pairwise relationships",
        "explanation": "Graph theory studies objects and the connections between them: cities and roads, people and friendships, routers and cables. A graph is written $G=(V,E)$ with a vertex set $V$ and an edge set $E$, and almost every question becomes cleaner once you draw it and count degrees, paths and cycles.",
        "sections": [
            {
                "kind": "formal",
                "title": "The vocabulary",
                "content": r"**Undirected:** edges are unordered pairs $\{u,v\}$. **Directed (digraph):** edges are ordered pairs $(u,v)$. **Simple:** no loops and no parallel edges. The **degree** $\deg(v)$ counts edges incident to $v$ (in a digraph, split into in-degree and out-degree). A **path** is a sequence of vertices joined by edges; a **cycle** is a closed path with no other repeats. A graph is **connected** when every pair of vertices is joined by a path, and a digraph is **strongly connected** when paths exist in both directions. A **tree** is connected and acyclic.",
            },
            {
                "kind": "why",
                "title": "Why it matters",
                "content": "Shortest paths, minimum spanning trees and network flow all run on graphs; so do compilers (control-flow graphs), databases (entity-relationship diagrams) and AI (knowledge graphs, neural networks). The counting invariants below are the standard exam material.",
            },
        ],
        "keywords": ["graph", "vertex", "edge", "degree", "path", "cycle", "connected", "tree"],
    },
    "nodes": [
        {
            "id": "t8-degree",
            "conceptId": "degrees-handshaking",
            "title": "Every edge adds 2 to the degree sum",
            "explanation": r"The degree of a vertex is the number of edges incident to it. Summing degrees over all vertices counts each edge exactly twice, once at each endpoint, so $\sum_v \deg(v)=2|E|$. A corollary: the number of vertices with odd degree is always even.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Handshaking lemma",
                    "content": r"$\sum_{v\in V}\deg(v)=2|E|$. Hence the degree sum is even, and the count of odd-degree vertices is even.",
                },
                {
                    "kind": "why",
                    "title": "Why the corollary follows",
                    "content": r"Split the sum into even and odd degrees: the even part is even and the total is even, so the odd part must be even too.",
                },
            ],
            "example": "A graph with 9 edges has total degree 18. You can never have exactly 3 vertices of odd degree.",
            "question": {
                "prompt": "A graph has 9 edges. What is the sum of the degrees of all its vertices?",
                "choices": [
                    {"id": "eighteen", "text": "18"},
                    {"id": "nine", "text": "9"},
                    {"id": "depends", "text": "It depends on the number of vertices"},
                ],
            },
            "outcomes": {
                "eighteen": {
                    "feedback": "Right: each of the 9 edges contributes 2.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-representation",
                },
                "nine": {
                    "feedback": "Not quite: that counts each edge once.",
                    "remediation": r"Each edge has two endpoints, so it adds 1 to two degrees: $\sum\deg(v)=2|E|=18$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "edge-counted-once",
                    "nextNodeId": "t8-degree",
                    "reexplainNodeId": "t8-degree-reexplain",
                },
                "depends": {
                    "feedback": "Not quite: the total is fixed by the edge count, not by how many vertices there are.",
                    "remediation": r"Use $\sum_v\deg(v)=2|E|$; spreading 18 over more vertices does not change the sum.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "degree-sum-depends-on-vertex-count",
                    "nextNodeId": "t8-degree",
                    "reexplainNodeId": "t8-degree-reexplain",
                },
            },
            "keywords": ["degree", "handshaking lemma"],
            "choiceExplanations": {
                "eighteen": "Correct: 2 times 9 edges.",
                "nine": "Not quite: an edge touches two endpoints.",
                "depends": "Not quite: the sum is 2|E| regardless of |V|.",
            },
        },
        {
            "id": "t8-degree-reexplain",
            "kind": "reexplain",
            "conceptId": "degrees-handshaking",
            "title": "Breaking it down: count edge endpoints, not edges",
            "explanation": r"Picture each edge as two endpoints. Walking over all edges and tallying endpoints gives $2|E|$, which is exactly the degree sum. So odd degrees must pair up: their count is even.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Odd degrees come in pairs",
                    "content": r"If there were an odd number of odd-degree vertices, their sum would be odd, but it must be even: the even-degree part is even and $2|E|$ is even.",
                },
            ],
            "example": "A path with 4 vertices has degrees 1, 2, 2, 1: two odd vertices.",
            "question": {
                "prompt": "Can a graph have exactly 3 vertices of odd degree?",
                "choices": [
                    {"id": "no", "text": "No: the number of odd-degree vertices is even."},
                    {"id": "yes", "text": "Yes: take a path with 3 edges."},
                ],
            },
            "outcomes": {
                "no": {
                    "feedback": "Right: odd degrees come in pairs.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-representation",
                },
                "yes": {
                    "feedback": r"Careful: a path with 3 edges has degrees 1, 2, 2, 1, which is 2 odd vertices, not 3.",
                    "remediation": r"With 3 odd vertices the degree sum would be odd, contradicting $\sum\deg=2|E|$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "odd-degree-count-odd",
                    "nextNodeId": "t8-representation",
                },
            },
            "keywords": ["handshaking lemma"],
            "choiceExplanations": {
                "no": "Correct: the odd part of an even sum is even.",
                "yes": "Not quite: that example has 2 odd vertices.",
            },
        },
        {
            "id": "t8-representation",
            "conceptId": "graph-representation",
            "title": "Matrix for dense graphs, list for sparse",
            "explanation": r"The adjacency matrix is an $n\times n$ table with a 1 (or a weight) in row $i$, column $j$ when $i$ and $j$ are adjacent; it is symmetric for undirected graphs. The adjacency list stores, for each vertex, only its neighbours. The matrix uses $O(n^2)$ space but answers “is $i$ adjacent to $j$?” in $O(1)$; the list uses $O(n+m)$ space and iterates a vertex's neighbours in $O(\deg v)$.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Space and operations",
                    "content": r"Matrix: $A_{ij}=1$ iff $\{i,j\}\in E$; space $O(n^2)$; edge lookup $O(1)$; good for dense graphs. List: $Adj[v]=\{u:\{v,u\}\in E\}$; space $O(n+m)$; neighbour iteration $O(\deg v)$; good for sparse graphs. Edge list: $O(m)$.",
                },
                {
                    "kind": "why",
                    "title": "Choose by density",
                    "content": r"If $m$ is close to $n^2$ the matrix wastes little; if $m\ll n^2$ the matrix is mostly zeros and the list wins.",
                },
            ],
            "example": "A social network with millions of users and relatively few friendships is sparse: adjacency lists. A dense similarity table between 100 items is fine as a matrix.",
            "question": {
                "prompt": r"For a sparse graph with $n$ vertices and $m\ll n^2$ edges, which representation uses less space?",
                "choices": [
                    {"id": "list", "text": r"The adjacency list, $O(n+m)$"},
                    {"id": "matrix", "text": r"The adjacency matrix, $O(n^2)$"},
                    {"id": "same", "text": "Both use the same space"},
                ],
            },
            "outcomes": {
                "list": {
                    "feedback": "Right: the list only stores the edges that exist.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-trees",
                },
                "matrix": {
                    "feedback": r"Not quite: the matrix stores $n^2$ entries even when almost all are 0.",
                    "remediation": r"Compare $O(n^2)$ with $O(n+m)$: when $m\ll n^2$ the list is much smaller.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "matrix-always-better",
                    "nextNodeId": "t8-representation",
                    "reexplainNodeId": "t8-representation-reexplain",
                },
                "same": {
                    "feedback": r"Not quite: $O(n^2)$ and $O(n+m)$ differ when the graph is sparse.",
                    "remediation": r"A matrix has $n^2$ cells; a list has $n$ headers plus $2m$ entries.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "representation-space-ignores-density",
                    "nextNodeId": "t8-representation",
                    "reexplainNodeId": "t8-representation-reexplain",
                },
            },
            "keywords": ["adjacency matrix", "adjacency list", "sparse", "dense"],
            "choiceExplanations": {
                "list": "Correct: space grows with vertices plus edges.",
                "matrix": "Not quite: quadratic in n.",
                "same": "Not quite: they scale differently.",
            },
        },
        {
            "id": "t8-representation-reexplain",
            "kind": "reexplain",
            "conceptId": "graph-representation",
            "title": "Breaking it down: an undirected graph has a symmetric matrix",
            "explanation": r"Row $i$ of the adjacency matrix records every possible neighbour of $i$. Since $\{i,j\}$ is the same edge as $\{j,i\}$, entry $(i,j)$ equals entry $(j,i)$: the matrix is symmetric. For a digraph, an edge $i\to j$ does not imply $j\to i$, so the matrix need not be symmetric.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Row = vertex",
                    "content": r"A row of a matrix has $n$ entries (all possible neighbours); a row of a list has only the actual neighbours.",
                },
            ],
            "example": r"The triangle has rows 011, 101, 110: symmetric across the diagonal.",
            "question": {
                "prompt": "The adjacency matrix of an undirected graph is always...",
                "choices": [
                    {"id": "symmetric", "text": "Symmetric"},
                    {"id": "diagonal", "text": "Diagonal (zero off the main diagonal)"},
                ],
            },
            "outcomes": {
                "symmetric": {
                    "feedback": "Right: edges are unordered pairs.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-trees",
                },
                "diagonal": {
                    "feedback": "Careful: the off-diagonal entries encode the edges.",
                    "remediation": r"$A_{ij}=A_{ji}=1$ for each edge $\{i,j\}$; only a graph with no edges has zero off-diagonal entries.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "matrix-confused-with-degree-diagonal",
                    "nextNodeId": "t8-trees",
                },
            },
            "keywords": ["adjacency matrix"],
            "choiceExplanations": {
                "symmetric": "Correct for undirected graphs.",
                "diagonal": "Not quite: that would describe a graph with no edges (or only loops).",
            },
        },
        {
            "id": "t8-trees",
            "conceptId": "trees-spanning-trees",
            "title": "A tree with n vertices has exactly n−1 edges",
            "explanation": r"A tree is a connected acyclic undirected graph. For a graph with $n$ vertices, being a tree is equivalent to being connected with $n-1$ edges, or acyclic with $n-1$ edges, or having exactly one path between every pair of vertices. Every connected graph contains a spanning tree, and by Cayley's formula $K_n$ has $n^{n-2}$ spanning trees.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Equivalent characterizations",
                    "content": r"TFAE: (1) $G$ is a tree; (2) connected with $n-1$ edges; (3) acyclic with $n-1$ edges; (4) unique path between any two vertices; (5) connected but deleting any edge disconnects it; (6) acyclic but adding any edge creates exactly one cycle.",
                },
                {
                    "kind": "formal",
                    "title": "Counts",
                    "content": r"Every tree with $n\ge2$ has at least 2 leaves and $\sum_v\deg(v)=2(n-1)$. Spanning trees of $K_n$: $n^{n-2}$ (Cayley).",
                },
            ],
            "example": r"$K_4$ has $4^{4-2}=16$ spanning trees.",
            "question": {
                "prompt": r"How many spanning trees does $K_4$ have?",
                "choices": [
                    {"id": "sixteen", "text": "16"},
                    {"id": "eight", "text": "8"},
                    {"id": "four", "text": "4"},
                ],
            },
            "outcomes": {
                "sixteen": {
                    "feedback": r"Right: Cayley's formula gives $4^{4-2}=16$.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-euler",
                },
                "eight": {
                    "feedback": r"Not quite: $2^{n-1}$ is not the spanning-tree count.",
                    "remediation": r"Cayley's formula: $n^{n-2}=4^2=16$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "spanning-trees-power-confusion",
                    "nextNodeId": "t8-trees",
                    "reexplainNodeId": "t8-trees-reexplain",
                },
                "four": {
                    "feedback": "Not quite: there are 4 vertices, but many more spanning trees.",
                    "remediation": r"Each spanning tree is a choice of 3 of the 6 edges that stays connected; Cayley counts 16.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "spanning-trees-equal-vertices",
                    "nextNodeId": "t8-trees",
                    "reexplainNodeId": "t8-trees-reexplain",
                },
            },
            "keywords": ["tree", "spanning tree", "Cayley's formula", "leaf"],
            "choiceExplanations": {
                "sixteen": r"Correct: $4^{4-2}$.",
                "eight": "Not quite: the formula is n to the n−2.",
                "four": "Not quite: one tree per vertex is not a count.",
            },
        },
        {
            "id": "t8-trees-reexplain",
            "kind": "reexplain",
            "conceptId": "trees-spanning-trees",
            "title": "Breaking it down: edges and vertices are linked in a tree",
            "explanation": r"Start from one vertex and add vertices one at a time: each new vertex must attach by exactly one new edge to stay connected and avoid a cycle. After $n-1$ additions you have $n$ vertices and $n-1$ edges.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "The edge count",
                    "content": r"A tree with $n$ vertices has $n-1$ edges, so for $n\ge2$ the average degree is $2(n-1)/n<2$: at least one vertex has degree 1.",
                },
            ],
            "example": r"$K_4$: 4 vertices, each spanning tree has 3 edges.",
            "question": {
                "prompt": "Every tree with n ≥ 2 vertices has at least how many leaves (degree-1 vertices)?",
                "choices": [
                    {"id": "two", "text": "2"},
                    {"id": "one", "text": "1"},
                ],
            },
            "outcomes": {
                "two": {
                    "feedback": "Right: take a longest path; both of its endpoints are leaves.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-euler",
                },
                "one": {
                    "feedback": "Not quite: a single leaf is impossible in a tree with n ≥ 2.",
                    "remediation": r"In a longest path, each endpoint has no neighbour outside the path, so both are leaves.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "tree-has-one-leaf",
                    "nextNodeId": "t8-euler",
                },
            },
            "keywords": ["tree", "leaf"],
            "choiceExplanations": {
                "two": "Correct: longest-path endpoints are leaves.",
                "one": "Not quite: there are always at least two.",
            },
        },
        {
            "id": "t8-euler",
            "conceptId": "euler-hamiltonian",
            "title": "Euler uses every edge; Hamiltonian visits every vertex",
            "explanation": r"An Euler path traverses every edge exactly once, and an Euler circuit is one that starts and ends at the same vertex. For a connected undirected graph: an Euler circuit exists iff every vertex has even degree, and an Euler path (not circuit) exists iff exactly two vertices have odd degree. A Hamiltonian path visits every vertex exactly once; deciding whether one exists is NP-complete, with only sufficient conditions such as Dirac's and Ore's theorems.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Euler's theorem (undirected)",
                    "content": r"Euler circuit $\iff$ connected and all degrees even. Euler path $\iff$ connected and exactly 2 odd-degree vertices (it starts at one and ends at the other).",
                },
                {
                    "kind": "why",
                    "title": "Euler vs Hamiltonian",
                    "content": r"Euler is about edges, Hamiltonian about vertices. $K_4$ has a Hamiltonian cycle but no Euler circuit, since all four degrees are 3.",
                },
            ],
            "example": r"$K_4$ has the Hamiltonian cycle $1\to2\to3\to4\to1$ but no Euler circuit.",
            "question": {
                "prompt": "Which condition guarantees an Euler circuit in a connected undirected graph?",
                "choices": [
                    {"id": "even", "text": "Every vertex has even degree"},
                    {"id": "two-odd", "text": "Exactly two vertices have odd degree"},
                    {"id": "hamiltonian", "text": "The graph has a Hamiltonian cycle"},
                ],
            },
            "outcomes": {
                "even": {
                    "feedback": "Right: you enter and leave every vertex in pairs.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-coloring",
                },
                "two-odd": {
                    "feedback": "Not quite: that guarantees an Euler path, not an Euler circuit.",
                    "remediation": "A circuit starts and ends at the same vertex, so the two odd endpoints would have to cancel: all degrees even.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "euler-path-vs-circuit",
                    "nextNodeId": "t8-euler",
                    "reexplainNodeId": "t8-euler-reexplain",
                },
                "hamiltonian": {
                    "feedback": "Not quite: Hamiltonian is about vertices, Euler about edges.",
                    "remediation": r"$K_4$ has a Hamiltonian cycle but only odd degrees, so no Euler circuit: check degrees, not vertex visits.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "hamiltonian-implies-euler",
                    "nextNodeId": "t8-euler",
                    "reexplainNodeId": "t8-euler-reexplain",
                },
            },
            "keywords": ["Euler path", "Euler circuit", "Hamiltonian path", "Hamiltonian cycle"],
            "choiceExplanations": {
                "even": "Correct: all even degrees.",
                "two-odd": "Not quite: that is the Euler path condition.",
                "hamiltonian": "Not quite: a different traversal target.",
            },
        },
        {
            "id": "t8-euler-reexplain",
            "kind": "reexplain",
            "conceptId": "euler-hamiltonian",
            "title": "Breaking it down: why even degrees let you come back",
            "explanation": r"Every time an Euler circuit passes through a vertex it uses one edge to enter and another to leave, so edges at that vertex are consumed in pairs. Starting and ending at the same vertex consumes one pair too. Hence all degrees are even. If exactly two are odd, you must start at one and end at the other: an Euler path.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Pair up the edges",
                    "content": r"Euler circuit: every vertex is balanced. Euler path: two vertices are unbalanced (start and end).",
                },
            ],
            "example": r"Square: degrees 2,2,2,2 → Euler circuit. Path with 3 edges: degrees 1,2,2,1 → Euler path.",
            "question": {
                "prompt": "A connected graph has degrees 4, 2, 4, 2. What exists?",
                "choices": [
                    {"id": "circuit", "text": "An Euler circuit"},
                    {"id": "path-only", "text": "Only an Euler path, not a circuit"},
                ],
            },
            "outcomes": {
                "circuit": {
                    "feedback": "Right: all degrees are even.",
                    "conceptStatus": "understood",
                    "nextNodeId": "t8-coloring",
                },
                "path-only": {
                    "feedback": "Careful: 4, 2, 4, 2 has no odd degrees.",
                    "remediation": "An Euler path that is not a circuit needs exactly 2 odd degrees; here there are none, so the circuit exists.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "euler-path-vs-circuit",
                    "nextNodeId": "t8-coloring",
                },
            },
            "keywords": ["Euler circuit"],
            "choiceExplanations": {
                "circuit": "Correct: all even.",
                "path-only": "Not quite: no odd vertices.",
            },
        },
        {
            "id": "t8-coloring",
            "conceptId": "coloring-planarity",
            "title": "Two colors are enough exactly for bipartite graphs",
            "explanation": r"A proper vertex coloring gives adjacent vertices different colors; the chromatic number $\chi(G)$ is the fewest colors needed. $\chi(G)=2$ exactly when $G$ is bipartite, equivalently when it has no odd cycle. So $\chi(C_n)=2$ for even $n$ and $3$ for odd $n$, while $\chi(K_n)=n$. For planar graphs Euler's formula $n-m+f=2$ forces $m\le3n-6$, which is how $K_5$ is shown non-planar.",
            "sections": [
                {
                    "kind": "formal",
                    "title": "Coloring facts",
                    "content": r"$\chi(G)\le\Delta(G)+1$ (greedy). $\chi(G)=2\iff$ bipartite $\iff$ no odd cycle. $\chi(K_n)=n$.",
                },
                {
                    "kind": "formal",
                    "title": "Planarity",
                    "content": r"Connected planar: $n-m+f=2$, so for simple planar with $n\ge3$, $m\le3n-6$. $K_5$: $m=10>9=3\cdot5-6$, non-planar. $K_{3,3}$: $m=9>8=2\cdot6-4$, non-planar.",
                },
            ],
            "example": r"$C_5$ needs 3 colors: alternate two colors around the cycle and the last vertex clashes with the first.",
            "question": {
                "prompt": r"What is $\chi(C_5)$, the chromatic number of a 5-cycle?",
                "choices": [
                    {"id": "three", "text": "3"},
                    {"id": "two", "text": "2"},
                    {"id": "five", "text": "5"},
                ],
            },
            "outcomes": {
                "three": {
                    "feedback": "Right: an odd cycle is not bipartite, and 3 colors suffice.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "two": {
                    "feedback": r"Not quite: 2 colors work only for bipartite graphs, and $C_5$ has an odd cycle.",
                    "remediation": "Alternate two colors: the fifth vertex is adjacent to both colors and needs a third.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "odd-cycle-two-colorable",
                    "nextNodeId": None,
                    "reexplainNodeId": "t8-coloring-reexplain",
                },
                "five": {
                    "feedback": "Not quite: you never need a separate color per vertex.",
                    "remediation": r"Try 2 colors, see the clash, then add just one more: $\chi(C_5)=3$.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "chromatic-equals-vertices",
                    "nextNodeId": None,
                    "reexplainNodeId": "t8-coloring-reexplain",
                },
            },
            "keywords": ["coloring", "chromatic number", "bipartite", "planar", "Euler's formula"],
            "choiceExplanations": {
                "three": "Correct: odd cycle.",
                "two": "Not quite: an odd cycle blocks 2-coloring.",
                "five": "Not quite: colors can be reused.",
            },
        },
        {
            "id": "t8-coloring-reexplain",
            "kind": "reexplain",
            "conceptId": "coloring-planarity",
            "title": "Breaking it down: an odd cycle is the only obstruction to 2 colors",
            "explanation": r"Walking around a cycle with 2 colors, each step must switch color. Returning to the start after an odd number of steps demands the opposite color for the same vertex: impossible. With no odd cycle, color one vertex, then its neighbours the other color, and so on; the two sides are exactly a bipartition.",
            "sections": [
                {
                    "kind": "concept",
                    "title": "Bipartite = 2-colorable",
                    "content": r"$\chi(G)=2\iff G$ is bipartite $\iff$ no odd cycle.",
                },
            ],
            "example": r"$K_3$ is an odd cycle: $\chi=3$. $K_{3,3}$: $\chi=2$.",
            "question": {
                "prompt": "A graph can be colored with 2 colors exactly when...",
                "choices": [
                    {"id": "no-odd", "text": "It has no odd cycle (it is bipartite)"},
                    {"id": "planar", "text": "It is planar"},
                ],
            },
            "outcomes": {
                "no-odd": {
                    "feedback": "Right: the two color classes form the bipartition.",
                    "conceptStatus": "understood",
                    "nextNodeId": None,
                },
                "planar": {
                    "feedback": r"Careful: $K_3$ is planar but needs 3 colors; planarity is not the criterion.",
                    "remediation": r"2-colorability is about odd cycles, not crossings: $\chi(G)=2\iff$ bipartite.",
                    "conceptStatus": "needs_review",
                    "misconceptionId": "planar-implies-bipartite",
                    "nextNodeId": None,
                },
            },
            "keywords": ["bipartite", "chromatic number"],
            "choiceExplanations": {
                "no-odd": "Correct.",
                "planar": "Not quite: planar graphs can need 3 or 4 colors.",
            },
        },
    ],
}

if __name__ == "__main__":
    enc = encode(FLOW)
    with open("csc203-t8.payload.json", "w", encoding="utf-8") as f:
        json.dump({"topicId": "csc203-t8", **enc}, f, ensure_ascii=False)
    print("csc203-t8 OK:", enc["total"], "chars |", len(enc["learningGuide"]), "+", len(enc["learningGuide2"]), "|", len(FLOW["nodes"]), "nodes")
