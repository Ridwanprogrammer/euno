import assert from 'node:assert/strict'
import test from 'node:test'
import {
  continueAfterFeedback,
  getChoiceOutcome,
  getConsecutiveIncorrectCount,
  getLessonProgress,
  getResponseHistory,
  submitAnswer,
  submitChoice,
} from './learningFlow.js'

const flow = {
  nodes: [
    {
      id: 'first',
      conceptId: 'concept-a',
      question: { choices: [{ id: 'right' }, { id: 'wrong' }] },
      outcomes: {
        right: { conceptStatus: 'understood', nextNodeId: 'last' },
        wrong: {
          conceptStatus: 'needs_review',
          misconceptionId: 'misread-rule',
          nextNodeId: 'first',
        },
      },
    },
    {
      id: 'last',
      conceptId: 'concept-b',
      question: { choices: [{ id: 'finish' }] },
      outcomes: {
        finish: { conceptStatus: 'understood', nextNodeId: null },
      },
    },
  ],
}

const initialSession = {
  current_node_id: 'first',
  responses: [],
  concept_states: {},
  misconceptions: [],
  pending_choice_id: '',
  is_completed: false,
}

const numericFlow = {
  nodes: [
    {
      id: 'numeric',
      conceptId: 'numeric-concept',
      question: {
        answerType: 'numeric',
        numericAnswer: '1.25',
        numericTolerance: '0.00001',
      },
      outcomes: {
        correct: { conceptStatus: 'understood', nextNodeId: null },
        incorrect: { conceptStatus: 'needs_review', nextNodeId: 'numeric' },
      },
    },
  ],
}

test('records a misconception and retries the same step after feedback', () => {
  const submitted = submitChoice(flow, initialSession, 'wrong')
  assert.equal(submitted.concept_states['concept-a'], 'needs_review')
  assert.deepEqual(submitted.misconceptions, ['misread-rule'])

  const retry = continueAfterFeedback(flow, submitted)
  assert.equal(retry.current_node_id, 'first')
  assert.equal(retry.pending_choice_id, '')
  assert.equal(retry.is_completed, false)
})

test('advances after a correct answer and completes only after the final answer', () => {
  const firstAnswer = submitChoice(flow, initialSession, 'right')
  const secondStep = continueAfterFeedback(flow, firstAnswer)
  assert.equal(secondStep.current_node_id, 'last')

  const finalAnswer = submitChoice(flow, secondStep, 'finish')
  const completed = continueAfterFeedback(flow, finalAnswer)
  assert.equal(completed.current_node_id, 'last')
  assert.equal(completed.is_completed, true)
})

test('rejects unknown answer ids instead of advancing with invalid state', () => {
  assert.throws(() => getChoiceOutcome(flow, 'first', 'unknown'), /Unknown answer/)
})

test('matches numeric responses and records the submitted value', () => {
  const numericSession = { ...initialSession, current_node_id: 'numeric' }
  const submitted = submitAnswer(numericFlow, numericSession, { answer: '1.250001' })
  assert.equal(submitted.responses[0].choiceId, 'correct')
  assert.equal(submitted.responses[0].answer, '1.250001')
  assert.equal(submitted.concept_states['numeric-concept'], 'understood')
})

test('routes incorrect numeric answers to feedback and rejects non-numeric text', () => {
  const numericSession = { ...initialSession, current_node_id: 'numeric' }
  const submitted = submitAnswer(numericFlow, numericSession, { answer: '2' })
  assert.equal(submitted.responses[0].choiceId, 'incorrect')
  assert.throws(
    () => submitAnswer(numericFlow, numericSession, { answer: '2 + .5' }),
    /valid number/
  )
})

const reexplainFlow = {
  startNodeId: 'q',
  nodes: [
    {
      id: 'q',
      conceptId: 'concept-a',
      kind: 'question',
      question: { choices: [{ id: 'right' }, { id: 'wrong' }] },
      outcomes: {
        right: { conceptStatus: 'understood', nextNodeId: 'last' },
        wrong: {
          conceptStatus: 'needs_review',
          nextNodeId: 'q',
          reexplainNodeId: 're',
        },
      },
    },
    {
      id: 're',
      kind: 'reexplain',
      conceptId: 'concept-a',
      question: { choices: [{ id: 'ok' }, { id: 'no' }] },
      outcomes: {
        ok: { conceptStatus: 'understood', nextNodeId: 'last' },
        no: { conceptStatus: 'needs_review', nextNodeId: 'last' },
      },
    },
    { id: 'last', conceptId: 'concept-b', question: { choices: [{ id: 'fin' }] }, outcomes: { fin: { conceptStatus: 'understood', nextNodeId: null } } },
  ],
}

test('routes an incorrect answer to a re-explanation follow-up, then forward', () => {
  const qSession = { ...initialSession, current_node_id: 'q' }
  const wrong = submitChoice(reexplainFlow, qSession, 'wrong')
  assert.equal(wrong.pending_choice_id, 'wrong')

  const toReexplain = continueAfterFeedback(reexplainFlow, wrong)
  assert.equal(toReexplain.current_node_id, 're')
  assert.equal(toReexplain.pending_choice_id, '')
  assert.equal(toReexplain.is_completed, false)

  const ok = submitChoice(reexplainFlow, toReexplain, 'ok')
  const forwarded = continueAfterFeedback(reexplainFlow, ok)
  assert.equal(forwarded.current_node_id, 'last')
})

