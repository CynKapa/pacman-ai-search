# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect allowed moves and successor states
        allowedMoves = gameState.getAllowedActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in allowedMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return allowedMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessorState(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"
        return successorGameState.getScore()

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getAllowedActions(agentIndex):
        Returns a list of allowed actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessorState(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """

        def minimax(state, agentIndex, depth):

            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            numAgents = state.getNumAgents()

            # ---------------- MAX (Pacman) ----------------
            if agentIndex == 0:
                value = float('-inf')
                for action in state.getAllowedActions(agentIndex):
                    successor = state.generateSuccessorState(agentIndex, action)
                    value = max(value, minimax(successor, 1, depth))
                return value

            # ---------------- MIN (Ghosts) ----------------
            else:
                value = float('inf')
                nextAgent = agentIndex + 1


                if nextAgent == numAgents:
                    nextAgent = 0
                    nextDepth = depth + 1
                else:
                    nextDepth = depth

                for action in state.getAllowedActions(agentIndex):
                    successor = state.generateSuccessorState(agentIndex, action)
                    value = min(value, minimax(successor, nextAgent, nextDepth))
                return value

        bestValue = float('-inf')
        bestAction = None

        for action in gameState.getAllowedActions(0):
            successor = gameState.generateSuccessorState(0, action)
            value = minimax(successor, 1, 0)
            if value > bestValue:
                bestValue = value
                bestAction = action

        return bestAction

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """

        def minimax(state, agentIndex, depth, alpha, beta):

            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            numAgents = state.getNumAgents()

            # MAX (Pacman)
            if agentIndex == 0:
                value = float('-inf')
                for action in state.getAllowedActions(agentIndex):
                    successor = state.generateSuccessorState(agentIndex, action)
                    value = max(value, minimax(successor, 1, depth, alpha, beta))
                    if value > beta:  # prune if strictly greater
                        return value
                    alpha = max(alpha, value)
                return value

            # MIN (Ghosts)
            else:
                value = float('inf')
                nextAgent = agentIndex + 1
                nextDepth = depth

                if nextAgent == numAgents:  # last ghost, next is Pacman
                    nextAgent = 0
                    nextDepth += 1

                for action in state.getAllowedActions(agentIndex):
                    successor = state.generateSuccessorState(agentIndex, action)
                    value = min(value, minimax(successor, nextAgent, nextDepth, alpha, beta))
                    if value < alpha:  # prune if strictly less
                        return value
                    beta = min(beta, value)
                return value

            # best action for Pacman

        bestValue = float('-inf')
        bestAction = None
        alpha = float('-inf')
        beta = float('inf')

        for action in gameState.getAllowedActions(0):
            successor = gameState.generateSuccessorState(0, action)
            value = minimax(successor, 1, 0, alpha, beta)
            if value > bestValue:  # strictly greater
                bestValue = value
                bestAction = action
            alpha = max(alpha, bestValue)

        return bestAction


class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        allowed moves.
        """

        def expectimax(state, agentIndex, depth):
            # Terminal state or max depth reached
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            numAgents = state.getNumAgents()

            # MAX: Pacman
            if agentIndex == 0:
                value = float('-inf')
                for action in state.getAllowedActions(agentIndex):
                    successor = state.generateSuccessorState(agentIndex, action)
                    value = max(value, expectimax(successor, 1, depth))
                return value

            # EXP: Ghosts
            else:
                nextAgent = agentIndex + 1
                nextDepth = depth
                if nextAgent == numAgents:
                    nextAgent = 0
                    nextDepth += 1

                actions = state.getAllowedActions(agentIndex)
                if not actions:
                    return self.evaluationFunction(state)

                probability = 1.0 / len(actions)  # uniform probability
                value = 0
                for action in actions:
                    successor = state.generateSuccessorState(agentIndex, action)
                    value += probability * expectimax(successor, nextAgent, nextDepth)
                return value

        # Choose the action that maximizes expected value
        bestAction = None
        bestValue = float('-inf')

        for action in gameState.getAllowedActions(0):
            successor = gameState.generateSuccessorState(0, action)
            value = expectimax(successor, 1, 0)
            if value > bestValue:
                bestValue = value
                bestAction = action

        return bestAction

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """

    pacmanPos = currentGameState.getPacmanPosition()
    foodList = currentGameState.getFood().asList()
    capsules = currentGameState.getCapsules()
    ghostStates = currentGameState.getGhostStates()

    score = currentGameState.getScore()
    foodScore = 0
    ghostScore = 0
    capsuleScore = 0


    if foodList:
        minFoodDist = min([manhattanDistance(pacmanPos, food) for food in foodList])
        foodScore = 10 / (minFoodDist + 1)


    if capsules:
        minCapsuleDist = min([manhattanDistance(pacmanPos, cap) for cap in capsules])
        capsuleScore = 5 / (minCapsuleDist + 1)

    # --- Ghosts ---
    for ghost in ghostStates:
        ghostDist = manhattanDistance(pacmanPos, ghost.getPosition())
        if ghost.scaredTimer > 0:
            # scared ghosts
            if ghostDist > 0:
                ghostScore += 200 / ghostDist
        else:
            
            if ghostDist > 0:
                ghostScore -= 10 / ghostDist
            else:
                
                ghostScore -= 500


    return score + foodScore + capsuleScore + ghostScore

# Abbreviation
better = betterEvaluationFunction
