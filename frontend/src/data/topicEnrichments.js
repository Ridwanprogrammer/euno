import { MTH201_FLOW_PATCHES } from './mth201FlowEnrichments'

/**
 * Curated per-topic diagrams, images, Mermaid charts, and course banners.
 * Keeps Appwrite documents lightweight while ensuring every course has rich
 * visuals in both Learn sessions and Notes.
 */
const COURSE_FALLBACK_VISUALS = {
  MTH201: {
    image: '/media/mth201-domain-range.svg',
    alt: 'Comparison of real-valued function domains and ranges',
    caption: 'Visualizing inputs, restrictions, and outputs in real analysis.',
  },
  CSC203: {
    image: '/media/csc203-set-venn.svg',
    alt: 'Set operations Venn diagram',
    caption: 'Discrete structures connect sets, relations, graphs, and proofs.',
  },
  CSC215: {
    image: '/media/csc215-gate-symbols.svg',
    alt: 'Standard digital logic gate symbols',
    caption: 'Boolean operations implemented directly in digital hardware.',
  },
  COS201: {
    image: '/media/cos201-oop-encapsulation.svg',
    alt: 'Java object encapsulation and stack-to-heap reference diagram',
    caption: 'How Java structures data, state, and execution flow.',
  },
  CSC201: {
    image: '/media/csc201-sdlc-models.svg',
    alt: 'Software development process models and UML class relationships',
    caption: 'Engineering software through structured models and design.',
  },
}