test('still-struggling on re-explanation is not trapped', () => {
  const toReexplain = { ...initialSession, current_node_id: 're' }
  const no = submitChoice(reexplainFlow, toReexplain, 'no')
  const after = continueAfterFeedback(reexplainFlow, no)
  assert.equal(after.current_node_id, 'last')
  assert.equal(after.is_completed, false)
  assert.equal(after.concept_states['concept-a'], 'needs_review')
})

test('incorrect without re-explanation still retries the same step', () => {
  const submitted = submitChoice(flow, initialSession, 'wrong')
  const retry = continueAfterFeedback(flow, submitted)
  assert.equal(retry.current_node_id, 'first')
})

test('counts consecutive incorrect answers and resets after a correct response', () => {
  const firstWrong = submitChoice(flow, initialSession, 'wrong')
  assert.equal(getConsecutiveIncorrectCount(flow, firstWrong.responses), 1)

  const retry = continueAfterFeedback(flow, firstWrong)
  const secondWrong = submitChoice(flow, retry, 'wrong')
  assert.equal(getConsecutiveIncorrectCount(flow, secondWrong.responses), 2)

  const nextStep = continueAfterFeedback(flow, secondWrong)
  const correct = submitChoice(flow, nextStep, 'right')
  assert.equal(getConsecutiveIncorrectCount(flow, correct.responses), 0)
})

test('counts wrong answers across different concepts in the topic', () => {
  const crossConceptFlow = {
    nodes: [
      {
        id: 'first',
        conceptId: 'concept-a',
        question: { choices: [{ id: 'wrong' }] },
        outcomes: { wrong: { conceptStatus: 'needs_review', nextNodeId: 'second' } },
      },
      {
        id: 'second',
        conceptId: 'concept-b',
        question: { choices: [{ id: 'wrong' }] },
        outcomes: { wrong: { conceptStatus: 'needs_review', nextNodeId: 'third' } },
      },
      {
        id: 'third',
        conceptId: 'concept-c',
        question: { choices: [{ id: 'wrong' }] },
        outcomes: { wrong: { conceptStatus: 'needs_review', nextNodeId: null } },
      },
    ],
  }

  const responses = [
    { nodeId: 'first', choiceId: 'wrong' },
    { nodeId: 'second', choiceId: 'wrong' },
    { nodeId: 'third', choiceId: 'wrong' },
  ]

  assert.equal(getConsecutiveIncorrectCount(crossConceptFlow, []), 0)
  assert.equal(getConsecutiveIncorrectCount(crossConceptFlow, responses.slice(0, 1)), 1)
  assert.equal(getConsecutiveIncorrectCount(crossConceptFlow, responses.slice(0, 2)), 2)
  assert.equal(getConsecutiveIncorrectCount(crossConceptFlow, responses), 3)
})

test('returns response history in recorded branch order, including repeated attempts', () => {
  const responses = [
    { nodeId: 'q', choiceId: 'wrong' },
    { nodeId: 're', choiceId: 'no' },
  ]

  const history = getResponseHistory(reexplainFlow, responses)

  assert.deepEqual(history.map((entry) => entry.node.id), ['q', 're'])
  assert.deepEqual(history.map((entry) => entry.outcome.conceptStatus), ['needs_review', 'needs_review'])

  const repeated = getResponseHistory(flow, [
    { nodeId: 'first', choiceId: 'wrong' },
    { nodeId: 'first', choiceId: 'wrong' },
  ])
  assert.deepEqual(repeated.map((entry) => entry.node.id), ['first', 'first'])
})

test('lesson progress excludes remediation steps and maps them to the core lesson', () => {
  const inFollowUp = getLessonProgress(reexplainFlow, {
    ...initialSession,
    current_node_id: 're',
    responses: [{ nodeId: 'q', choiceId: 'wrong' }],
  })

  assert.deepEqual(
    inFollowUp.map(({ node, status, responseIndex }) => [node.id, status, responseIndex]),
    [
      ['q', 'current', 0],
      ['last', 'upcoming', null],
    ],
  )

  const afterFollowUp = getLessonProgress(reexplainFlow, {
    ...initialSession,
    current_node_id: 'last',
    responses: [
      { nodeId: 'q', choiceId: 'wrong' },
      { nodeId: 're', choiceId: 'no' },
    ],
  })
  assert.deepEqual(
    afterFollowUp.map(({ node, status, responseIndex }) => [node.id, status, responseIndex]),
    [
      ['q', 'covered', 0],
      ['last', 'current', null],
    ],
  )
})

test('completed lesson progress marks every core step covered', () => {
  const completed = getLessonProgress(reexplainFlow, {
    ...initialSession,
    current_node_id: 'last',
    responses: [
      { nodeId: 'q', choiceId: 'right' },
      { nodeId: 'last', choiceId: 'fin' },
    ],
    is_completed: true,
  })

  assert.deepEqual(completed.map(({ status }) => status), ['covered', 'covered'])
})
