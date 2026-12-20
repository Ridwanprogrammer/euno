/**
 * Adaptive re-explanation branches, choice explanations, remediation prompts,
 * and optional hints for MTH201 topics t2–t9 (preserving all existing node IDs).
 */

export const MTH201_FLOW_PATCHES = {
  'mth201-t2': {
    nodePatches: {
      't2-change': {
        hint: 'Compare "rate of change right at $a$" with "total accumulated up to $a$".',
        visual: {
          kind: 'comparison',
          title: 'Secant slope vs. Tangent slope',
          items: [
            { label: 'Average rate', content: '$\\frac{f(a+h)-f(a)}{h}$ over step $h$' },
            { label: 'Instant rate', content: '$\\lim_{h\\to 0}\\frac{f(a+h)-f(a)}{h} = f\'(a)$' },
            { label: 'Output value', content: '$f(a)$ — height, not slope' },
          ],
        },
        outcomes: {
          'instant-rate': {},
          'total-change': {
            remediation: 'Total accumulated change is measured by an integral, not a derivative. A derivative zooms in on a single point $a$ to measure the instantaneous slope.',
            reexplainNodeId: 't2-change-reexplain',
          },
          'function-value': {
            remediation: 'Notice $f(a)$ tells you the height at $a$, while $f\'(a)$ tells you how steeply $f$ is rising or falling there.',
            reexplainNodeId: 't2-change-reexplain',
          },
        },
        choiceExplanations: {
          'instant-rate': 'Correct: $f\'(a)$ is the limit of average rates $\\frac{f(a+h)-f(a)}{h}$ as $h\\to 0$, giving the instantaneous rate of change.',
          'total-change': 'Not quite: total accumulated change is an integral $\\int_0^a f\'(t)\\,dt$, not the derivative.',
          'function-value': 'Not quite: $f(a)$ is the function’s value (height) at $a$, whereas $f\'(a)$ is its slope.',
        },
      },
      't2-accumulation': {
        hint: 'Displacement tracks direction ($+$ and $-$); distance adds absolute speeds $|v(t)|$.',
        outcomes: {
          displacement: {},
          speed: {
            remediation: 'When $v(t) < 0$, the particle moves backward, so $\\int_a^b v(t)\\,dt$ subtracts that segment. Total distance needs $\\int_a^b |v(t)|\\,dt$.',
            reexplainNodeId: 't2-accumulation-reexplain',
          },
          'final-velocity': {
            remediation: 'Integrating velocity accumulates position change over $[a,b]$, rather than reading a single velocity value at $b$.',
            reexplainNodeId: 't2-accumulation-reexplain',
          },
        },
        choiceExplanations: {
          displacement: 'Correct: signed area under $v(t)$ equals net change in position (displacement).',
          speed: 'Not quite: total distance requires integrating $|v(t)|$; signed velocity cancels forward and backward motion.',
          'final-velocity': 'Not quite: $v(b)$ is the velocity at time $b$, not the accumulated integral $\\int_a^b v(t)\\,dt$.',
        },
      },
      't2-rules': {
        hint: 'Differentiate the outer cube $u^3 \\to 3u^2$, then multiply by $(x^2+1)\'$.',
        outcomes: {
          'chain-complete': {},
          'chain-missing-inner': {
            remediation: 'You differentiated the outer power $u^3 \\to 3u^2$, but forgot to multiply by the inner derivative $\\frac{d}{dx}(x^2+1)=2x$.',
            reexplainNodeId: 't2-rules-reexplain',
          },
          'power-wrong': {
            remediation: 'The power rule brings the exponent $3$ in front and lowers the exponent by $1$, and the chain rule multiplies by the inner derivative $2x$.',
            reexplainNodeId: 't2-rules-reexplain',
          },
        },
        choiceExplanations: {
          'chain-complete': 'Correct: outer derivative $3(x^2+1)^2$ times inner derivative $2x$.',
          'chain-missing-inner': 'Not quite: this drops the chain-rule factor $\\frac{d}{dx}(x^2+1)=2x$.',
          'power-wrong': 'Not quite: it drops both the factor $3$ from the power rule and the inner derivative $2x$.',
        },
      },
      't2-ftc': {
        hint: 'Find $F(x)$ such that $F\'(x) = 2x$, then compute $F(1) - F(0)$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: 'An antiderivative of $2x$ is $F(x)=x^2$. Evaluate $F(1)-F(0)=1^2-0^2=1$.',
            reexplainNodeId: 't2-ftc-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $F(x)=x^2$ has $F\'(x)=2x$, so $\\int_0^1 2x\\,dx = 1^2 - 0^2 = 1$.',
          incorrect: 'Not quite: find an antiderivative $F(x)=x^2$, then subtract $F(1)-F(0)=1-0=1$.',
        },
      },
      't2-methods': {
        hint: 'Pick $u$ so that its derivative $du$ matches the remaining $2x\\,dx$ factor.',
        outcomes: {
          'u-square': {},
          'u-cos': {
            remediation: 'If $u=\\cos(x^2)$, then $du=-2x\\sin(x^2)\\,dx$, which introduces a $\\sin(x^2)$ that is not in the integral.',
            reexplainNodeId: 't2-methods-reexplain',
          },
          'no-inside': {
            remediation: 'Because $x$ is the integration variable, $\\cos(x^2)$ varies with $x$ and cannot be pulled outside the integral.',
            reexplainNodeId: 't2-methods-reexplain',
          },
        },
        choiceExplanations: {
          'u-square': 'Correct: setting $u=x^2$ gives $du=2x\\,dx$, turning the integral into $\\int \\cos(u)\\,du$.',
          'u-cos': 'Not quite: differentiating $\\cos(x^2)$ creates $-2x\\sin(x^2)\\,dx$, complicating the integral.',
          'no-inside': 'Not quite: $\\cos(x^2)$ depends on $x$, so it cannot be treated as a constant.',
        },
      },
    },
    extraNodes: [
      {
        id: 't2-change-reexplain',
        kind: 'reexplain',
        conceptId: 'derivative-as-rate',
        title: 'Breaking it down: slope at a point vs. value or area',
        explanation: 'Keep the three quantities separate: $f(a)$ is **where** the curve is, $f\'(a)$ is **how fast** it is rising right at $a$, and an integral adds up change over an interval.',
        sections: [{ kind: 'concept', title: 'Zooming in', content: 'As $h\\to 0$, the secant slope $\\frac{f(a+h)-f(a)}{h}$ settles to the tangent slope $f\'(a)$.' }],
        example: 'For $f(x)=x^2$ at $x=3$: height is $f(3)=9$, while instantaneous rate is $f\'(3)=6$.',
        question: {
          prompt: 'If $f(2)=5$ and $f\'(2)=-3$, what is happening to $f$ right at $x=2$?',
          choices: [
            { id: 'decreasing', text: 'The output is at $5$ and decreasing at rate $3$ per unit of $x$.' },
            { id: 'value-neg', text: 'The function value itself is $-3$.' },
          ],
        },
        outcomes: {
          decreasing: { feedback: 'Right: $f(2)=5$ gives position and $f\'(2)=-3$ gives the instantaneous rate.', conceptStatus: 'understood', nextNodeId: 't2-accumulation' },
          'value-neg': { feedback: 'Careful: $-3$ is $f\'(2)$ (the slope), not $f(2)$.', conceptStatus: 'needs_review', misconceptionId: 'derivative-confused-with-value', nextNodeId: 't2-accumulation' },
        },
        choiceExplanations: {
          decreasing: 'Correct: $f(2)=5$ is the height and $f\'(2)=-3$ means the curve slopes downward at rate $3$.',
          'value-neg': 'Not quite: $f\'(2)=-3$ measures rate of change, while $f(2)=5$ is the value.',
        },
      },
      {
        id: 't2-accumulation-reexplain',
        kind: 'reexplain',
        conceptId: 'integral-as-accumulation',
        title: 'Breaking it down: signed displacement cancels forward & backward',
        explanation: 'Think of walking $5\\text{ m}$ east ($v>0$) and then $5\\text{ m}$ west ($v<0$). Your total distance walked is $10\\text{ m}$, but your net displacement is $0\\text{ m}$.',
        sections: [{ kind: 'concept', title: 'Signed vs. absolute area', content: '$\\int_a^b v(t)\\,dt$ adds signed areas; $\\int_a^b |v(t)|\\,dt$ folds negative parts upward to measure total distance.' }],
        example: 'If $v(t)=2$ for $0\\le t\\le 1$ and $v(t)=-2$ for $1<t\\le 2$, then $\\int_0^2 v(t)\\,dt = 2 - 2 = 0$.',
        question: {
          prompt: 'A runner moves $+4\\text{ m}$ forward then $-1\\text{ m}$ backward. What does $\\int v(t)\\,dt$ report?',
          choices: [
            { id: 'net-three', text: '$3\\text{ m}$ (net displacement)' },
            { id: 'five', text: '$5\\text{ m}$ (total distance)' },
          ],
        },
        outcomes: {
          'net-three': { feedback: 'Exactly: $4 + (-1) = 3\\text{ m}$ net displacement.', conceptStatus: 'understood', nextNodeId: 't2-rules' },
          five: { feedback: 'Careful: $5\\text{ m}$ is $|4|+|-1|$ (total distance). Without absolute value bars, the integral records $+3\\text{ m}$.', conceptStatus: 'needs_review', misconceptionId: 'signed-area-vs-distance', nextNodeId: 't2-rules' },
        },
        choiceExplanations: {
          'net-three': 'Correct: signed accumulation gives $+4 - 1 = 3\\text{ m}$.',
          five: 'Not quite: $5\\text{ m}$ requires $\\int |v(t)|\\,dt$.',
        },
      },
      {
        id: 't2-rules-reexplain',
        kind: 'reexplain',
        conceptId: 'differentiation-rules',
        title: 'Breaking it down: peel the outer layer, then differentiate inside',
        explanation: 'In $(x^2+1)^3$, the outer wrapper is $(\\square)^3$ and the inner box is $\\square = x^2+1$. Differentiate the wrapper leaving $\\square$ untouched, then multiply by $\\square\'$.',
        sections: [{ kind: 'concept', title: 'Two-step chain pattern', content: '$\\frac{d}{dx}[g(u)] = g\'(u)\\cdot u\'$. Here $g(u)=u^3\\Rightarrow 3u^2$, and $u=x^2+1\\Rightarrow u\'=2x$.' }],
        example: 'For $(5x-2)^4$: outer gives $4(5x-2)^3$, inner gives $5$, product is $20(5x-2)^3$.',
        question: {
          prompt: 'Using the chain rule on $(3x+1)^2$, what is the derivative?',
          choices: [
            { id: 'six', text: '$2(3x+1)\\cdot 3 = 6(3x+1)$' },
            { id: 'two', text: '$2(3x+1)$' },
          ],
        },
        outcomes: {
          six: { feedback: 'Spot on: outer $2(3x+1)$ times inner $3$.', conceptStatus: 'understood', nextNodeId: 't2-ftc' },
          two: { feedback: 'Watch that inner derivative: $(3x+1)\'=3$ still needs to multiply $2(3x+1)$.', conceptStatus: 'needs_review', misconceptionId: 'chain-rule-omits-inner', nextNodeId: 't2-ftc' },
        },
        choiceExplanations: {
          six: 'Correct: outer derivative $2(3x+1)$ multiplied by inner derivative $3$.',
          two: 'Not quite: forgetting the inner derivative leaves out the factor of $3$.',
        },
      },
      {
        id: 't2-ftc-reexplain',
        kind: 'reexplain',
        conceptId: 'fundamental-theorem-calculus',
        title: 'Breaking it down: antiderivative then top minus bottom',
        explanation: 'The Fundamental Theorem says $\\int_a^b f(x)\\,dx = F(b)-F(a)$, where $F\'(x)=f(x)$. First reverse the power rule, then plug in the upper and lower limits.',
        sections: [{ kind: 'concept', title: 'Check by differentiating', content: 'Since $\\frac{d}{dx}(x^2)=2x$, $F(x)=x^2$ is an antiderivative of $2x$.' }],
        example: '$\\int_1^2 2x\\,dx = [x^2]_1^2 = 2^2 - 1^2 = 4 - 1 = 3$.',
        question: {
          prompt: 'Evaluate $\\int_0^3 2x\\,dx = [x^2]_0^3$.',
          answerType: 'numeric',
          numericAnswer: '9',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Right: $3^2 - 0^2 = 9$.', conceptStatus: 'understood', nextNodeId: 't2-methods' },
          incorrect: { feedback: 'Plug upper and lower bounds into $F(x)=x^2$: $3^2 - 0^2 = 9$.', conceptStatus: 'needs_review', misconceptionId: 'ftc-bounds-error', nextNodeId: 't2-methods' },
        },
        choiceExplanations: {
          correct: 'Correct: $F(3)-F(0) = 9 - 0 = 9$.',
          incorrect: 'Not quite: evaluate $x^2$ at $3$ and subtract $x^2$ at $0$ to get $9$.',
        },
      },
      {
        id: 't2-methods-reexplain',
        kind: 'reexplain',
        conceptId: 'integration-methods',
        title: 'Breaking it down: spot the inside function and its derivative',
        explanation: 'In $u$-substitution, look for an expression $u$ tucked inside another function whose derivative $du$ is already sitting outside waiting to be absorbed.',
        sections: [{ kind: 'concept', title: 'Matching $u$ and $du$', content: 'In $2x\\cos(x^2)\\,dx$, $x^2$ sits inside $\\cos(\\cdot)$ and its derivative $2x\\,dx$ sits right next to it.' }],
        example: '$\\int 2x\\cos(x^2)\\,dx = \\int \\cos(u)\\,du = \\sin(u)+C = \\sin(x^2)+C$.',
        question: {
          prompt: 'For $\\int 3x^2 e^{x^3}\\,dx$, which choice of $u$ absorbs $3x^2\\,dx$?',
          choices: [
            { id: 'u-cube', text: '$u = x^3$, because $du = 3x^2\\,dx$' },
            { id: 'u-exp', text: '$u = e^{x^3}$ with no derivative factor' },
          ],
        },
        outcomes: {
          'u-cube': { feedback: 'Exactly: $u=x^3$ turns the whole integral into $\\int e^u\\,du$.', conceptStatus: 'understood', nextNodeId: null },
          'u-exp': { feedback: 'Careful: choosing $u=e^{x^3}$ gives $du=3x^2e^{x^3}\\,dx$, which leaves no $e^{x^3}$ left unless you substitute carefully. $u=x^3$ is direct.', conceptStatus: 'needs_review', misconceptionId: 'substitution-choice-error', nextNodeId: null },
        },
        choiceExplanations: {
          'u-cube': 'Correct: $x^3$ is the inner exponent and $3x^2\\,dx$ is its exact derivative.',
          'u-exp': 'Not quite: match $u$ to the inner expression $x^3$ whose derivative $3x^2$ appears outside.',
        },
      },
    ],
  },

  'mth201-t3': {
    nodePatches: {
      't3-average-instant': {
        hint: 'Think of a car trip averaging 60 km/h: at some moment the speedometer had to read 60.',
        outcomes: {
          'matching-slope': {},
          'constant-slope': {
            remediation: 'MVT does not force the slope to be constant everywhere — it guarantees at least one point $c\\in(a,b)$ where the tangent matches the average slope.',
            reexplainNodeId: 't3-average-instant-reexplain',
          },
          'endpoint-slope': {
            remediation: 'MVT compares an interior tangent slope $f\'(c)$ with the secant slope $\\frac{f(b)-f(a)}{b-a}$, not $f\'(a)$ with $f\'(b)$.',
            reexplainNodeId: 't3-average-instant-reexplain',
          },
        },
        choiceExplanations: {
          'matching-slope': 'Correct: $f\'(c)=\\frac{f(b)-f(a)}{b-a}$ for at least one $c\\in(a,b)$.',
          'constant-slope': 'Not quite: curves can bend; MVT guarantees at least one matching tangent slope, not constant slope.',
          'endpoint-slope': 'Not quite: MVT says nothing about $f\'(a)$ equalling $f\'(b)$.',
        },
      },
      't3-hypotheses': {
        hint: 'Check what happens to $1/x$ at $x=0$, which lies inside $[-1, 1]$.',
        outcomes: {
          discontinuity: {},
          'different-endpoints': {
            remediation: 'MVT works even when $f(a)\\neq f(b)$ (that restriction belongs only to Rolle’s Theorem). The real blocker here is the blow-up at $x=0$.',
            reexplainNodeId: 't3-hypotheses-reexplain',
          },
          'nonzero-function': {
            remediation: 'A function never needs to cross zero to satisfy MVT; it only needs continuity on $[a,b]$ and differentiability on $(a,b)$.',
            reexplainNodeId: 't3-hypotheses-reexplain',
          },
        },
        choiceExplanations: {
          discontinuity: 'Correct: $1/x$ is undefined (discontinuous) at $0\\in[-1,1]$, violating continuity on $[a,b]$.',
          'different-endpoints': 'Not quite: unequal endpoints are fine for MVT; Rolle’s theorem is the special case with $f(a)=f(b)$.',
          'nonzero-function': 'Not quite: zeros of $f$ are not required by MVT.',
        },
      },
      't3-proof': {
        hint: 'Rolle’s Theorem needs equal values at both ends; subtracting the secant forces $h(a)=h(b)=0$.',
        outcomes: {
          'equal-endpoints': {},
          'make-linear': {
            remediation: 'The difference $h(x)=f(x)-L(x)$ measures vertical gap from the secant line; it is still curved, just pinned to $0$ at $a$ and $b$.',
            reexplainNodeId: 't3-proof-reexplain',
          },
          'remove-continuity': {
            remediation: 'Rolle’s Theorem still requires continuity on $[a,b]$ and differentiability on $(a,b)$.',
            reexplainNodeId: 't3-proof-reexplain',
          },
        },
        choiceExplanations: {
          'equal-endpoints': 'Correct: subtracting the secant gives $h(a)=h(b)=0$, letting Rolle’s theorem produce $h\'(c)=0$.',
          'make-linear': 'Not quite: $f(x)-L(x)$ stays curved unless $f$ itself was already linear.',
          'remove-continuity': 'Not quite: continuity and differentiability are still essential.',
        },
      },
      't3-applications': {
        hint: 'By MVT, $|f(4)-f(1)| = |f\'(c)|\\cdot |4-1|$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: 'By MVT, $f(4)-f(1)=f\'(c)(4-1)=3f\'(c)$. Since $|f\'(c)|\\le 3$, $|f(4)-f(1)|\\le 3\\cdot 3 = 9$.',
            reexplainNodeId: 't3-applications-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $|f(4)-f(1)| = |f\'(c)|\\cdot(4-1) \\le 3\\cdot 3 = 9$.',
          incorrect: 'Not quite: multiply the slope bound $3$ by the interval width $4-1=3$ to get $9$.',
        },
      },
    },
    extraNodes: [
      {
        id: 't3-average-instant-reexplain',
        kind: 'reexplain',
        conceptId: 'mvt-average-slope',
        title: 'Breaking it down: parallel secant and tangent',
        explanation: 'Draw the straight line connecting $(a,f(a))$ and $(b,f(b))$. Slide that line parallel to itself until it just kisses the curve — that point of contact is $c$, where $f\'(c)$ equals the secant slope.',
        sections: [{ kind: 'concept', title: 'Speedometer analogy', content: 'If your average speed over 2 hours is $60\\text{ km/h}$, your instantaneous speed had to hit $60\\text{ km/h}$ at least once.' }],
        example: 'For $f(x)=x^2$ on $[0,2]$, average slope is $(4-0)/2=2$, and $f\'(1)=2$ at $c=1$.',
        question: {
          prompt: 'If a car travels $120\\text{ km}$ in $2\\text{ hours}$, what does MVT guarantee?',
          choices: [
            { id: 'hit-60', text: 'At some instant during the trip, the speed was exactly $60\\text{ km/h}$.' },
            { id: 'always-60', text: 'The car stayed at $60\\text{ km/h}$ for the entire trip.' },
          ],
        },
        outcomes: {
          'hit-60': { feedback: 'Right: at least one instant matches the average speed of $60\\text{ km/h}$.', conceptStatus: 'understood', nextNodeId: 't3-hypotheses' },
          'always-60': { feedback: 'Careful: the car could speed up and slow down; MVT only guarantees at least one matching instant.', conceptStatus: 'needs_review', misconceptionId: 'mvt-constant-slope', nextNodeId: 't3-hypotheses' },
        },
        choiceExplanations: {
          'hit-60': 'Correct: instantaneous rate equals average rate at least once.',
          'always-60': 'Not quite: average rate does not require constant speed.',
        },
      },
      {
        id: 't3-hypotheses-reexplain',
        kind: 'reexplain',
        conceptId: 'mvt-hypotheses',
        title: 'Breaking it down: both hypotheses check the whole interval',
        explanation: 'MVT needs two clean guarantees: **no breaks** on the closed interval $[a,b]$ (continuity), and **no corners/vertical tangents** inside $(a,b)$ (differentiability).',
        sections: [{ kind: 'concept', title: 'Watch hidden breaks', content: '$f(x)=1/x$ breaks at $x=0$, and $f(x)=|x|$ has a sharp corner at $x=0$. Both block MVT on $[-1,1]$.' }],
        example: 'For $f(x)=1/x$ on $[-1,1]$, $f(-1)=-1$ and $f(1)=1$ give secant slope $+1$, yet $f\'(x)=-1/x^2<0$ is never $+1$!',
        question: {
          prompt: 'Can MVT be applied to $f(x)=|x|$ on $[-1,1]$?',
          choices: [
            { id: 'no-corner', text: 'No — $f$ is not differentiable at the corner $x=0\\in(-1,1)$.' },
            { id: 'yes-cont', text: 'Yes — because $|x|$ is continuous everywhere.' },
          ],
        },
        outcomes: {
          'no-corner': { feedback: 'Exactly: continuity alone is not enough; differentiability on $(a,b)$ is also required.', conceptStatus: 'understood', nextNodeId: 't3-proof' },
          'yes-cont': { feedback: 'Careful: $|x|$ is continuous, but its sharp corner at $0$ breaks differentiability on $(-1,1)$.', conceptStatus: 'needs_review', misconceptionId: 'ignores-differentiability', nextNodeId: 't3-proof' },
        },
        choiceExplanations: {
          'no-corner': 'Correct: a corner inside $(a,b)$ violates differentiability.',
          'yes-cont': 'Not quite: MVT requires both continuity on $[a,b]$ and differentiability on $(a,b)$.',
        },
      },
      {
        id: 't3-proof-reexplain',
        kind: 'reexplain',
        conceptId: 'mvt-rolle-proof',
        title: 'Breaking it down: tilt the curve flat for Rolle’s Theorem',
        explanation: 'Rolle’s Theorem only works when $h(a)=h(b)$. Subtracting the straight secant line $L(x)$ from $f(x)$ measures the vertical offset $h(x)=f(x)-L(x)$, which is $0$ at both $a$ and $b$.',
        sections: [{ kind: 'concept', title: 'Why $h\'(c)=0$ solves MVT', content: 'When $h\'(c)=0$, $f\'(c) - L\'(c) = 0$, so $f\'(c) = L\'(c) = \\frac{f(b)-f(a)}{b-a}$.' }],
        example: 'At the endpoints, $L(a)=f(a)\\Rightarrow h(a)=0$ and $L(b)=f(b)\\Rightarrow h(b)=0$.',
        question: {
          prompt: 'If $h(x)=f(x)-L(x)$ satisfies $h(a)=h(b)=0$, what does Rolle’s Theorem give?',
          choices: [
            { id: 'hc-zero', text: 'Some $c\\in(a,b)$ where $h\'(c)=0$, meaning $f\'(c)=L\'(c)$.' },
            { id: 'h-always-zero', text: '$h(x)=0$ for every $x$ in $[a,b]$.' },
          ],
        },
        outcomes: {
          'hc-zero': { feedback: 'Yes! That immediately gives $f\'(c)=\\frac{f(b)-f(a)}{b-a}$.', conceptStatus: 'understood', nextNodeId: 't3-applications' },
          'h-always-zero': { feedback: 'No, $h$ only has to be zero at the endpoints $a$ and $b$; Rolle’s theorem gives a horizontal tangent at some interior point $c$.', conceptStatus: 'needs_review', misconceptionId: 'rolle-proof-confusion', nextNodeId: 't3-applications' },
        },
        choiceExplanations: {
          'hc-zero': 'Correct: $h\'(c)=0$ equates $f\'(c)$ with the secant slope $L\'(c)$.',
          'h-always-zero': 'Not quite: $f$ does not have to coincide with its secant line everywhere.',
        },
      },
      {
        id: 't3-applications-reexplain',
        kind: 'reexplain',
        conceptId: 'mvt-applications',
        title: 'Breaking it down: bound total change from max slope',
        explanation: 'Rewrite MVT as $f(b)-f(a)=f\'(c)(b-a)$. If you know $|f\'(x)|\\le M$ everywhere on $(a,b)$, then the output cannot change by more than $M\\cdot(b-a)$.',
        sections: [{ kind: 'concept', title: 'Plug in the numbers', content: 'Interval width is $4-1=3$, and max slope is $3$, so $|f(4)-f(1)|\\le 3\\times 3$.' }],
        example: 'If $|f\'(x)|\\le 5$ on $[2,6]$, then $|f(6)-f(2)|\\le 5\\times(6-2)=20$.',
        question: {
          prompt: 'If $|f\'(x)|\\le 2$ on $[0,5]$, what is the largest possible value of $|f(5)-f(0)|$?',
          answerType: 'numeric',
          numericAnswer: '10',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Right: $2\\times(5-0)=10$.', conceptStatus: 'understood', nextNodeId: null },
          incorrect: { feedback: 'Multiply max slope $2$ by interval width $5-0=5$ to get $10$.', conceptStatus: 'needs_review', misconceptionId: 'mvt-bound-error', nextNodeId: null },
        },
        choiceExplanations: {
          correct: 'Correct: max rate $2$ times width $5$ equals $10$.',
          incorrect: 'Not quite: use $|f(b)-f(a)|\\le M(b-a) = 2\\times 5 = 10$.',
        },
      },
    ],
  },

  'mth201-t4': {
    nodePatches: {
      't4-local-model': {
        hint: 'Evaluate $P_n(x)=c_0+c_1(x-a)+c_2(x-a)^2+\\dots$ right at $x=a$.',
        outcomes: {
          'match-value': {},
          'make-zero': {
            remediation: 'At $x=a$, every $(x-a)^k$ term vanishes for $k\\ge 1$, leaving $P_n(a)=c_0$. To match the function at $a$, we set $c_0=f(a)$.',
            reexplainNodeId: 't4-local-model-reexplain',
          },
          'factorial-rule': {
            remediation: 'Factorials appear because of repeated differentiation ($0!=1$), and the purpose of $c_0=f(a)$ is matching the height of $f$ at $a$.',
            reexplainNodeId: 't4-local-model-reexplain',
          },
        },
        choiceExplanations: {
          'match-value': 'Correct: plugging in $x=a$ kills all $(x-a)^k$ terms, so $c_0=f(a)$ pins the polynomial to $f(a)$.',
          'make-zero': 'Not quite: $f(a)$ does not need to be zero.',
          'factorial-rule': 'Not quite: the reason is matching $P_n(a)=f(a)$.',
        },
      },
      't4-coefficients': {
        hint: 'Differentiate $c_2(x-a)^2$ twice and notice the factor of $2$ that drops down.',
        outcomes: {
          'second-derivative': {},
          'square-distance': {
            remediation: 'The $2!$ is not from geometry of distance — it comes directly from differentiating $(x-a)^2$ twice: $2\\cdot 1\\cdot c_2$.',
            reexplainNodeId: 't4-coefficients-reexplain',
          },
          'second-power': {
            remediation: 'Look at the $n$-th derivative of $(x-a)^n$: differentiating $n$ times brings down $n(n-1)\\cdots 1 = n!$, not just $n$.',
            reexplainNodeId: 't4-coefficients-reexplain',
          },
        },
        choiceExplanations: {
          'second-derivative': 'Correct: differentiating $c_2(x-a)^2$ twice yields $2!\\,c_2$, so setting it equal to $f\'\'(a)$ gives $c_2=f\'\'(a)/2!$.',
          'square-distance': 'Not quite: $2!$ cancels the factor produced by two derivatives.',
          'second-power': 'Not quite: the $k$-th term uses $f^{(k)}(a)/k!$, not $f(a)/k$.',
        },
      },
      't4-polynomial': {
        hint: 'Substitute $x=0.1$: $1 + 0.1 + (0.1)^2/2$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: 'Compute each term carefully: $(0.1)^2 = 0.01$, divided by $2$ is $0.005$, so $1 + 0.1 + 0.005 = 1.105$.',
            reexplainNodeId: 't4-polynomial-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $1 + 0.1 + 0.01/2 = 1.105$.',
          incorrect: 'Not quite: $(0.1)^2/2 = 0.005$, giving $1 + 0.1 + 0.005 = 1.105$.',
        },
      },
      't4-error': {
        hint: 'Think of "remainder" as what is left over after subtracting the polynomial $P_n(x)$ from $f(x)$.',
        outcomes: {
          difference: {},
          'next-term-exact': {
            remediation: 'The Lagrange remainder looks like the next term, EXCEPT the derivative is evaluated at an unknown $c$ between $a$ and $x$, not at $a$.',
            reexplainNodeId: 't4-error-reexplain',
          },
          'polynomial-degree': {
            remediation: '$n$ is the degree of $P_n(x)$; $R_n(x)$ is the approximation error $f(x)-P_n(x)$.',
            reexplainNodeId: 't4-error-reexplain',
          },
        },
        choiceExplanations: {
          difference: 'Correct: $R_n(x)=f(x)-P_n(x)$ is the exact error left after stopping at degree $n$.',
          'next-term-exact': 'Not quite: the remainder evaluates $f^{(n+1)}$ at an intermediate $c$, not at $a$.',
          'polynomial-degree': 'Not quite: $R_n(x)$ is a function measuring error, not the degree $n$.',
        },
      },
    },
    extraNodes: [
      {
        id: 't4-local-model-reexplain',
        kind: 'reexplain',
        conceptId: 'taylor-local-model',
        title: 'Breaking it down: match value first, then slope, then curvature',
        explanation: 'Every term $(x-a)^k$ disappears when $x=a$ except the constant $c_0$. That is why $P_n(a)=c_0$, forcing $c_0=f(a)$ so the model touches $f$ at $a$.',
        sections: [{ kind: 'concept', title: 'Plug in $x=a$', content: '$P_n(a) = c_0 + c_1(0) + c_2(0)^2 + \\cdots = c_0$.' }],
        example: 'For $f(x)=e^x$ at $a=0$, $f(0)=1$, so every Taylor polynomial at $0$ starts with $1+\\cdots$.',
        question: {
          prompt: 'What is $P_3(2)$ for any Taylor polynomial centred at $a=2$ with $c_0=7$?',
          choices: [
            { id: 'seven', text: '$7$' },
            { id: 'zero', text: '$0$' },
          ],
        },
        outcomes: {
          seven: { feedback: 'Yes! At the centre $x=2$, every $(x-2)^k$ vanishes, leaving $c_0=7$.', conceptStatus: 'understood', nextNodeId: 't4-coefficients' },
          zero: { feedback: 'Only the $(x-2)^k$ terms vanish; the constant $c_0=7$ stays.', conceptStatus: 'needs_review', misconceptionId: 'taylor-constant-term', nextNodeId: 't4-coefficients' },
        },
        choiceExplanations: {
          seven: 'Correct: $P_3(2)=c_0=7$.',
          zero: 'Not quite: $c_0$ is not multiplied by $(x-2)$.',
        },
      },
      {
        id: 't4-coefficients-reexplain',
        kind: 'reexplain',
        conceptId: 'taylor-coefficients',
        title: 'Breaking it down: why $n!$ sits in the denominator',
        explanation: 'When you differentiate $(x-a)^3$ three times, you get $3\\cdot 2\\cdot 1 = 3! = 6$. Dividing by $3!$ cancels that factor so $P_n\'\'\'(a)$ matches $f\'\'\'(a)$ cleanly.',
        sections: [{ kind: 'concept', title: 'Watch the derivatives drop down', content: '$\\frac{d^2}{dx^2}[c_2(x-a)^2] = 2c_2$. Setting $2c_2 = f\'\'(a)$ gives $c_2 = f\'\'(a)/2!$.' }],
        example: 'For $\\cos x$ at $a=0$, $f\'\'(0)=-1$, so the $x^2$ term is $(-1/2!)x^2 = -x^2/2$.',
        question: {
          prompt: 'If $f\'\'\'(0) = 12$, what is the coefficient $c_3$ of $x^3$ in the Maclaurin polynomial?',
          choices: [
            { id: 'two', text: '$12 / 3! = 2$' },
            { id: 'four', text: '$12 / 3 = 4$' },
          ],
        },
        outcomes: {
          two: { feedback: 'Right: $3!=6$, so $12/6=2$.', conceptStatus: 'understood', nextNodeId: 't4-polynomial' },
          four: { feedback: 'Remember $3!=3\\times 2\\times 1=6$, not $3$. So $c_3=12/6=2$.', conceptStatus: 'needs_review', misconceptionId: 'factorial-vs-n', nextNodeId: 't4-polynomial' },
        },
        choiceExplanations: {
          two: 'Correct: divide by $3!=6$ to get $2$.',
          four: 'Not quite: differentiating $x^3$ three times gives $3!=6$, not $3$.',
        },
      },
      {
        id: 't4-polynomial-reexplain',
        kind: 'reexplain',
        conceptId: 'taylor-computation',
        title: 'Breaking it down: keep decimal places aligned',
        explanation: 'Be careful with $0.1^2$: squaring one decimal place gives **two** decimal places ($0.01$). Dividing $0.01$ by $2$ gives $0.005$.',
        sections: [{ kind: 'concept', title: 'Term by term', content: 'Constant: $1$. Linear: $0.1$. Quadratic: $0.01/2 = 0.005$. Sum: $1.105$.' }],
        example: 'At $x=0.2$, $1 + 0.2 + 0.04/2 = 1.22$.',
        question: {
          prompt: 'Using $P_2(x)=1+x+\\frac{x^2}{2}$, estimate $e^{0.2}$.',
          answerType: 'numeric',
          numericAnswer: '1.22',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Clean! $1 + 0.2 + 0.02 = 1.22$.', conceptStatus: 'understood', nextNodeId: 't4-error' },
          incorrect: { feedback: 'Compute $1 + 0.2 + (0.2)^2/2 = 1 + 0.2 + 0.02 = 1.22$.', conceptStatus: 'needs_review', misconceptionId: 'decimal-square-error', nextNodeId: 't4-error' },
        },
        choiceExplanations: {
          correct: 'Correct: $1 + 0.2 + 0.02 = 1.22$.',
          incorrect: 'Not quite: $(0.2)^2/2 = 0.04/2 = 0.02$, so the total is $1.22$.',
        },
      },
      {
        id: 't4-error-reexplain',
        kind: 'reexplain',
        conceptId: 'taylor-remainder-series',
        title: 'Breaking it down: true value = polynomial + remainder',
        explanation: 'Write $f(x) = P_n(x) + R_n(x)$. Solving for $R_n(x)$ shows immediately that $R_n(x)=f(x)-P_n(x)$: the gap between reality and your degree-$n$ estimate.',
        sections: [{ kind: 'concept', title: 'Why $R_n$ matters', content: 'Bounding $|R_n(x)|$ tells us how close $P_n(x)$ is to $f(x)$ without knowing $f(x)$ exactly.' }],
        example: 'If $e^{0.1}\\approx 1.10517$ and $P_2(0.1)=1.105$, then $R_2(0.1)\\approx 0.00017$.',
        question: {
          prompt: 'If $P_n(x)=2.40$ and $f(x)=2.45$, what is $R_n(x)$?',
          choices: [
            { id: 'diff', text: '$0.05$' },
            { id: 'degree', text: '$n$' },
          ],
        },
        outcomes: {
          diff: { feedback: 'Right: $f(x)-P_n(x)=2.45-2.40=0.05$.', conceptStatus: 'understood', nextNodeId: null },
          degree: { feedback: 'No, $R_n(x)=f(x)-P_n(x)=0.05$ is the numerical gap.', conceptStatus: 'needs_review', misconceptionId: 'remainder-meaning', nextNodeId: null },
        },
        choiceExplanations: {
          diff: 'Correct: $R_n(x)=f(x)-P_n(x)=0.05$.',
          degree: 'Not quite: $n$ is the degree; $R_n(x)$ is the error.',
        },
      },
    ],
  },

  'mth201-t5': {
    nodePatches: {
      't5-inputs': {
        hint: 'Count how many numbers you feed in together vs. how many answers come out.',
        outcomes: {
          'three-measures': {},
          'three-outputs': {
            remediation: 'A box only has **one** volume! $(l,w,h)$ is one bundled 3D input point producing a single real number $V$.',
            reexplainNodeId: 't5-inputs-reexplain',
          },
          'one-input': {
            remediation: 'All three dimensions $l, w, h$ can vary independently; together they form one ordered triple input.',
            reexplainNodeId: 't5-inputs-reexplain',
          },
        },
        choiceExplanations: {
          'three-measures': 'Correct: three independent input coordinates combine into one scalar output (volume).',
          'three-outputs': 'Not quite: $V(l,w,h)$ returns one real number.',
          'one-input': 'Not quite: length, width, and height are all independent inputs.',
        },
      },
      't5-domain': {
        hint: 'For $\\sqrt{9-x^2-y^2}$ to be real, the expression inside the root must be $\\ge 0$.',
        outcomes: {
          'circle-inequality': {},
          'independent-intervals': {
            remediation: 'Notice $x$ and $y$ share the constraint $x^2+y^2\\le 9$. If $x=3$, $y$ is forced to be $0$, so they are coupled, not independent.',
            reexplainNodeId: 't5-domain-reexplain',
          },
          'output-zero': {
            remediation: 'Outputs can be anywhere in $[0,3]$; the boundary $x^2+y^2=9$ is just where the output hits $0$.',
            reexplainNodeId: 't5-domain-reexplain',
          },
        },
        choiceExplanations: {
          'circle-inequality': 'Correct: $9-x^2-y^2\\ge 0 \\iff x^2+y^2\\le 9$, a closed disk of radius $3$.',
          'independent-intervals': 'Not quite: $x=3, y=3$ would make $9-9-9=-9<0$, which is invalid.',
          'output-zero': 'Not quite: $\\sqrt{9-x^2-y^2}$ can equal any value from $0$ up to $3$.',
        },
      },
      't5-visualization': {
        hint: 'Set $x^2+y^2 = 4$ and recognize the equation of a circle $x^2+y^2 = r^2$.',
        outcomes: {
          'circle-two': {},
          'square-four': {
            remediation: '$x^2+y^2=4$ measures squared distance from the origin, which is constant along a circle of radius $\\sqrt{4}=2$, not a square.',
            reexplainNodeId: 't5-visualization-reexplain',
          },
          'single-point': {
            remediation: 'At $(2,2)$, $x^2+y^2=8\\neq 4$. Infinitely many $(x,y)$ pairs satisfy $x^2+y^2=4$, forming a circle of radius $2$.',
            reexplainNodeId: 't5-visualization-reexplain',
          },
        },
        choiceExplanations: {
          'circle-two': 'Correct: $x^2+y^2=2^2$ is a circle of radius $2$.',
          'square-four': 'Not quite: Euclidean distance squared gives a circle, not a square.',
          'single-point': 'Not quite: $(2,0)$, $(0,2)$, $(-2,0)$, $(\\sqrt{2},\\sqrt{2})$ all satisfy $x^2+y^2=4$.',
        },
      },
      't5-model': {
        hint: 'Read $F:\\mathbb R^3\\to\\mathbb R$ left-to-right: domain $\\mathbb R^3$ (inputs) $\\to$ codomain $\\mathbb R$ (output).',
        outcomes: {
          'three-one': {},
          'one-three': {
            remediation: 'The arrow points from input space ($\\mathbb R^3$, 3 inputs) to output space ($\\mathbb R$, 1 output).',
            reexplainNodeId: 't5-model-reexplain',
          },
          'three-three': {
            remediation: 'The codomain is $\\mathbb R$ (1 real number), not $\\mathbb R^3$.',
            reexplainNodeId: 't5-model-reexplain',
          },
        },
        choiceExplanations: {
          'three-one': 'Correct: $\\mathbb R^3$ means 3 real inputs; $\\to\\mathbb R$ means 1 real output.',
          'one-three': 'Not quite: you reversed domain and codomain.',
          'three-three': 'Not quite: the codomain $\\mathbb R$ has dimension 1.',
        },
      },
    },
    extraNodes: [
      {
        id: 't5-inputs-reexplain',
        kind: 'reexplain',
        conceptId: 'multivariable-inputs',
        title: 'Breaking it down: one tuple in, one number out',
        explanation: 'Think of temperature $T(x,y)$ on a map: you supply a pair of coordinates $(x,y)$ together, and get back **one** temperature reading.',
        sections: [{ kind: 'concept', title: 'Many-to-one', content: 'Multivariable real-valued functions take $n$ numbers as one bundled input and return $1$ real number.' }],
        example: '$V(2, 3, 4) = 2\\cdot 3\\cdot 4 = 24$ — three measurements produce one volume.',
        question: {
          prompt: 'For $T(x,y)=20+x-y$, how many output values does $T(2,1)$ produce?',
          choices: [
            { id: 'one-val', text: 'One number ($21$)' },
            { id: 'two-vals', text: 'Two numbers ($22$ and $19$)' },
          ],
        },
        outcomes: {
          'one-val': { feedback: 'Exactly: one output per input tuple.', conceptStatus: 'understood', nextNodeId: 't5-domain' },
          'two-vals': { feedback: 'No — both $x=2$ and $y=1$ plug into the same formula to return one value, $21$.', conceptStatus: 'needs_review', misconceptionId: 'tuple-outputs-confusion', nextNodeId: 't5-domain' },
        },
        choiceExplanations: {
          'one-val': 'Correct: $20+2-1=21$.',
          'two-vals': 'Not quite: $x$ and $y$ combine inside one expression.',
        },
      },
      {
        id: 't5-domain-reexplain',
        kind: 'reexplain',
        conceptId: 'multivariable-domain',
        title: 'Breaking it down: turn the restriction into a region',
        explanation: 'A square root requires its inside to be $\\ge 0$: $9-x^2-y^2\\ge 0$. Move $x^2+y^2$ to the other side: $x^2+y^2\\le 9$.',
        sections: [{ kind: 'concept', title: 'Distance meaning', content: '$\\sqrt{x^2+y^2}$ is distance from $(0,0)$, so $x^2+y^2\\le 3^2$ means distance $\\le 3$ (a disk).' }],
        example: 'Point $(2,1)$ gives $2^2+1^2=5\\le 9$ (allowed). Point $(3,1)$ gives $10>9$ (outside).',
        question: {
          prompt: 'Is $(2, 2)$ inside the domain of $f(x,y)=\\sqrt{9-x^2-y^2}$?',
          choices: [
            { id: 'yes-eight', text: 'Yes, because $2^2+2^2=8\\le 9$' },
            { id: 'no-sum', text: 'No, because $2+2=4>3$' },
          ],
        },
        outcomes: {
          'yes-eight': { feedback: 'Right: $9-8=1\\ge 0$, so $f(2,2)=1$.', conceptStatus: 'understood', nextNodeId: 't5-visualization' },
          'no-sum': { feedback: 'Test $x^2+y^2\\le 9$, not $x+y\\le 3$: $2^2+2^2=8\\le 9$.', conceptStatus: 'needs_review', misconceptionId: 'disk-inequality-error', nextNodeId: 't5-visualization' },
        },
        choiceExplanations: {
          'yes-eight': 'Correct: $8\\le 9$, so $\\sqrt{9-8}=1$ is real.',
          'no-sum': 'Not quite: compare $x^2+y^2$ against $9$, not $x+y$.',
        },
      },
      {
        id: 't5-visualization-reexplain',
        kind: 'reexplain',
        conceptId: 'multivariable-visualization',
        title: 'Breaking it down: level curves are contour lines of equal height',
        explanation: 'Just like elevation lines on a hiking map, setting $f(x,y)=k$ collects every $(x,y)$ at height $k$. For $x^2+y^2=k$, all points at distance $\\sqrt{k}$ from $(0,0)$ form a circle.',
        sections: [{ kind: 'concept', title: 'Radius is $\\sqrt{k}$', content: 'Notice $r^2=4$ gives radius $r=2$, not $4$!' }],
        example: 'Level curve $x^2+y^2=9$ is a circle of radius $3$.',
        question: {
          prompt: 'What is the radius of the level curve $x^2+y^2=25$?',
          choices: [
            { id: 'five', text: '$5$' },
            { id: 'twenty-five', text: '$25$' },
          ],
        },
        outcomes: {
          five: { feedback: 'Right: $r=\\sqrt{25}=5$.', conceptStatus: 'understood', nextNodeId: 't5-model' },
          'twenty-five': { feedback: 'Remember $x^2+y^2=r^2$, so take the square root: $r=5$.', conceptStatus: 'needs_review', misconceptionId: 'radius-squared-confusion', nextNodeId: 't5-model' },
        },
        choiceExplanations: {
          five: 'Correct: $r=\\sqrt{25}=5$.',
          'twenty-five': 'Not quite: $25$ is $r^2$, so the radius is $5$.',
        },
      },
      {
        id: 't5-model-reexplain',
        kind: 'reexplain',
        conceptId: 'multivariable-models',
        title: 'Breaking it down: reading $\\mathbb R^n\\to\\mathbb R$',
        explanation: 'The exponent on the left $\\mathbb R^n$ counts the input variables; the right side $\\mathbb R$ tells you the output is a single real number.',
        sections: [{ kind: 'concept', title: 'Quick decoder', content: '$\\mathbb R^2\\to\\mathbb R$: 2 inputs, 1 output. $\\mathbb R^3\\to\\mathbb R$: 3 inputs, 1 output.' }],
        example: 'Air pressure $P(x,y,z)$ in a room maps $\\mathbb R^3\\to\\mathbb R$: 3 coordinates in, 1 pressure value out.',
        question: {
          prompt: 'Which signature matches $g(u,v)=u^2-v$?',
          choices: [
            { id: 'r2-r', text: '$\\mathbb R^2\\to\\mathbb R$' },
            { id: 'r-r2', text: '$\\mathbb R\\to\\mathbb R^2$' },
          ],
        },
        outcomes: {
          'r2-r': { feedback: 'Right: 2 inputs $(u,v)$ and 1 output.', conceptStatus: 'understood', nextNodeId: null },
          'r-r2': { feedback: 'Flip it: inputs come before the arrow ($\\mathbb R^2$), outputs after ($\\mathbb R$).', conceptStatus: 'needs_review', misconceptionId: 'signature-direction', nextNodeId: null },
        },
        choiceExplanations: {
          'r2-r': 'Correct: two input variables $(u,v)$, one scalar output.',
          'r-r2': 'Not quite: inputs are on the left of the arrow.',
        },
      },
    ],
  },

  'mth201-t6': {
    nodePatches: {
      't6-freeze': {
        hint: 'Treat $y$ exactly like a fixed number (say $5$) while differentiating with respect to $x$.',
        outcomes: {
          'hold-y': {},
          'differentiate-y': {
            remediation: 'When computing $\\frac{\\partial}{\\partial x}$, $x$ and $y$ are independent variables, so $y$ behaves like a constant ($\\frac{\\partial}{\\partial x}(3y)=0$).',
            reexplainNodeId: 't6-freeze-reexplain',
          },
          'set-y-zero': {
            remediation: 'We do not replace $y$ with $0$ — we keep $y$ symbolic as a frozen constant! Only its $x$-derivative is $0$ when it stands alone (like $+3y$).',
            reexplainNodeId: 't6-freeze-reexplain',
          },
        },
        choiceExplanations: {
          'hold-y': 'Correct: $3y$ is constant relative to $x$, so its derivative is $0$, leaving $2x$.',
          'differentiate-y': 'Not quite: $y$ is independent of $x$ in partial differentiation.',
          'set-y-zero': 'Not quite: freezing $y$ keeps its value symbolic (crucial when $y$ multiplies $x$, e.g. $xy$).',
        },
      },
      't6-meaning': {
        hint: 'Keep $x$ fixed, differentiate $x^2+3y$ with respect to $y$, then interpret as rate along $y$.',
        outcomes: {
          three: {},
          four: {
            remediation: '$4$ is $f_x(2,1) = 2(2)=4$, the slope in the $x$-direction, not the $y$-direction.',
            reexplainNodeId: 't6-meaning-reexplain',
          },
          seven: {
            remediation: '$7 = 2^2 + 3(1)$ is the function value $f(2,1)$, not the partial derivative $f_y(2,1)=3$.',
            reexplainNodeId: 't6-meaning-reexplain',
          },
        },
        choiceExplanations: {
          three: 'Correct: $f_y = 3$ everywhere, measuring the change rate as $y$ varies and $x$ stays constant.',
          four: 'Not quite: $4 = f_x(2,1)$, the derivative along $x$.',
          seven: 'Not quite: $7 = f(2,1)$ is the output height, not the slope.',
        },
      },
      't6-gradient': {
        hint: 'Compute $(\\partial F/\\partial x,\\ \\partial F/\\partial y,\\ \\partial F/\\partial z)$ in order.',
        outcomes: {
          'gradient-correct': {},
          'gradient-swapped': {
            remediation: 'When differentiating $xy$ with respect to $x$, $y$ is the constant coefficient, so $\\frac{\\partial}{\\partial x}(xy)=y$, not $x$!',
            reexplainNodeId: 't6-gradient-reexplain',
          },
          'function-values': {
            remediation: 'Each entry of $\\nabla F$ must be a partial derivative, and there should be three components $(F_x, F_y, F_z)$.',
            reexplainNodeId: 't6-gradient-reexplain',
          },
        },
        choiceExplanations: {
          'gradient-correct': 'Correct: $F_x=y$, $F_y=x$, $F_z=2z$.',
          'gradient-swapped': 'Not quite: the first two components are swapped.',
          'function-values': 'Not quite: $\\nabla F$ collects the three partial derivatives, not the raw terms.',
        },
      },
      't6-higher': {
        hint: 'First find $f_x = 2xy$, then differentiate $2xy$ with respect to $y$, then plug in $x=1$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: '$f_x = 2xy$ (since $3y^2$ has no $x$). Next, differentiate $2xy$ with respect to $y$ to get $f_{xy} = 2x$. At $x=1$, $f_{xy}=2$.',
            reexplainNodeId: 't6-higher-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $f_x = 2xy$, then $f_{xy} = 2x$, which equals $2$ at $x=1$.',
          incorrect: 'Not quite: differentiate first in $x$ ($2xy$), then in $y$ ($2x$), then evaluate at $x=1$ to get $2$.',
        },
      },
    },
    extraNodes: [
      {
        id: 't6-freeze-reexplain',
        kind: 'reexplain',
        conceptId: 'partial-derivative-freeze',
        title: 'Breaking it down: pretend $y$ is the number $5$',
        explanation: 'Whenever you take $\\partial/\\partial x$, mentally replace $y$ with a fixed constant like $5$ while differentiating, then put $y$ back! Notice $x\\cdot 5$ differentiates to $5$, whereas $+3\\cdot 5$ differentiates to $0$.',
        sections: [{ kind: 'concept', title: 'Additive vs. multiplicative constants', content: 'If $y$ is added ($+3y$), it vanishes; if $y$ multiplies $x$ ($x^2y$), it stays as a coefficient ($2xy$).' }],
        example: '$\\frac{\\partial}{\\partial x}(x^2 y + 3y) = 2xy + 0 = 2xy$.',
        question: {
          prompt: 'What is $\\frac{\\partial}{\\partial x}(5xy + y^2)$?',
          choices: [
            { id: 'five-y', text: '$5y$' },
            { id: 'five-x', text: '$5x + 2y$' },
          ],
        },
        outcomes: {
          'five-y': { feedback: 'Spot on: $5y$ stays as the coefficient of $x$, and $y^2$ vanishes.', conceptStatus: 'understood', nextNodeId: 't6-meaning' },
          'five-x': { feedback: 'Treat $y$ as a constant: $(5y)\\cdot x$ has $x$-derivative $5y$, and $y^2$ has $x$-derivative $0$.', conceptStatus: 'needs_review', misconceptionId: 'partial-freeze-error', nextNodeId: 't6-meaning' },
        },
        choiceExplanations: {
          'five-y': 'Correct: $5y$ multiplies $x$, and $y^2$ is constant in $x$.',
          'five-x': 'Not quite: do not differentiate $y$ when taking $\\partial/\\partial x$.',
        },
      },
      {
        id: 't6-meaning-reexplain',
        kind: 'reexplain',
        conceptId: 'partial-derivative-direction',
        title: 'Breaking it down: $f_x$ moves east; $f_y$ moves north',
        explanation: 'At $(2,1)$, $f_x$ measures slope when only $x$ nudges; $f_y$ measures slope when only $y$ nudges.',
        sections: [{ kind: 'concept', title: 'Differentiate in $y$', content: 'Holding $x$ fixed, $x^2$ is constant (derivative $0$), and $3y$ has derivative $3$.' }],
        example: 'At $(2,1)$, $f_x=4$ and $f_y=3$ describe two different directional slopes.',
        question: {
          prompt: 'For $g(x,y)=4x+y^2$ at $(1,3)$, what is $g_y(1,3)$?',
          choices: [
            { id: 'six', text: '$6$' },
            { id: 'four', text: '$4$' },
          ],
        },
        outcomes: {
          six: { feedback: 'Right: $g_y = 2y$, so $g_y(1,3)=6$.', conceptStatus: 'understood', nextNodeId: 't6-gradient' },
          four: { feedback: '$4$ is $g_x$ (the $x$-slope). For $g_y$, freeze $4x$ and differentiate $y^2\\to 2y=6$.', conceptStatus: 'needs_review', misconceptionId: 'swapped-partial-axis', nextNodeId: 't6-gradient' },
        },
        choiceExplanations: {
          six: 'Correct: $g_y=2y=6$.',
          four: 'Not quite: $4$ is the $x$-partial.',
        },
      },
      {
        id: 't6-gradient-reexplain',
        kind: 'reexplain',
        conceptId: 'partial-gradient',
        title: 'Breaking it down: assemble the gradient slot by slot',
        explanation: 'Build $\\nabla F = (F_x, F_y, F_z)$ one slot at a time. In $xy$, differentiating in $x$ leaves $y$; differentiating in $y$ leaves $x$.',
        sections: [{ kind: 'concept', title: 'Slot check', content: 'Slot 1 ($x$): $\\partial_x(xy+z^2)=y$. Slot 2 ($y$): $\\partial_y(xy+z^2)=x$. Slot 3 ($z$): $2z$.' }],
        example: 'At $(1,2,3)$, $\\nabla F = (2, 1, 6)$.',
        question: {
          prompt: 'For $H(x,y)=x^2y$, what is $\\nabla H$?',
          choices: [
            { id: 'grad-h', text: '$(2xy,\\ x^2)$' },
            { id: 'grad-wrong', text: '$(x^2,\\ 2xy)$' },
          ],
        },
        outcomes: {
          'grad-h': { feedback: 'Exactly: $H_x=2xy$ goes first, $H_y=x^2$ goes second.', conceptStatus: 'understood', nextNodeId: 't6-higher' },
          'grad-wrong': { feedback: 'Remember first component is $\\partial H/\\partial x = 2xy$, second is $\\partial H/\\partial y = x^2$.', conceptStatus: 'needs_review', misconceptionId: 'gradient-component-swap', nextNodeId: 't6-higher' },
        },
        choiceExplanations: {
          'grad-h': 'Correct: $(H_x, H_y) = (2xy, x^2)$.',
          'grad-wrong': 'Not quite: the components are in the wrong order.',
        },
      },
      {
        id: 't6-higher-reexplain',
        kind: 'reexplain',
        conceptId: 'partial-higher-order',
        title: 'Breaking it down: mixed partials go step by step',
        explanation: '$f_{xy}$ means $(f_x)_y$: compute $f_x$ first, then differentiate the result with respect to $y$.',
        sections: [{ kind: 'concept', title: 'Two-step sequence', content: 'For $f(x,y)=x^2y+3y^2$: Step 1 gives $f_x=2xy$. Step 2 differentiates $2xy$ in $y$, giving $2x$.' }],
        example: 'Note Clairaut’s theorem: $f_{yx} = \\partial_x(x^2+6y) = 2x = f_{xy}$.',
        question: {
          prompt: 'For $f(x,y)=x^2y+3y^2$, what is $f_{xy}$ at $x=3$?',
          answerType: 'numeric',
          numericAnswer: '6',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Right: $f_{xy}=2x=2(3)=6$.', conceptStatus: 'understood', nextNodeId: null },
          incorrect: { feedback: '$f_{xy}=2x$, so at $x=3$ the answer is $2(3)=6$.', conceptStatus: 'needs_review', misconceptionId: 'mixed-partial-error', nextNodeId: null },
        },
        choiceExplanations: {
          correct: 'Correct: $f_{xy}=2(3)=6$.',
          incorrect: 'Not quite: $f_{xy}=2x$, giving $6$ at $x=3$.',
        },
      },
    ],
  },

  'mth201-t7': {
    nodePatches: {
      't7-chain': {
        hint: 'In $y=(3x)^2$, $x$ goes through $u=3x$ first, then $u$ gets squared.',
        outcomes: {
          'inside-rate': {},
          'square-rule': {
            remediation: 'Squaring brings down an exponent of $2$, not $3$. The $3$ comes from how fast $u=3x$ changes with $x$.',
            reexplainNodeId: 't7-chain-reexplain',
          },
          'constant-factor': {
            remediation: 'An added constant like $(x+3)^2$ has inner derivative $1$, not $3$. Only a multiplying rate $u=3x$ contributes $\\frac{du}{dx}=3$.',
            reexplainNodeId: 't7-chain-reexplain',
          },
        },
        choiceExplanations: {
          'inside-rate': 'Correct: $\\frac{dy}{dx}=\\frac{dy}{du}\\frac{du}{dx}=(2u)(3)=18x$.',
          'square-rule': 'Not quite: squaring contributes factor $2$, while $u=3x$ contributes $3$.',
          'constant-factor': 'Not quite: added constants differentiate to $0$; multiplying factors scale the inner rate.',
        },
      },
      't7-constraint': {
        hint: 'If $\\nabla f$ had a component along the constraint curve, you could slide that way to increase/decrease $f$!',
        outcomes: {
          'parallel-gradients': {},
          'equal-values': {
            remediation: '$\\nabla f=\\lambda\\nabla g$ aligns the **directions** of the two gradient vectors; it does not equate $f(x,y)$ with $g(x,y)$.',
            reexplainNodeId: 't7-constraint-reexplain',
          },
          unconstrained: {
            remediation: 'We still require $g(x,y)=c$! Ignoring the constraint would give an unconstrained optimum instead.',
            reexplainNodeId: 't7-constraint-reexplain',
          },
        },
        choiceExplanations: {
          'parallel-gradients': 'Correct: at a constrained optimum, the level curve of $f$ is tangent to $g=c$, so $\\nabla f$ and $\\nabla g$ are parallel.',
          'equal-values': 'Not quite: $\\lambda$ scales the gradient vectors, not function values.',
          unconstrained: 'Not quite: both $\\nabla f=\\lambda\\nabla g$ and $g(x,y)=c$ must hold.',
        },
      },
      't7-critical': {
        hint: 'A flat spot ($\\nabla f=0$) could be a hilltop, a valley floor, or a saddle pass.',
        outcomes: {
          'candidate-only': {},
          'global-maximum': {
            remediation: 'Consider $f(x,y)=x^2+y^2$: $\\nabla f=(0,0)$ at the origin, which is a minimum, not a maximum!',
            reexplainNodeId: 't7-critical-reexplain',
          },
          'saddle-proof': {
            remediation: 'A critical point might be a local min, local max, or saddle; $\\nabla f=0$ alone cannot tell them apart.',
            reexplainNodeId: 't7-critical-reexplain',
          },
        },
        choiceExplanations: {
          'candidate-only': 'Correct: $\\nabla f=0$ flags stationary points, which the second-derivative test then classifies.',
          'global-maximum': 'Not quite: minima and saddles also have $\\nabla f=0$.',
          'saddle-proof': 'Not quite: you need second derivatives ($D$ and $f_{xx}$) to tell them apart.',
        },
      },
      't7-classify': {
        hint: '$D>0$ means the surface bends the same way in all directions (cup or cap); $f_{xx}>0$ means upward (cup).',
        outcomes: {
          'local-minimum': {},
          'local-maximum': {
            remediation: '$f_{xx}>0$ curves upward like a bowl ($\\cup$), which puts the bottom at a local **minimum**, not a maximum.',
            reexplainNodeId: 't7-classify-reexplain',
          },
          saddle: {
            remediation: 'A saddle occurs when $D<0$ (curving up in one direction and down in another). Here $D>0$.',
            reexplainNodeId: 't7-classify-reexplain',
          },
          inconclusive: {
            remediation: 'The test is inconclusive only when $D=0$. When $D>0$ and $f_{xx}>0$, it decisively gives a local minimum.',
            reexplainNodeId: 't7-classify-reexplain',
          },
        },
        choiceExplanations: {
          'local-minimum': 'Correct: $D>0$ with upward curvature $f_{xx}>0$ gives a local minimum.',
          'local-maximum': 'Not quite: $f_{xx}<0$ (downward bowl) gives a local maximum.',
          saddle: 'Not quite: $D<0$ gives a saddle.',
          inconclusive: 'Not quite: only $D=0$ is inconclusive.',
        },
      },
      't7-lagrange-worked': {
        hint: 'If $x+y=10$ and $x=y$, solve for $x$ and $y$ first, then multiply $xy$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: 'Since $x=y$ and $x+y=10$, we get $x=5, y=5$. The maximum product is $5\\times 5 = 25$.',
            reexplainNodeId: 't7-lagrange-worked-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $x=y=5$, so $xy = 25$.',
          incorrect: 'Not quite: $x=y=5$ gives $xy = 5\\times 5 = 25$.',
        },
      },
    },
    extraNodes: [
      {
        id: 't7-chain-reexplain',
        kind: 'reexplain',
        conceptId: 'chain-rule-dependence',
        title: 'Breaking it down: multiply the rates along the chain',
        explanation: 'Think of gears: if $u$ turns $3$ times as fast as $x$, and $y$ changes at rate $2u$ per unit of $u$, then $y$ changes at rate $(2u)\\times 3$ per unit of $x$.',
        sections: [{ kind: 'concept', title: 'Expand to verify', content: '$(3x)^2 = 9x^2$, whose derivative is $18x$. Notice $(2\\cdot 3x)\\cdot 3 = 18x$ too!' }],
        example: 'For $y=(4x)^2=16x^2$, derivative is $32x = 2(4x)\\cdot 4$.',
        question: {
          prompt: 'For $y=(5x)^2$, what is $dy/dx$?',
          choices: [
            { id: 'fifty-x', text: '$50x$' },
            { id: 'ten-x', text: '$10x$' },
          ],
        },
        outcomes: {
          'fifty-x': { feedback: 'Right: $2(5x)\\cdot 5 = 50x$ (matching $(25x^2)\'$).', conceptStatus: 'understood', nextNodeId: 't7-constraint' },
          'ten-x': { feedback: 'Don’t drop the second factor of $5$: $2(5x)\\cdot 5 = 50x$.', conceptStatus: 'needs_review', misconceptionId: 'chain-rate-error', nextNodeId: 't7-constraint' },
        },
        choiceExplanations: {
          'fifty-x': 'Correct: outer $2(5x)$ times inner $5$ gives $50x$.',
          'ten-x': 'Not quite: $(5x)^2=25x^2$, whose derivative is $50x$.',
        },
      },
      {
        id: 't7-constraint-reexplain',
        kind: 'reexplain',
        conceptId: 'lagrange-constraint',
        title: 'Breaking it down: why parallel gradients stop improvement',
        explanation: 'Imagine walking along a fence ($g(x,y)=c$) on a hillside ($f$). As long as the uphill arrow $\\nabla f$ tilts partly along the fence, you can climb higher by walking along the fence. At the peak, $\\nabla f$ must point straight perpendicular to the fence — parallel to $\\nabla g$.',
        sections: [{ kind: 'concept', title: 'Equation meaning', content: '$\\nabla f = \\lambda\\nabla g$ says the two vectors point along the same line; $\\lambda$ is just the scaling ratio.' }],
        example: 'To maximize $f(x,y)=xy$ on $x+y=10$, $\\nabla f=(y,x)$ and $\\nabla g=(1,1)$, forcing $y=\\lambda, x=\\lambda\\Rightarrow x=y$.',
        question: {
          prompt: 'If $\\nabla f$ and $\\nabla g$ are NOT parallel at a point on $g(x,y)=c$, what can you do?',
          choices: [
            { id: 'slide-better', text: 'Move along the constraint curve to increase or decrease $f$ further.' },
            { id: 'already-max', text: 'Nothing — the point is already guaranteed to be a maximum.' },
          ],
        },
        outcomes: {
          'slide-better': { feedback: 'Exactly! That is why an optimum on the constraint must satisfy $\\nabla f = \\lambda\\nabla g$.', conceptStatus: 'understood', nextNodeId: 't7-critical' },
          'already-max': { feedback: 'If the gradients are not parallel, $\\nabla f$ still has a component along the fence, so $f$ can keep changing.', conceptStatus: 'needs_review', misconceptionId: 'lagrange-geometry', nextNodeId: 't7-critical' },
        },
        choiceExplanations: {
          'slide-better': 'Correct: a non-zero tangential component lets $f$ increase or decrease along the constraint.',
          'already-max': 'Not quite: at a constrained extremum, no improving tangential move can exist.',
        },
      },
      {
        id: 't7-critical-reexplain',
        kind: 'reexplain',
        conceptId: 'critical-points',
        title: 'Breaking it down: flat ground can be a peak, valley, or pass',
        explanation: 'In 1D, $f\'(0)=0$ happens for $x^2$ (minimum), $-x^2$ (maximum), and $x^3$ (neither). In 2D, $\\nabla f=0$ is the same: it only finds flat spots that still need classification.',
        sections: [{ kind: 'concept', title: 'Two-stage workflow', content: 'Stage 1: solve $\\nabla f=0$ for candidates. Stage 2: use $D=f_{xx}f_{yy}-f_{xy}^2$ to classify each candidate.' }],
        example: 'For $f(x,y)=x^2-y^2$, $\\nabla f=(2x,-2y)=(0,0)$ at $(0,0)$, which turns out to be a saddle.',
        question: {
          prompt: 'At $(0,0)$ for $f(x,y)=x^2+y^2$, $\\nabla f=(0,0)$. What kind of point is it?',
          choices: [
            { id: 'min', text: 'A local (and global) minimum — proving $\\nabla f=0$ does not imply maximum.' },
            { id: 'max', text: 'A local maximum.' },
          ],
        },
        outcomes: {
          min: { feedback: 'Right: $x^2+y^2\\ge 0$, so $(0,0)$ is a minimum.', conceptStatus: 'understood', nextNodeId: 't7-classify' },
          max: { feedback: '$x^2+y^2$ is $0$ at the origin and positive everywhere else, so $(0,0)$ is a minimum.', conceptStatus: 'needs_review', misconceptionId: 'critical-point-assumes-max', nextNodeId: 't7-classify' },
        },
        choiceExplanations: {
          min: 'Correct: $\\nabla f=0$ finds candidates of all types.',
          max: 'Not quite: $f(x,y)\\ge 0=f(0,0)$ makes it a minimum.',
        },
      },
      {
        id: 't7-classify-reexplain',
        kind: 'reexplain',
        conceptId: 'second-derivative-test',
        title: 'Breaking it down: $D$ checks agreement; $f_{xx}$ checks up vs. down',
        explanation: 'Think of $D=f_{xx}f_{yy}-f_{xy}^2$ first: if $D<0$, directions disagree (saddle). If $D>0$, all directions bend the same way — then $f_{xx}>0$ means smiling upward (bowl = minimum), while $f_{xx}<0$ means frowning downward (cap = maximum).',
        sections: [{ kind: 'concept', title: 'Memory cue', content: '$D>0, f_{xx}>0 \\to \\cup$ (cup holds water = minimum). $D>0, f_{xx}<0 \\to \\cap$ (cap = maximum).' }],
        example: 'For $x^2+y^2$: $f_{xx}=2>0$, $f_{yy}=2$, $f_{xy}=0\\Rightarrow D=4>0\\Rightarrow$ local minimum.',
        question: {
          prompt: 'If $D>0$ and $f_{xx}<0$ at a critical point, what is it?',
          choices: [
            { id: 'max', text: 'Local maximum' },
            { id: 'min', text: 'Local minimum' },
          ],
        },
        outcomes: {
          max: { feedback: 'Right: $D>0$ and downward curvature $f_{xx}<0$ means a local maximum.', conceptStatus: 'understood', nextNodeId: 't7-lagrange-worked' },
          min: { feedback: 'Flip it: $f_{xx}<0$ curves downward like a hilltop (local maximum).', conceptStatus: 'needs_review', misconceptionId: 'second-deriv-sign-flip', nextNodeId: 't7-lagrange-worked' },
        },
        choiceExplanations: {
          max: 'Correct: $D>0$ and $f_{xx}<0$ gives a local maximum.',
          min: 'Not quite: $f_{xx}>0$ is a minimum; $f_{xx}<0$ is a maximum.',
        },
      },
      {
        id: 't7-lagrange-worked-reexplain',
        kind: 'reexplain',
        conceptId: 'lagrange-worked-example',
        title: 'Breaking it down: plug the Lagrange condition back into the constraint',
        explanation: 'Once $\\nabla(xy)=\\lambda\\nabla(x+y)$ tells you $x=y$, substitute $y=x$ into $x+y=10$ to find $2x=10\\Rightarrow x=5, y=5$.',
        sections: [{ kind: 'concept', title: 'Compare nearby pairs', content: '$4\\times 6 = 24$, $3\\times 7 = 21$, $5\\times 5 = 25$ — equal sides win.' }],
        example: 'If $x+y=8$, $x=y=4$ gives maximum product $16$.',
        question: {
          prompt: 'If $x+y=12$ and the maximum of $xy$ occurs at $x=y$, what is the maximum product?',
          answerType: 'numeric',
          numericAnswer: '36',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Exactly: $x=y=6$, so $xy=36$.', conceptStatus: 'understood', nextNodeId: null },
          incorrect: { feedback: 'With $x=y$ and $x+y=12$, $x=y=6$, giving $6\\times 6=36$.', conceptStatus: 'needs_review', misconceptionId: 'lagrange-substitution-error', nextNodeId: null },
        },
        choiceExplanations: {
          correct: 'Correct: $6\\times 6 = 36$.',
          incorrect: 'Not quite: half of $12$ is $6$, and $6^2=36$.',
        },
      },
    ],
  },

  'mth201-t8': {
    nodePatches: {
      't8-small-change': {
        hint: '$\\Delta x$ is the actual step in $x$; $dy$ is the tangent-line estimate of $\\Delta y$.',
        outcomes: {
          'delta-x': {},
          'dx-exact': {
            remediation: '$dx=\\Delta x$ is the input step, whereas $dy=f\'(x)dx$ is only a tangent-line approximation to the true output change $\\Delta y$ unless $f$ is linear.',
            reexplainNodeId: 't8-small-change-reexplain',
          },
          'delta-y': {
            remediation: '$\\Delta x$ (with $x$) tracks the input change; output change is $\\Delta y = f(x+\\Delta x)-f(x)$.',
            reexplainNodeId: 't8-small-change-reexplain',
          },
        },
        choiceExplanations: {
          'delta-x': 'Correct: $\\Delta x$ (often set equal to $dx$) is the input change; $dy=f\'(x)dx$ approximates $\\Delta y$.',
          'dx-exact': 'Not quite: $dy\\approx \\Delta y$ is generally an approximation, not exact.',
          'delta-y': 'Not quite: $\\Delta x$ is the input step, not the output change.',
        },
      },
      't8-linear': {
        hint: 'Zoom far enough into any smooth curve and it looks nearly straight over a tiny step $h$.',
        outcomes: {
          'local-straight': {},
          'curve-is-line': {
            remediation: 'The curve itself still bends! Only over a tiny neighborhood around $a$ does the tangent line stay close to it.',
            reexplainNodeId: 't8-linear-reexplain',
          },
          'no-error': {
            remediation: 'Curved functions always have a small remainder error unless $f\'\'=0$; linear approximation makes the error small when $h$ is tiny.',
            reexplainNodeId: 't8-linear-reexplain',
          },
        },
        choiceExplanations: {
          'local-straight': 'Correct: differentiability means local linearity — over small $h$, curvature error shrinks like $h^2$.',
          'curve-is-line': 'Not quite: differentiability is local, not global straightness.',
          'no-error': 'Not quite: there is usually a non-zero (but small) approximation error.',
        },
      },
      't8-total': {
        hint: 'Compute $df = f_x\\,dx + f_y\\,dy = y\\,dx + x\\,dy$ at $(2,3)$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: 'For $f(x,y)=xy$, $f_x(2,3)=3$ and $f_y(2,3)=2$. So $df = 3(0.1) + 2(-0.05) = 0.30 - 0.10 = 0.2$.',
            reexplainNodeId: 't8-total-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $df = 3(0.1) + 2(-0.05) = 0.3 - 0.1 = 0.2$.',
          incorrect: 'Not quite: $f_x=y=3$ and $f_y=x=2$, giving $3(0.1)+2(-0.05)=0.2$.',
        },
      },
      't8-estimates': {
        hint: 'At $a=100$, $\\sqrt{100}=10$ and $f\'(100)=\\frac{1}{2\\sqrt{100}}=0.05$. Multiply $0.05$ by $\\Delta x=0.1$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: '$L(100.1) = \\sqrt{100} + \\frac{1}{2\\sqrt{100}}(0.1) = 10 + 0.05(0.1) = 10 + 0.005 = 10.005$.',
            reexplainNodeId: 't8-estimates-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $10 + \\frac{1}{20}(0.1) = 10.005$.',
          incorrect: 'Not quite: $f\'(100)=1/20=0.05$, and $0.05\\times 0.1=0.005$, giving $10.005$.',
        },
      },
    },
    extraNodes: [
      {
        id: 't8-small-change-reexplain',
        kind: 'reexplain',
        conceptId: 'differential-meaning',
        title: 'Breaking it down: $\\Delta y$ (true curve) vs. $dy$ (tangent line)',
        explanation: 'Move $\\Delta x = dx$ to the right. The true curve rises by $\\Delta y = f(x+\\Delta x)-f(x)$, while the tangent line rises by $dy = f\'(x)\\,dx$.',
        sections: [{ kind: 'concept', title: 'Side-by-side labels', content: '$\\Delta x$: input change. $\\Delta y$: true output change. $dy$: tangent-line estimate.' }],
        example: 'For $f(x)=x^2$ at $x=3$ with $dx=0.1$: $dy = 6(0.1) = 0.6$, while $\\Delta y = 3.1^2 - 9 = 0.61$.',
        question: {
          prompt: 'For $f(x)=x^2$ at $x=3$ with $\\Delta x=dx=0.1$, which quantity equals $0.61$?',
          choices: [
            { id: 'actual-dy', text: '$\\Delta y$ (the actual output change)' },
            { id: 'tangent-dy', text: '$dy$ (the tangent estimate)' },
          ],
        },
        outcomes: {
          'actual-dy': { feedback: 'Right: $0.61$ is the exact change $\\Delta y$, while $dy=0.60$ is the estimate.', conceptStatus: 'understood', nextNodeId: 't8-linear' },
          'tangent-dy': { feedback: '$dy=f\'(3)dx=6(0.1)=0.60$. The exact $3.1^2-3^2=0.61$ is $\\Delta y$.', conceptStatus: 'needs_review', misconceptionId: 'dy-vs-deltay', nextNodeId: 't8-linear' },
        },
        choiceExplanations: {
          'actual-dy': 'Correct: $\\Delta y=0.61$ and $dy=0.60$.',
          'tangent-dy': 'Not quite: $dy$ is $6(0.1)=0.60$.',
        },
      },
      {
        id: 't8-linear-reexplain',
        kind: 'reexplain',
        conceptId: 'linear-approximation',
        title: 'Breaking it down: zooming in makes curves look flat',
        explanation: 'Just as Earth feels flat on a $10\\text{ m}$ walk even though it is round, any smooth curve closely hugs its tangent line when you step a tiny distance $h$ from $a$.',
        sections: [{ kind: 'concept', title: 'Why small $h$ works', content: 'If $h=0.01$, then $h^2=0.0001$ is 100 times smaller, so the quadratic bend barely shows.' }],
        example: 'Near $x=0$, $\\sin x \\approx x$: at $x=0.05$, the error is less than $0.00003$.',
        question: {
          prompt: 'Why does a tangent-line estimate usually lose accuracy when $h$ becomes large?',
          choices: [
            { id: 'curvature', text: 'The curve bends away from its straight tangent line over wider steps.' },
            { id: 'no-deriv', text: 'Derivatives stop existing away from $a$.' },
          ],
        },
        outcomes: {
          curvature: { feedback: 'Exactly: curvature (second derivative) builds up over larger $h$.', conceptStatus: 'understood', nextNodeId: 't8-total' },
          'no-deriv': { feedback: 'The derivative still exists; the issue is that the curve bends away from a straight line.', conceptStatus: 'needs_review', misconceptionId: 'local-linearity-scope', nextNodeId: 't8-total' },
        },
        choiceExplanations: {
          curvature: 'Correct: bending accumulates as $|h|$ grows.',
          'no-deriv': 'Not quite: curvature, not loss of differentiability, causes drift.',
        },
      },
      {
        id: 't8-total-reexplain',
        kind: 'reexplain',
        conceptId: 'total-differential',
        title: 'Breaking it down: add each variable’s contribution',
        explanation: 'The total differential combines the change from $x$ and the change from $y$: $df = f_x\\,dx + f_y\\,dy$.',
        sections: [{ kind: 'concept', title: 'Compute each piece', content: 'For $f(x,y)=xy$: $f_x=y$ and $f_y=x$. At $(2,3)$, $f_x=3$ and $f_y=2$.' }],
        example: 'If $dx=0.1$ and $dy=0.05$, $df = 3(0.1) + 2(0.05) = 0.4$.',
        question: {
          prompt: 'For $f(x,y)=xy$ near $(2,3)$, estimate $df$ if $dx=0.2$ and $dy=-0.1$.',
          answerType: 'numeric',
          numericAnswer: '0.4',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Right: $3(0.2)+2(-0.1)=0.6-0.2=0.4$.', conceptStatus: 'understood', nextNodeId: 't8-estimates' },
          incorrect: { feedback: 'Use $df = 3(0.2) + 2(-0.1) = 0.6 - 0.2 = 0.4$.', conceptStatus: 'needs_review', misconceptionId: 'total-differential-arithmetic', nextNodeId: 't8-estimates' },
        },
        choiceExplanations: {
          correct: 'Correct: $0.6 - 0.2 = 0.4$.',
          incorrect: 'Not quite: $3(0.2)+2(-0.1)=0.4$.',
        },
      },
      {
        id: 't8-estimates-reexplain',
        kind: 'reexplain',
        conceptId: 'linear-approximation-use',
        title: 'Breaking it down: $L(x) = f(a) + f\'(a)(x-a)$',
        explanation: 'Three quick numbers give the estimate: anchor value $f(100)=10$, slope $f\'(100)=\\frac{1}{2\\sqrt{100}}=0.05$, and step $x-a = 0.1$.',
        sections: [{ kind: 'concept', title: 'Slope of $\\sqrt{x}$', content: '$(\\sqrt{x})\' = \\frac{1}{2\\sqrt{x}}$, which at $x=100$ is $\\frac{1}{20}=0.05$.' }],
        example: '$\\sqrt{100.2} \\approx 10 + 0.05(0.2) = 10.01$.',
        question: {
          prompt: 'Using the same anchor $x=100$, estimate $\\sqrt{100.4}$.',
          answerType: 'numeric',
          numericAnswer: '10.02',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Spot on: $10 + 0.05(0.4) = 10.02$.', conceptStatus: 'understood', nextNodeId: null },
          incorrect: { feedback: 'Multiply slope $0.05$ by step $0.4$ to get $0.02$, then add to $10$: $10.02$.', conceptStatus: 'needs_review', misconceptionId: 'linear-estimate-arithmetic', nextNodeId: null },
        },
        choiceExplanations: {
          correct: 'Correct: $10 + 0.05(0.4) = 10.02$.',
          incorrect: 'Not quite: $10 + 0.02 = 10.02$.',
        },
      },
    ],
  },

  'mth201-t9': {
    nodePatches: {
      't9-curve': {
        hint: 'Think of work done $\\int_C \\mathbf F\\cdot d\\mathbf r$: pushing with the wind vs. pushing against it.',
        outcomes: {
          direction: {},
          'same-length': {
            remediation: 'Arc length $ds$ is always positive, so scalar line integrals $\\int_C f\\,ds$ stay unchanged when reversed. Only **vector** line integrals $\\int_C \\mathbf F\\cdot d\\mathbf r$ flip sign because $d\\mathbf r$ reverses.',
            reexplainNodeId: 't9-curve-reexplain',
          },
          'no-change': {
            remediation: 'Reversing orientation reverses every tangent step $d\\mathbf r \\to -d\\mathbf r$, negating the dot product $\\mathbf F\\cdot d\\mathbf r$.',
            reexplainNodeId: 't9-curve-reexplain',
          },
        },
        choiceExplanations: {
          direction: 'Correct: reversing the curve sends $d\\mathbf r$ to $-d\\mathbf r$, negating the vector line integral.',
          'same-length': 'Not quite: arc length $ds$ stays positive; the vector step $d\\mathbf r$ flips sign.',
          'no-change': 'Not quite: orientation matters for vector line integrals.',
        },
      },
      't9-region': {
        hint: 'Integrating the constant $1$ over a region sums up the total size of that region (length in 1D, area in 2D, volume in 3D).',
        outcomes: {
          volume: {},
          'surface-area': {
            remediation: '$dV$ is a tiny 3D block $dx\\,dy\\,dz$ inside the solid $E$, not a 2D patch on its outer shell.',
            reexplainNodeId: 't9-region-reexplain',
          },
          'line-length': {
            remediation: 'A triple integral integrates over a 3D solid $E$, giving volume, whereas a 1D curve integral $\\int_C 1\\,ds$ gives length.',
            reexplainNodeId: 't9-region-reexplain',
          },
        },
        choiceExplanations: {
          volume: 'Correct: summing $1\\,dV$ across all tiny cubes in $E$ gives the volume of $E$.',
          'surface-area': 'Not quite: $dV$ measures 3D volume, not 2D surface area.',
          'line-length': 'Not quite: length comes from a 1D integral $\\int_C 1\\,ds$.',
        },
      },
      't9-parameter': {
        hint: 'Differentiate $(3t,4t)$ to get $\\mathbf r\'(t)=(3,4)$, then take its magnitude $\\sqrt{3^2+4^2}$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: '$\\mathbf r\'(t)=(3,4)$, so $\\|\\mathbf r\'(t)\\|=\\sqrt{3^2+4^2}=\\sqrt{9+16}=\\sqrt{25}=5$.',
            reexplainNodeId: 't9-parameter-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: $\\|(3,4)\\| = \\sqrt{3^2+4^2} = 5$.',
          incorrect: 'Not quite: compute $\\sqrt{3^2+4^2}=\\sqrt{25}=5$.',
        },
      },
      't9-bounds': {
        hint: 'Integrate the inner integral $\\int_0^2(x+2y)\\,dy$ treating $x$ as constant first, then integrate in $x$ from $0$ to $1$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: 'Inner integral: $[xy+y^2]_{y=0}^{y=2} = 2x+4$. Outer integral: $\\int_0^1 (2x+4)\\,dx = [x^2+4x]_0^1 = 1+4 = 5$.',
            reexplainNodeId: 't9-bounds-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: inner integral is $2x+4$, and $\\int_0^1(2x+4)\\,dx = 5$.',
          incorrect: 'Not quite: inner integral gives $2x+4$, then $\\int_0^1(2x+4)\\,dx=5$.',
        },
      },
      't9-volume': {
        hint: '$[0,1]^3$ is a unit cube of side length $1\\times 1\\times 1$.',
        outcomes: {
          correct: {},
          incorrect: {
            remediation: 'The region $[0,1]^3$ is a cube with width $1$, depth $1$, height $1$, so $\\int_0^1\\int_0^1\\int_0^1 1\\,dz\\,dy\\,dx = 1\\cdot 1\\cdot 1 = 1$.',
            reexplainNodeId: 't9-volume-reexplain',
          },
        },
        choiceExplanations: {
          correct: 'Correct: volume of the unit cube $[0,1]^3$ is $1$.',
          incorrect: 'Not quite: integrating $1$ over a $1\\times 1\\times 1$ cube gives its volume, $1$.',
        },
      },
    },
    extraNodes: [
      {
        id: 't9-curve-reexplain',
        kind: 'reexplain',
        conceptId: 'line-integral',
        title: 'Breaking it down: scalar $ds$ vs. oriented $d\\mathbf r$',
        explanation: 'A wire’s mass $\\int_C \\rho\\,ds$ does not care which end you start weighing from ($ds>0$). Work $\\int_C \\mathbf F\\cdot d\\mathbf r$ DOES care, because reversing direction reverses every step $d\\mathbf r$.',
        sections: [{ kind: 'concept', title: 'Sign rule', content: '$\\int_{-C}\\mathbf F\\cdot d\\mathbf r = -\\int_C \\mathbf F\\cdot d\\mathbf r$, whereas $\\int_{-C}f\\,ds = +\\int_C f\\,ds$.' }],
        example: 'Walking uphill gains $+mgh$ potential energy; walking the same path downhill gives $-mgh$.',
        question: {
          prompt: 'If $\\int_C \\mathbf F\\cdot d\\mathbf r = 12$, what is $\\int_{-C} \\mathbf F\\cdot d\\mathbf r$?',
          choices: [
            { id: 'neg12', text: '$-12$' },
            { id: 'pos12', text: '$+12$' },
          ],
        },
        outcomes: {
          neg12: { feedback: 'Right: reversing the oriented path negates the vector line integral.', conceptStatus: 'understood', nextNodeId: 't9-region' },
          pos12: { feedback: 'Because $d\\mathbf r$ flips direction on $-C$, the vector line integral becomes $-12$.', conceptStatus: 'needs_review', misconceptionId: 'line-integral-orientation', nextNodeId: 't9-region' },
        },
        choiceExplanations: {
          neg12: 'Correct: reversing orientation multiplies a vector line integral by $-1$.',
          pos12: 'Not quite: $+12$ would only stay positive for a scalar $ds$ integral.',
        },
      },
      {
        id: 't9-region-reexplain',
        kind: 'reexplain',
        conceptId: 'multiple-integral',
        title: 'Breaking it down: integrating $1$ measures the domain’s size',
        explanation: 'Match the dimension of the integral to what $\\int 1$ measures: 1D curve $\\to$ length, 2D region $\\to$ area, 3D solid $\\to$ volume.',
        sections: [{ kind: 'concept', title: 'Dimension ladder', content: '$\\int_C 1\\,ds=\\text{length}$, $\\iint_R 1\\,dA=\\text{area}$, $\\iiint_E 1\\,dV=\\text{volume}$.' }],
        example: 'If $R$ is a $3\\times 4$ rectangle, $\\iint_R 1\\,dA = 12$.',
        question: {
          prompt: 'What does $\\iint_R 1\\,dA$ represent for a flat region $R$?',
          choices: [
            { id: 'area', text: 'The area of $R$' },
            { id: 'volume', text: 'The volume of $R$' },
          ],
        },
        outcomes: {
          area: { feedback: 'Right: $dA$ is a 2D area element, so $\\iint_R 1\\,dA$ gives area.', conceptStatus: 'understood', nextNodeId: 't9-parameter' },
          volume: { feedback: '2D $dA$ gives area; 3D $dV$ gives volume.', conceptStatus: 'needs_review', misconceptionId: 'dimension-measure-confusion', nextNodeId: 't9-parameter' },
        },
        choiceExplanations: {
          area: 'Correct: double integral of $1$ over a planar region equals its area.',
          volume: 'Not quite: volume requires a triple integral with $dV$.',
        },
      },
      {
        id: 't9-parameter-reexplain',
        kind: 'reexplain',
        conceptId: 'line-integral-parameterization',
        title: 'Breaking it down: differentiate $\\mathbf r(t)$, then take Pythagoras',
        explanation: 'Speed $\\|\\mathbf r\'(t)\\|$ is the Euclidean length of the velocity vector $\\mathbf r\'(t)=(x\'(t),y\'(t))$: $\\sqrt{(x\'(t))^2+(y\'(t))^2}$.',
        sections: [{ kind: 'concept', title: 'Step-by-step', content: 'For $\\mathbf r(t)=(3t,4t)$, $x\'(t)=3$ and $y\'(t)=4$, a 3–4–5 right triangle!' }],
        example: 'For $\\mathbf r(t)=(6t,8t)$, speed is $\\sqrt{6^2+8^2}=10$.',
        question: {
          prompt: 'For $\\mathbf r(t)=(5t,12t)$, what is the speed $\\|\\mathbf r\'(t)\\|$?',
          answerType: 'numeric',
          numericAnswer: '13',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Right: $\\sqrt{5^2+12^2}=\\sqrt{169}=13$.', conceptStatus: 'understood', nextNodeId: 't9-bounds' },
          incorrect: { feedback: 'Compute $\\sqrt{5^2+12^2}=\\sqrt{25+144}=13$.', conceptStatus: 'needs_review', misconceptionId: 'vector-norm-error', nextNodeId: 't9-bounds' },
        },
        choiceExplanations: {
          correct: 'Correct: $5$-$12$-$13$ right triangle gives speed $13$.',
          incorrect: 'Not quite: $\\sqrt{5^2+12^2}=13$.',
        },
      },
      {
        id: 't9-bounds-reexplain',
        kind: 'reexplain',
        conceptId: 'double-integral-bounds',
        title: 'Breaking it down: work inside out in iterated integrals',
        explanation: 'In $\\int_0^1\\int_0^2 (x+2y)\\,dy\\,dx$, the inner integral is $dy$ from $0$ to $2$. Freeze $x$ just like in partial derivatives while integrating in $y$.',
        sections: [{ kind: 'concept', title: 'Inner then outer', content: 'Inner: $\\int_0^2(x+2y)\\,dy = [xy+y^2]_0^2 = 2x+4$. Outer: $\\int_0^1(2x+4)\\,dx = [x^2+4x]_0^1 = 5$.' }],
        example: 'Watch which variable belongs to which bounds: inner bounds match inner differential!',
        question: {
          prompt: 'Evaluate the inner integral $\\int_0^2 (x+2y)\\,dy$ at $x=1$.',
          answerType: 'numeric',
          numericAnswer: '6',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Right: $2(1)+4=6$.', conceptStatus: 'understood', nextNodeId: 't9-volume' },
          incorrect: { feedback: 'Plug $x=1$ into $2x+4$: $2(1)+4=6$.', conceptStatus: 'needs_review', misconceptionId: 'iterated-bounds-error', nextNodeId: 't9-volume' },
        },
        choiceExplanations: {
          correct: 'Correct: $[1\\cdot y + y^2]_0^2 = 2+4 = 6$.',
          incorrect: 'Not quite: $[y+y^2]_0^2 = 2+4 = 6$.',
        },
      },
      {
        id: 't9-volume-reexplain',
        kind: 'reexplain',
        conceptId: 'triple-integrals-applications',
        title: 'Breaking it down: box volume = width × depth × height',
        explanation: 'Integrating $1$ over a rectangular box $[a,b]\\times[c,d]\\times[p,q]$ simply multiplies the three side lengths: $(b-a)(d-c)(q-p)$.',
        sections: [{ kind: 'concept', title: 'Unit cube check', content: 'For $[0,1]^3$, each interval has length $1-0=1$, so volume is $1\\times 1\\times 1=1$.' }],
        example: 'Over $[0,2]\\times[0,3]\\times[0,1]$, $\\iiint 1\\,dV = 2\\times 3\\times 1 = 6$.',
        question: {
          prompt: 'What is $\\iiint_{[0,2]\\times[0,1]\\times[0,3]} 1\\,dV$?',
          answerType: 'numeric',
          numericAnswer: '6',
          numericTolerance: '0.0001',
        },
        outcomes: {
          correct: { feedback: 'Right: $2\\times 1\\times 3 = 6$.', conceptStatus: 'understood', nextNodeId: null },
          incorrect: { feedback: 'Multiply the three box dimensions: $2\\times 1\\times 3 = 6$.', conceptStatus: 'needs_review', misconceptionId: 'box-volume-error', nextNodeId: null },
        },
        choiceExplanations: {
          correct: 'Correct: $2\\times 1\\times 3 = 6$.',
          incorrect: 'Not quite: volume is $2\\cdot 1\\cdot 3 = 6$.',
        },
      },
    ],
  },
}