const TOPIC_VISUALS = {
  // MTH201
  'mth201-t1': {
    foundationMedia: {
      src: '/media/mth201-domain-range.svg',
      alt: 'Graphs of f(x) = 1/x^2 and g(x) = sqrt(x) highlighting domain restrictions and ranges',
      caption: 'Domain restricts what goes in; range is what the rule actually outputs.',
    },
    nodeVisuals: {
      't1-domain-range': {
        kind: 'diagram',
        title: 'See how domain restrictions shape the graph',
        src: '/media/mth201-domain-range.svg',
        alt: 'Domain and range comparison for 1/x^2 and sqrt(x)',
        caption: 'Left: 1/x^2 excludes x = 0 and only outputs positive numbers. Right: sqrt(x) begins at x = 0.',
      },
    },
    notesMedia: [
      {
        markdown: '![Domain and range of 1/x^2 and sqrt(x)](/media/mth201-domain-range.svg "Left: f(x) = 1/x^2 skips x = 0 and stays positive. Right: g(x) = sqrt(x) accepts only x >= 0.")',
      },
    ],
  },
  'mth201-t2': {
    foundationMedia: {
      src: '/media/mth201-mvt-tangent.svg',
      alt: 'Curve with secant slope and parallel tangent line',
      caption: 'Derivatives measure instantaneous tangent slope; integrals accumulate area.',
    },
    notesMedia: [
      {
        markdown: '```mermaid\nflowchart LR\n  A["Position / Total F(x)"] -->|"Differentiate d/dx"| B["Rate of Change f(x)"]\n  B -->|"Integrate ∫ f(x) dx"| A\n```',
      },
    ],
  },
  'mth201-t3': {
    foundationMedia: {
      src: '/media/mth201-mvt-tangent.svg',
      alt: 'Mean Value Theorem showing secant line through endpoints parallel to tangent at c',
      caption: 'At least one interior tangent matches the average secant slope.',
    },
    nodeVisuals: {
      't3-average-instant': {
        kind: 'diagram',
        title: 'Secant slope equals tangent slope at some interior c',
        src: '/media/mth201-mvt-tangent.svg',
        alt: 'Mean Value Theorem geometric diagram',
        caption: 'The dashed secant line from a to b is parallel to the tangent line at c.',
      },
    },
    notesMedia: [
      {
        markdown: '![Geometric meaning of the Mean Value Theorem](/media/mth201-mvt-tangent.svg "The secant line connecting (a, f(a)) and (b, f(b)) has the same slope as the tangent line at some interior point c.")',
      },
    ],
  },
  'mth201-t4': {
    foundationMedia: {
      src: '/media/mth201-taylor-approx.svg',
      alt: 'Taylor polynomials P1(x) and P3(x) hugging sin(x) near x = 0',
      caption: 'Adding higher-order derivative terms bends the polynomial to hug the curve farther from a.',
    },
    nodeVisuals: {
      't4-local-model': {
        kind: 'diagram',
        title: 'Higher-degree Taylor polynomials hug the curve wider',
        src: '/media/mth201-taylor-approx.svg',
        alt: 'Taylor approximations P1 and P3 of sin(x)',
        caption: 'P1(x) = x matches value and slope at 0; P3(x) = x - x^3/6 also matches curvature.',
      },
    },
    notesMedia: [
      {
        markdown: '![Taylor polynomial approximations of sin(x)](/media/mth201-taylor-approx.svg "Linear P1(x) and cubic P3(x) centered at a = 0 hug sin(x) across a widening interval.")',
      },
    ],
  },
  'mth201-t5': {
    foundationMedia: {
      src: '/media/mth201-partial-surface.svg',
      alt: '3D surface sliced by a constant-y plane',
      caption: 'A function of two variables forms a surface above a domain region in the xy-plane.',
    },
    notesMedia: [
      {
        markdown: '![Surface z = f(x,y) and slice plane](/media/mth201-partial-surface.svg "Slicing a 2-variable surface by freezing one coordinate turns it into a familiar 1D curve.")',
      },
    ],
  },
  'mth201-t6': {
    foundationMedia: {
      src: '/media/mth201-partial-surface.svg',
      alt: 'Partial derivative as slope along a constant-y slice of a surface',
      caption: 'Freeze y = y0 to slice the surface into a 1D curve; its tangent slope is df/dx.',
    },
    nodeVisuals: {
      't6-freeze': {
        kind: 'diagram',
        title: 'Freezing y slices the surface into a single curve',
        src: '/media/mth201-partial-surface.svg',
        alt: '3D surface with y = y0 slice plane and tangent slope df/dx',
        caption: 'Holding y constant restricts motion to the x-axis slice.',
      },
    },
    notesMedia: [
      {
        markdown: '![Partial derivative slice on a 3D surface](/media/mth201-partial-surface.svg "Hold y = y0 constant to take ∂f/∂x; hold x = x0 constant to take ∂f/∂y.")',
      },
    ],
  },
  'mth201-t7': {
    foundationMedia: {
      src: '/media/mth201-partial-surface.svg',
      alt: 'Gradient and surface optimization slice',
      caption: 'At constrained optima, the objective gradient aligns with the constraint gradient.',
    },
    notesMedia: [
      {
        markdown: '```mermaid\nflowchart TD\n  A["Find critical candidates: ∇f = 0"] --> B["Compute D = fxx·fyy - (fxy)²"]\n  B -->|"D < 0"| C["Saddle Point"]\n  B -->|"D > 0 and fxx > 0"| D["Local Minimum"]\n  B -->|"D > 0 and fxx < 0"| E["Local Maximum"]\n  B -->|"D = 0"| F["Inconclusive — inspect directly"]\n```',
      },
    ],
  },
  'mth201-t8': {
    foundationMedia: {
      src: '/media/mth201-taylor-approx.svg',
      alt: 'Linear tangent approximation near the center point',
      caption: 'Over a tiny step dx, a smooth curve closely follows its tangent approximation.',
    },
  },
  'mth201-t9': {
    foundationMedia: {
      src: '/media/mth201-partial-surface.svg',
      alt: 'Multivariable integration domain and surface height',
      caption: 'Line integrals accumulate along curves; multiple integrals accumulate over 2D/3D regions.',
    },
  },

  // CSC203
  'csc203-t1': {
    foundationMedia: {
      src: '/media/csc203-set-venn.svg',
      alt: 'Venn diagrams for Union, Intersection, and Set Difference',
      caption: 'Visualizing how sets combine, overlap, and partition.',
    },
    nodeVisuals: {
      't1-operations': {
        kind: 'diagram',
        title: 'Set operations at a glance',
        src: '/media/csc203-set-venn.svg',
        alt: 'Venn diagrams for A union B, A intersect B, and A minus B',
        caption: 'Union combines both sets; Intersection keeps overlap; Difference removes B from A.',
      },
    },
    notesMedia: [
      {
        markdown: '![Set operations Venn diagrams](/media/csc203-set-venn.svg "Union, Intersection, and Set Difference inside universal set U.")',
      },
    ],
  },
  'csc203-t3': {
    nodeVisuals: {
      't3-partial-order': {
        kind: 'mermaid',
        title: 'Hasse diagram for divisibility on {1, 2, 3, 6}',
        code: 'graph BT\n  1((1)) --> 2((2))\n  1 --> 3((3))\n  2 --> 6((6))\n  3 --> 6',
        caption: 'Edges go upward from divisor to multiple, omitting self-loops and transitive shortcuts.',
      },
    },
    notesMedia: [
      {
        markdown: '```mermaid\ngraph BT\n  1((1)) --> 2((2))\n  1 --> 3((3))\n  2 --> 6((6))\n  3 --> 6\n```',
      },
    ],
  },
  'csc203-t4': {
    nodeVisuals: {
      't4-injective-surjective': {
        kind: 'comparison',
        title: 'Injective vs. Surjective vs. Bijective',
        items: [
          { label: 'Injective (1-to-1)', content: 'Different inputs never share an output ($|A| \\le |B|$).' },
          { label: 'Surjective (Onto)', content: 'Every element of codomain $B$ is hit ($|A| \\ge |B|$).' },
          { label: 'Bijective', content: 'Both injective and surjective — invertible ($|A| = |B|$).' },
        ],
      },
    },
  },
  'csc203-t7': {
    nodeVisuals: {
      't7-characteristic': {
        kind: 'mermaid',
        title: 'Recursion tree branching in a second-order recurrence',
        code: 'graph TD\n  T4["T(n)"] --> T3["T(n-1)"]\n  T4 --> T2["T(n-2)"]\n  T3 --> T2b["T(n-2)"]\n  T3 --> T1["T(n-3)"]',
        caption: 'Each call splits into two smaller subproblems, explaining exponential growth unless memoized.',
      },
    },
    notesMedia: [
      {
        markdown: '```mermaid\ngraph TD\n  Tn["a_n"] --> Tn1["a_(n-1)"]\n  Tn --> Tn2["a_(n-2)"]\n  Tn1 --> Tn2b["a_(n-2)"]\n  Tn1 --> Tn3["a_(n-3)"]\n```',
      },
    ],
  },
  'csc203-t8': {
    foundationMedia: {
      src: '/media/csc203-graph-types.svg',
      alt: 'Undirected graph vertex degrees and acyclic tree comparison',
      caption: 'Graph structure depends on connections (edges), not where vertices are drawn.',
    },
    nodeVisuals: {
      't8-degree': {
        kind: 'diagram',
        title: 'Handshaking Lemma & Eulerian degrees',
        src: '/media/csc203-graph-types.svg',
        alt: 'Graph degree sum and tree edge rule',
        caption: 'Sum of degrees always equals twice the edge count; trees satisfy |E| = |V| - 1.',
      },
    },
    notesMedia: [
      {
        markdown: '![Undirected graph degrees and tree structure](/media/csc203-graph-types.svg "Left: Σ deg(v) = 2|E|. Right: Connected acyclic tree with |E| = |V| - 1.")',
      },
    ],
  },

  // CSC215
  'csc215-t2': {
    foundationMedia: {
      src: '/media/csc215-gate-symbols.svg',
      alt: 'Six standard logic gate symbols: AND, OR, NOT, NAND, NOR, XOR',
      caption: 'Bubbles on outputs mark logical inversion (NOT).',
    },
    nodeVisuals: {
      't2-pair': {
        kind: 'diagram',
        title: 'Standard Logic Gate Symbols',
        src: '/media/csc215-gate-symbols.svg',
        alt: 'AND, OR, NOT, NAND, NOR, and XOR logic gate symbols',
        caption: 'Notice the output inversion bubble on NAND and NOR.',
      },
    },
  },
  'csc215-t3': {
    foundationMedia: {
      src: '/media/csc215-kmap-grouping.svg',
      alt: '4-variable Karnaugh Map with Gray-code ordering and 4-cell and 2-cell loops',
      caption: 'Karnaugh maps arrange adjacent minterms side by side so cancelling variables pop out visually.',
    },
    nodeVisuals: {
      't3-grouping': {
        kind: 'diagram',
        title: 'Grouping powers of two in a 4-variable K-Map',
        src: '/media/csc215-kmap-grouping.svg',
        alt: '4-variable Karnaugh map showing quad and pair groupings',
        caption: 'Larger power-of-2 groups eliminate more variables: a 4-cell quad drops 2 variables.',
      },
    },
    notesMedia: [
      {
        markdown: '![4-variable Karnaugh Map grouping](/media/csc215-kmap-grouping.svg "Gray code ordering (00, 01, 11, 10) keeps adjacent cells differing by exactly one bit.")',
      },
    ],
  },
  'csc215-t4': {
    foundationMedia: {
      src: '/media/csc215-half-full-adder.svg',
      alt: 'Half adder and full adder combinational logic circuits',
      caption: 'Combinational circuits compute outputs solely from current inputs — no clock or memory.',
    },
    nodeVisuals: {
      't4-adders': {
        kind: 'diagram',
        title: 'Half Adder vs. Full Adder',
        src: '/media/csc215-half-full-adder.svg',
        alt: 'Half adder and full adder circuit diagrams',
        caption: 'A Full Adder adds Carry-in so multi-bit adders can chain together.',
      },
    },
    notesMedia: [
      {
        markdown: '![Half Adder and Full Adder circuits](/media/csc215-half-full-adder.svg "Half Adder handles two bits; Full Adder accepts Carry-in to chain ripple-carry addition.")',
      },
    ],
  },
  'csc215-t5': {
    foundationMedia: {
      src: '/media/csc215-flipflop-latch.svg',
      alt: 'Clocked D flip-flop symbol and rising-edge timing waveform',
      caption: 'Sequential circuits store state and change only on clock edges.',
    },
    nodeVisuals: {
      't5-dff': {
        kind: 'diagram',
        title: 'Positive-Edge D Flip-Flop & Timing',
        src: '/media/csc215-flipflop-latch.svg',
        alt: 'D flip-flop schematic and clock waveform',
        caption: 'Output Q samples D only at each rising clock edge (↑) and holds between edges.',
      },
    },
    notesMedia: [
      {
        markdown: '![D Flip-Flop symbol and rising-edge timing diagram](/media/csc215-flipflop-latch.svg "Q updates to match D exclusively on rising clock edges.")',
      },
    ],
  },
  'csc215-t6': {
    foundationMedia: {
      src: '/media/csc215-flipflop-latch.svg',
      alt: 'Flip-flop timing for registers and counters',
      caption: 'Registers chain flip-flops to hold multi-bit words and shift bits per clock pulse.',
    },
    notesMedia: [
      {
        markdown: '```mermaid\nflowchart LR\n  In["Serial In"] --> FF0["D Flip-Flop 0"]\n  FF0 -->|"Q0"| FF1["D Flip-Flop 1"]\n  FF1 -->|"Q1"| FF2["D Flip-Flop 2"]\n  FF2 -->|"Q2"| Out["Serial Out"]\n```',
      },
    ],
  },

  // COS201 Java
  'cos201-java-t2': {
    foundationMedia: {
      src: '/media/cos201-oop-encapsulation.svg',
      alt: 'Stack reference pointing to encapsulated heap object with private fields',
      caption: 'Objects live on the heap; encapsulation protects internal fields behind public methods.',
    },
    nodeVisuals: {
      't2-encapsulation': {
        kind: 'diagram',
        title: 'Stack Reference & Encapsulated Heap Object',
        src: '/media/cos201-oop-encapsulation.svg',
        alt: 'Java stack reference and heap object capsule',
        caption: 'External code uses public getters/setters instead of mutating private fields directly.',
      },
    },
    notesMedia: [
      {
        markdown: '![Java encapsulation and stack-to-heap memory](/media/cos201-oop-encapsulation.svg "A reference variable on the stack points to an object on the heap whose private state is guarded by public methods.")',
      },
    ],
  },
  'cos201-java-t3': {
    nodeVisuals: {
      't3-inheritance': {
        kind: 'mermaid',
        title: 'Polymorphic Class Hierarchy',
        code: 'classDiagram\n  class Shape {\n    +double area()\n  }\n  class Circle {\n    -double r\n    +double area()\n  }\n  class Rectangle {\n    -double w, h\n    +double area()\n  }\n  Shape <|-- Circle\n  Shape <|-- Rectangle',
        caption: 'Circle and Rectangle inherit the contract from Shape and override area() with specific behavior.',
      },
    },
    notesMedia: [
      {
        markdown: '```mermaid\nclassDiagram\n  class Shape {\n    +double area()\n  }\n  class Circle {\n    +double area()\n  }\n  class Rectangle {\n    +double area()\n  }\n  Shape <|-- Circle\n  Shape <|-- Rectangle\n```',
      },
    ],
  },
  'cos201-java-t13': {
    foundationMedia: {
      src: '/media/cos201-recursion-stack.svg',
      alt: 'Call stack frames winding down to base case and unwinding',
      caption: 'Every recursive call pushes a fresh stack frame until the base case returns.',
    },
    nodeVisuals: {
      't13-unwind': {
        kind: 'diagram',
        title: 'Tracing the Recursion Call Stack',
        src: '/media/cos201-recursion-stack.svg',
        alt: 'Recursion call stack for factorial(3)',
        caption: 'Frames pause while waiting for smaller calls, then multiply results on the way back up.',
      },
    },
  },
  'cos201-java-t14': {
    foundationMedia: {
      src: '/media/cos201-array-memory.svg',
      alt: '1D and 2D array indexed memory boxes',
      caption: 'Arrays store elements in contiguous indexed slots starting at index 0.',
    },
    nodeVisuals: {
      't14-declare': {
        kind: 'diagram',
        title: 'Zero-Based Contiguous Array Indexing',
        src: '/media/cos201-array-memory.svg',
        alt: '1D and 2D array memory diagram',
        caption: 'Valid indices run from 0 to array.length - 1.',
      },
    },
    notesMedia: [
      {
        markdown: '![1D and 2D array memory layout](/media/cos201-array-memory.svg "Arrays start at index 0 and end at length - 1; 2D arrays index by [row][col].")',
      },
    ],
  },
  'cos201-java-t15': {
    foundationMedia: {
      src: '/media/cos201-array-memory.svg',
      alt: '2D array row and column grid',
      caption: 'Two-dimensional arrays organize data into rows and columns: grid[row][col].',
    },
    notesMedia: [
      {
        markdown: '![2D array grid indexing](/media/cos201-array-memory.svg "First index selects the row; second index selects the column.")',
      },
    ],
  },

  // Software Engineering (COS201-SE / CSC201-SE)
  'cos201-se-t2': {
    foundationMedia: {
      src: '/media/csc201-sdlc-models.svg',
      alt: 'Waterfall vs Agile iterative process models',
      caption: 'Process models trade upfront predictability against fast iterative feedback.',
    },
    nodeVisuals: {
      't2-waterfall': {
        kind: 'diagram',
        title: 'Waterfall vs. Iterative Feedback Loops',
        src: '/media/csc201-sdlc-models.svg',
        alt: 'Waterfall sequential phases vs Agile iterative loop',
        caption: 'Waterfall completes one phase before starting the next; Agile iterates in short increments.',
      },
    },
    notesMedia: [
      {
        markdown: '![Software process models and UML arrows](/media/csc201-sdlc-models.svg "Comparing linear Waterfall phases against iterative Agile feedback cycles.")',
      },
    ],
  },
  'cos201-se-t3': {
    foundationMedia: {
      src: '/media/csc201-sdlc-models.svg',
      alt: 'UML inheritance, composition, and aggregation relationships',
      caption: 'UML diagrams make ownership, inheritance, and dependencies explicit before coding.',
    },
    nodeVisuals: {
      't3-whole-part': {
        kind: 'diagram',
        title: 'UML Inheritance, Composition & Aggregation',
        src: '/media/csc201-sdlc-models.svg',
        alt: 'UML class arrow notation',
        caption: 'Filled diamond = strong Composition; hollow diamond = shared Aggregation.',
      },
    },
  },
}

