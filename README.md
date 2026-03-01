# 🎯 Tic Tac Toe AI Engine — Technical Design Document (TDD)

---

# 1. System Overview

## 1.1 Objective

Design and implement a deterministic, optimal Tic Tac Toe AI using adversarial search (Minimax) with clean architecture and strict separation of concerns.

The objective is not merely functional correctness but theoretical soundness and architectural rigor.

---

# 2. Formal Game Modeling

## 2.1 State Space

Each board configuration:

S ⊆ {X, O, ∅}^9

Constraints:

* |#X − #O| ≤ 1
* No further transitions from terminal states

Total theoretical states: 3^9 = 19,683
Reachable valid states ≈ 5,478

---

## 2.2 Action Function

For state s:

A(s) = { i | cell_i == ∅ }

---

## 2.3 Transition Function

T(s, a) → s'

Deterministic state transition.

---

## 2.4 Utility Function

U(s) =
+1 if AI wins
-1 if opponent wins
0 if draw

Zero-sum utility.

---

# 3. Architectural Design

## 3.1 Layered Structure

Entities → Rules → Services → AI Engine

---

## 3.2 Entities

### Board

Responsibilities:

* Store 3×3 matrix
* Provide controlled mutation
* Prevent external direct access

Key Methods:

* getCell(int index)
* setCell(int index, Symbol symbol)
* cloneBoard()

Design Principle: Encapsulation

---

### GameState

Responsibilities:

* Hold Board reference
* Track current player
* Represent state snapshot

Design Decision: Treated as immutable during recursion.

---

## 3.3 Rules Layer

### MoveValidator

* Validates legal cell selection
* Ensures no overwrite
* Enforces turn correctness

---

## 3.4 Service Layer

### WinChecker

* Row evaluation
* Column evaluation
* Diagonal evaluation
* Detect terminal state

---

## 3.5 AI Engine

### MinimaxEngine

Core Recursion:

V(s) =
max_a V(T(s,a)) if maximizing
min_a V(T(s,a)) if minimizing

Responsibilities:

* Recursively evaluate children
* Propagate utility upward
* Return optimal move

---

# 4. Control Flow

1. User makes move
2. MoveValidator checks legality
3. GameState updated
4. WinChecker evaluates terminal state
5. If non-terminal → MinimaxEngine invoked
6. AI computes optimal move
7. Loop continues

---

# 5. Complexity Analysis

Time Complexity: O(b^d)
Space Complexity: O(d)

Where:

* b ≤ 9
* d ≤ 9

Worst-case nodes ≈ 362,880

---

# 6. Error Handling & Debug Log

## Infinite Recursion

Cause: Terminal check missing.
Resolution: Pre-recursion terminal validation.

## State Mutation Across Branches

Cause: Shared reference.
Resolution: Deep copy via cloneBoard().

## Incorrect Role Alternation

Cause: Maximizer/minimizer mismanagement.
Resolution: Boolean role flag.

---

# 7. Design Decisions and Justification

| Decision            | Justification                 |
| ------------------- | ----------------------------- |
| Minimax             | Exact optimal solution exists |
| Immutable GameState | Avoid recursion side effects  |
| Separate WinChecker | Single responsibility         |
| No global state     | Prevent hidden coupling       |

---

# 8. Research-Style Analysis

## 8.1 Game Theory Perspective

Tic Tac Toe is a solved game with known equilibrium resulting in draw under optimal play.

## 8.2 Graph Theory Perspective

Game tree forms a directed acyclic graph (DAG).

## 8.3 Algorithmic Perspective

Minimax performs depth-first traversal with backtracking.

---

# 9. Verification Strategy

* Unit testing of MoveValidator
* Unit testing of WinChecker
* Simulation testing of full game cycles
* Edge-case testing for near-terminal states

---

# 10. Future Research Extensions

* Alpha-Beta pruning
* Transposition tables
* Bitboard optimization
* Generalized NxN minimax
* Monte Carlo Tree Search

---

# 11. Conclusion

The implementation demonstrates how a formally defined mathematical problem can be transformed into a structured, maintainable AI system with provable optimal behavior.

This project serves as a foundational model for adversarial AI system design.
