export function getFlowNode(flow, nodeId) {
  const node = flow?.nodes?.find((candidate) => candidate.id === nodeId)
  if (!node) {
    throw new Error(`Unknown lesson step: ${nodeId}`)
  }
  return node
}

export function getChoiceOutcome(flow, nodeId, choiceId) {
  const node = getFlowNode(flow, nodeId)
  const outcome = node.outcomes?.[choiceId]
  const isNumericOutcome = node.question?.answerType === 'numeric'
    && ['correct', 'incorrect'].includes(choiceId)
  const isChoiceOutcome = node.question?.answerType !== 'numeric'
    && node.question?.choices?.some((choice) => choice.id === choiceId)
  if ((!isNumericOutcome && !isChoiceOutcome) || !outcome) {
    throw new Error(`Unknown answer "${choiceId}" for lesson step "${nodeId}"`)
  }
  return outcome
}

export function getConsecutiveIncorrectCount(flow, responses = []) {
  let count = 0

  for (let index = responses.length - 1; index >= 0; index -= 1) {
    const response = responses[index]
    const outcome = getChoiceOutcome(flow, response.nodeId, response.choiceId)
    if (outcome.conceptStatus !== 'needs_review') break
    count += 1
  }

  return count
}

export function getResponseHistory(flow, responses = []) {
  return responses.map((response, index) => {
    const node = getFlowNode(flow, response.nodeId)
    const outcome = getChoiceOutcome(flow, node.id, response.choiceId)
    const selectedChoice = node.question.answerType === 'numeric'
      ? null
      : node.question.choices.find((choice) => choice.id === response.choiceId)

    return { index, node, outcome, response, selectedChoice }
  })
}

export function getLessonProgress(flow, session) {
  const steps = flow.nodes.filter((node) => node.kind !== 'reexplain')
  if (steps.length === 0) return []

  const getStepIndex = (node) => {
    const nodeIndex = steps.findIndex((step) => step.id === node.id)
    if (nodeIndex >= 0) return nodeIndex
    return node.kind === 'reexplain'
      ? steps.findIndex((step) => step.conceptId === node.conceptId)
      : -1
  }

  const currentNode = getFlowNode(flow, session.current_node_id)
  let currentStepIndex = getStepIndex(currentNode)
  if (currentStepIndex < 0 && currentNode.kind === 'reexplain' && session.responses.length > 0) {
    const lastResponse = session.responses[session.responses.length - 1]
    const lastNode = getFlowNode(flow, lastResponse.nodeId)
    const outcome = getChoiceOutcome(flow, lastNode.id, lastResponse.choiceId)
    if (outcome.reexplainNodeId === currentNode.id) {
      currentStepIndex = getStepIndex(lastNode)
    }
  }
  if (currentStepIndex < 0) return []

  const responseIndexByStep = new Map()
  session.responses.forEach((response, responseIndex) => {
    const responseNode = getFlowNode(flow, response.nodeId)
    if (responseNode.kind === 'reexplain') return
    const stepIndex = getStepIndex(responseNode)
    if (stepIndex >= 0) responseIndexByStep.set(stepIndex, responseIndex)
  })

  return steps.map((node, index) => ({
    node,
    status: session.is_completed || index < currentStepIndex
      ? 'covered'
      : index === currentStepIndex
        ? 'current'
        : 'upcoming',
    responseIndex: responseIndexByStep.get(index) ?? null,
  }))
}

function getNumericOutcomeId(question, rawAnswer) {
  const value = Number(rawAnswer)
  const answerText = String(rawAnswer).trim()
  if (
    !/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/i.test(answerText)
    || !Number.isFinite(value)
    || answerText.length > 64
  ) {
    throw new Error('Enter a valid number before continuing.')
  }

  const expected = Number(question.numericAnswer)
  const tolerance = Number(question.numericTolerance ?? 1e-9)
  const difference = Math.abs(value - expected)
  return difference <= tolerance * Math.max(1, Math.abs(expected)) ? 'correct' : 'incorrect'
}

export function submitChoice(flow, session, choiceId) {
  const node = getFlowNode(flow, session.current_node_id)
  const outcome = getChoiceOutcome(flow, node.id, choiceId)
  const response = {
    nodeId: node.id,
    choiceId,
    ...(outcome.misconceptionId ? { misconceptionId: outcome.misconceptionId } : {}),
  }

  return {
    ...session,
    responses: [...session.responses, response],
    concept_states: {
      ...session.concept_states,
      [node.conceptId]: outcome.conceptStatus,
    },
    misconceptions: outcome.misconceptionId
      ? [...new Set([...session.misconceptions, outcome.misconceptionId])]
      : session.misconceptions,
    pending_choice_id: choiceId,
    is_completed: false,
  }
}

export function submitAnswer(flow, session, response) {
  const node = getFlowNode(flow, session.current_node_id)
  if (node.question?.answerType !== 'numeric') {
    return submitChoice(flow, session, response.choiceId)
  }

  const answer = String(response.answer ?? '').trim()
  const choiceId = getNumericOutcomeId(node.question, answer)
  const nextSession = submitChoice(flow, session, choiceId)
  nextSession.responses[nextSession.responses.length - 1].answer = answer
  return nextSession
}

export function continueAfterFeedback(flow, session) {
  if (!session.pending_choice_id) {
    throw new Error('Choose an answer before continuing.')
  }

  const node = getFlowNode(flow, session.current_node_id)
  const outcome = getChoiceOutcome(flow, node.id, session.pending_choice_id)

  let nextNodeId = outcome.nextNodeId
  if (outcome.conceptStatus === 'needs_review' && outcome.reexplainNodeId) {
    nextNodeId = outcome.reexplainNodeId
  }
  const isCompleted = nextNodeId === null

  return {
    ...session,
    current_node_id: isCompleted ? node.id : nextNodeId,
    pending_choice_id: '',
    is_completed: isCompleted,
  }
}