function clone(obj) {
  return JSON.parse(JSON.stringify(obj))
}

function applyFlowEnrichments(topicId, flow, courseCode) {
  if (!flow || !Array.isArray(flow.nodes)) return flow

  const nextFlow = clone(flow)
  const patch = MTH201_FLOW_PATCHES[topicId]
  const visuals = TOPIC_VISUALS[topicId] || {}
  const fallback = COURSE_FALLBACK_VISUALS[courseCode] || COURSE_FALLBACK_VISUALS.CSC203

  if (nextFlow.foundation) {
    nextFlow.foundation.media = visuals.foundationMedia || {
      src: fallback.image,
      alt: fallback.alt,
      caption: fallback.caption,
    }
  }

  if (patch) {
    const existingIds = new Set(nextFlow.nodes.map((n) => n.id))
    nextFlow.nodes = nextFlow.nodes.map((node) => {
      const np = patch.nodePatches?.[node.id]
      if (!np) return node

      const mergedOutcomes = { ...(node.outcomes || {}) }
      if (np.outcomes) {
        Object.entries(np.outcomes).forEach(([choiceId, outcomePatch]) => {
          if (mergedOutcomes[choiceId]) {
            mergedOutcomes[choiceId] = {
              ...mergedOutcomes[choiceId],
              ...outcomePatch,
            }
          }
        })
      }

      return {
        ...node,
        hint: node.hint || np.hint,
        visual: node.visual || np.visual,
        outcomes: mergedOutcomes,
        choiceExplanations:
          node.choiceExplanations && Object.keys(node.choiceExplanations).length > 0
            ? node.choiceExplanations
            : np.choiceExplanations,
      }
    })

    if (Array.isArray(patch.extraNodes)) {
      patch.extraNodes.forEach((extra) => {
        if (!existingIds.has(extra.id)) {
          nextFlow.nodes.push(clone(extra))
          existingIds.add(extra.id)
        }
      })
    }
  }

  if (visuals.nodeVisuals) {
    nextFlow.nodes = nextFlow.nodes.map((node) => {
      const v = visuals.nodeVisuals[node.id]
      if (v && !node.visual) {
        return { ...node, visual: v }
      }
      return node
    })
  }

  return nextFlow
}

