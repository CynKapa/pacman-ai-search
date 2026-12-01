# Pacman AI: Search & Reinforcement Learning

My solutions to the two assignments of the **Artificial Intelligence** course (ΥΠ23, Department of Informatics and Telematics, Harokopio University). Both assignments use the **Pacman world** in **Python**:

- **Project 1: Search algorithms.** Pacman plans routes through mazes (DFS, BFS, UCS, A\*) and plays against ghosts (Minimax, Alpha-Beta, Expectimax).
- **Project 2: Reinforcement learning.** An agent solves known MDPs with Value Iteration and learns from experience with Q-learning and approximate Q-learning, in Gridworld and in Pacman.

> **Note:** This repository contains **only the files I wrote**, plus a PDF report for each project. The rest of the course framework (`pacman.py`, `game.py`, `util.py`, `gridworld.py`, `autograder.py`, the layouts, etc.) was provided by the instructor and is **not included**. To run the code, copy these files into the original `project_1` / `project_2` folders of the course.

---

## Table of contents

- [Repository structure](#repository-structure)
- [Project 1: Search algorithms](#project-1-search-algorithms)
  - [Graph search (search.py)](#graph-search-searchpy)
  - [Search problems and heuristics (searchAgents.py)](#search-problems-and-heuristics-searchagentspy)
  - [Adversarial search (multiAgents.py)](#adversarial-search-multiagentspy)
  - [Results](#results)
  - [Running project 1](#running-project-1)
- [Project 2: Reinforcement learning](#project-2-reinforcement-learning)
  - [Value Iteration (valueIterationAgents.py)](#value-iteration-valueiterationagentspy)
  - [Q-learning (qlearningAgents.py)](#q-learning-qlearningagentspy)
  - [Parameter analysis](#parameter-analysis)
  - [Running project 2](#running-project-2)
- [Requirements](#requirements)
- [Tech stack](#tech-stack)

---

## Repository structure

```
pacman-ai-search/
├── project1/
│   ├── search.py           # DFS, BFS, UCS, A*
│   ├── searchAgents.py     # CornersProblem, cornersHeuristic, foodHeuristic
│   ├── multiAgents.py      # Minimax, Alpha-Beta, Expectimax, evaluation function
│   └── report.pdf          # Answers to the report questions (in Greek)
├── project2/
│   ├── valueIterationAgents.py   # Value Iteration agent
│   ├── qlearningAgents.py        # Q-learning, Pacman Q-agent, Approximate Q-agent
│   └── report.pdf                # Answers to the report questions (in Greek)
└── README.md
```

---

## Project 1: Search algorithms

Goal: help Pacman find paths to specific locations, collect all the food efficiently and, when ghosts are present, eat all the dots while avoiding them.

### Graph search (`search.py`)

All four algorithms are **graph search**: every state is expanded at most once. Each search node is a pair `(state, path)`, where `path` is the list of actions from the start state to that state. Each function returns the list of actions that leads to the goal.

| Algorithm | Function | Frontier | Behaviour |
|---|---|---|---|
| Depth-First Search | `depthFirstSearch` | `util.Stack` | Goes as deep as possible first. Finds *a* solution fast, not necessarily the shortest. |
| Breadth-First Search | `breadthFirstSearch` | `util.Queue` | Explores level by level. Finds the path with the fewest steps. |
| Uniform Cost Search | `uniformCostSearch` | `util.PriorityQueue` (by path cost) | Expands the cheapest path first. Handles mazes where steps have different costs. |
| A\* | `aStarSearch` | `util.PriorityQueue` (by cost + heuristic) | Like UCS, but guided by a heuristic estimate of the remaining cost, so it expands fewer nodes. |

### Search problems and heuristics (`searchAgents.py`)

- **`CornersProblem`**: find the shortest path that visits all four corners of the maze. The state is `(position, (c1, c2, c3, c4))`, where each `ci` is `True` once that corner has been visited. This stores only what the problem needs. The goal is reached when all four flags are `True`.
- **`cornersHeuristic`**: starting from Pacman's position, it repeatedly moves to the **nearest unvisited corner** (Manhattan distance) and adds up those distances until no corners are left.
- **`foodHeuristic`** (for "eat all the dots"): returns the larger of two values:
  - the Manhattan distance from Pacman to the **farthest** remaining dot, and
  - the largest Manhattan distance **between two** remaining dots.

  Pacman has to reach both of these dots, so the estimate never exceeds the real remaining cost.

### Adversarial search (`multiAgents.py`)

Pacman is always agent `0` and the ghosts are agents `1, 2, …`. One level of depth means one move by Pacman and one move by **every** ghost. When the maximum depth is reached, the state is scored with `evaluationFunction`.

- **`MinimaxAgent`**: Pacman (MAX) assumes every ghost (MIN) plays the move that is worst for Pacman. Works with any number of ghosts.
- **`AlphaBetaAgent`**: Minimax with **alpha-beta pruning**. It skips branches that cannot change the result, which makes it faster. It prunes only on strict inequality (`v > β`, `v < α`), as the autograder requires.
- **`ExpectimaxAgent`**: the ghosts are treated as **random** (uniform over their legal moves), so their nodes return the **average** value instead of the minimum. When trapped, Pacman takes risks to escape, and on `trappedClassic` it wins about half the games, while Alpha-Beta always loses.
- **`betterEvaluationFunction`**: scores a game state as

  `game score + 10/(distance to nearest food + 1) + 5/(distance to nearest capsule + 1) + 200/distance for each scared ghost − 10/distance for each active ghost (−500 if touching one)`

  so Pacman heads for food and capsules, hunts scared ghosts and stays away from dangerous ones.

### Results

| Test | Nodes expanded |
|---|---|
| `bigMaze`, UCS | 620 |
| `bigMaze`, A\* (Manhattan) | 549 |
| `openMaze`, UCS | 682 |
| `openMaze`, A\* (Manhattan) | 535 |
| `trickySearch`, UCS | 16,688 |
| `trickySearch`, A\* with `foodHeuristic` | **8,763** |

### Running project 1

Copy `search.py`, `searchAgents.py` and `multiAgents.py` into the course's `project_1` folder, then run from inside it:

```bash
# Search algorithms
python pacman.py -l mediumMaze -p SearchAgent -a fn=dfs
python pacman.py -l bigMaze -z .5 -p SearchAgent -a fn=bfs
python pacman.py -l mediumDottedMaze -p StayEastSearchAgent
python pacman.py -l bigMaze -z .5 -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic

# Corners and food problems
python pacman.py -l mediumCorners -p AStarCornersAgent -z 0.5
python pacman.py -l trickySearch -p AStarFoodSearchAgent

# Adversarial agents
python pacman.py -p MinimaxAgent -l trappedClassic -a depth=3
python pacman.py -p ExpectimaxAgent -l trappedClassic -a depth=3 -q -n 10
python pacman.py -p AlphaBetaAgent -a evalFn=better,depth=2 -l smallClassic

# Autograder (add --no-graphics to run faster)
python autograder.py -q q8
```

---

## Project 2: Reinforcement learning

### Value Iteration (`valueIterationAgents.py`)

`ValueIterationAgent` is a **planning** agent. It knows the whole MDP (transition probabilities and rewards) and computes the value of every state before it acts, using the Bellman update:

```
V_{k+1}(s) = max_a  Σ_{s'} T(s, a, s') · [ R(s, a, s') + γ · V_k(s') ]
```

- Each iteration builds a **new** `util.Counter` from the previous values (batch update, no in-place changes).
- States with no legal actions (terminal states) get value `0`.
- `computeQValueFromValues` computes Q(s, a) from the stored values, and `computeActionFromValues` returns the action with the highest Q-value (`None` in terminal states).

### Q-learning (`qlearningAgents.py`)

- **`QLearningAgent`**: does not know the MDP. It learns from experience, updating its Q-values (stored in a `util.Counter`) after every transition:

  ```
  Q(s, a) ← Q(s, a) + α · [ r + γ · max_a' Q(s', a') − Q(s, a) ]
  ```

  All Q-values are read through `getQValue`, so subclasses can replace how they are computed. Ties between equally good actions are broken randomly.
- **Epsilon-greedy exploration** (`getAction`): with probability ε it picks a random legal action, otherwise the best known one.
- **`PacmanQAgent`**: the same agent with Pacman defaults (ε = 0.05, γ = 0.8, α = 0.2). It trains for a number of games and then plays with learning and exploration turned off.
- **`ApproximateQAgent`**: instead of a table with every state, it learns **weights on features** (e.g. distance to food, nearby ghosts), so it generalises to states it has never seen:

  ```
  Q(s, a) = Σ_i f_i(s, a) · w_i
  w_i ← w_i + α · difference · f_i(s, a)
  difference = r + γ · max_a' Q(s', a') − Q(s, a)
  ```

  With the `SimpleExtractor` it learns to win on `mediumGrid` and `mediumClassic` after only 50 training games.

### Parameter analysis

The report also answers the questions about parameters:

- **BridgeGrid:** with discount 0.9 and noise 0.2 the agent does not cross the bridge. Lowering the **noise to 0.016** makes the moves predictable enough for the optimal policy to cross it.
- **DiscountGrid policies** (discount / noise / living reward):

  | Desired policy | Discount | Noise | Living reward |
  |---|---|---|---|
  | Close exit (+1), risk the cliff | 0.3 | 0.01 | −0.02 |
  | Close exit (+1), avoid the cliff | 0.3 | 0.1 | −0.05 |
  | Distant exit (+10), risk the cliff | 0.9 | 0.01 | −0.05 |
  | Distant exit (+10), avoid the cliff | 0.9 | 0.2 | −0.03 |
  | Avoid both exits and the cliff | 0 | 0.2 | 0.9 |

- **Bridge crossing with Q-learning:** there is no ε and learning rate for which the optimal policy is learned with more than 99% probability in only 50 episodes.

### Running project 2

Copy `valueIterationAgents.py` and `qlearningAgents.py` into the course's `project_2` folder, then run from inside it:

```bash
# Value iteration
python gridworld.py -a value -i 100 -k 10
python gridworld.py -a value -i 100 -g BridgeGrid --discount 0.9 --noise 0.2

# Q-learning in Gridworld and the crawler robot
python gridworld.py -a q -k 100
python crawler.py

# Q-learning Pacman
python pacman.py -p PacmanQAgent -x 2000 -n 2010 -l smallGrid

# Approximate Q-learning
python pacman.py -p ApproximateQAgent -a extractor=SimpleExtractor -x 50 -n 60 -l mediumGrid

# Autograder
python autograder.py -q q1
```

---

## Requirements

- **Python 3.6 or newer**
- The course framework files for each project (not included in this repository)
- No external libraries. The graphics use `tkinter`, which ships with Python.

## Tech stack

- **Language:** Python 3
- **Topics:** uninformed and informed search, heuristics (admissible and consistent), adversarial search, Markov decision processes, reinforcement learning
- **Framework:** the Pacman AI projects as adapted for the course