function applyNotesEnrichments(topicId, notes) {
  if (!notes) return notes
  const visuals = TOPIC_VISUALS[topicId]
  if (!visuals?.notesMedia?.length) return notes

  // Skip if notes already embed an image or mermaid block
  if (/!\[.*?\]\(.*?\)|```mermaid/i.test(notes)) return notes

  const additions = visuals.notesMedia.map((m) => m.markdown).join('\n\n')
  const lines = notes.split('\n')
  // Insert right after the first section heading/paragraph so the visual anchors the intro
  const firstRuleIdx = lines.findIndex((l, idx) => idx > 2 && /^---\s*$|^##\s+/.test(l))
  if (firstRuleIdx > 0) {
    lines.splice(firstRuleIdx, 0, '', additions, '')
    return lines.join('\n')
  }
  return `${notes}\n\n${additions}`
}

function inferCourseCode(topicId = '') {
  const id = String(topicId).toLowerCase()
  if (id.startsWith('mth201')) return 'MTH201'
  if (id.startsWith('csc203')) return 'CSC203'
  if (id.startsWith('csc215')) return 'CSC215'
  if (id.startsWith('cos201-se') || id.startsWith('csc201')) return 'CSC201'
  if (id.startsWith('cos201')) return 'COS201'
  return ''
}

export function enrichNormalizedTopic(topic) {
  if (!topic) return topic
  const topicId = topic.topic_id || topic.id
  const courseCode = topic.course_code || topic.course?.code || inferCourseCode(topicId)
  const guide = topic.learning_guide && typeof topic.learning_guide === 'object'
    ? { ...topic.learning_guide }
    : {}

  if (guide.sessionFlow) {
    guide.sessionFlow = applyFlowEnrichments(topicId, guide.sessionFlow, courseCode)
  }

  return {
    ...topic,
    notes: applyNotesEnrichments(topicId, topic.notes),
    learning_guide: guide,
  }
}
