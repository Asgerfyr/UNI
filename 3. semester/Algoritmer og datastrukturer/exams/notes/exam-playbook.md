# Exam playbook (DOA, 1 hour, 4 questions, ~20/30/20/30 %)

Typical set (2026 exam, re-exam, 2025, 2024): **Q1 linear structure + complexity (20-25 %)**, **Q2 BST/AVL (25-30 %)**, **Q3 modify a given algorithm: Prim, BFS, Dijkstra (20 %)**, **Q4 graphs: model, matrix vs list, BFS/Dijkstra/A*, pseudocode (30 %)**. Older exams add hashing, KMP, heap, recursion. "An approximate answer beats no algorithm."

## Attack plan per question type

**Complexity analysis of code** (snippets: `loop-analysis-patterns`, `how-to-answer-complexity`, `worked-analysis-2026-removeall`)
1. State the cost of each helper first (getNodeAt = O(n)). 2. Count the innermost step exactly (n(n-1)/2), then simplify. 3. Nested or called per iteration = multiply. 4. Give worst case AND the input that causes it; add best case if it differs. 5. Compare the alternative (restarting from head vs one pointer pass).

**Draw a structure step by step** (BST, AVL, heap, hash table, MST)
Number the steps, redraw the structure after EVERY insertion/deletion, write the key being handled. For AVL write balance factors, name the rotation (LL/LR/RR/RL). BST delete: say which case (leaf / one child / two children) and which replacement (inorder successor = min of right subtree, or predecessor). End with the height (edges!) and a one-line check (inorder is sorted; V-1 edges; no cycle).

**Modify an algorithm** (degree-limited Prim, blocked nodes / max k edges Dijkstra, bidirectional BFS)
Copy the given code, mark changed lines `(NEW)`. Say in one sentence what the idea is and what extra state you need (deg[], hops[], second queue). Walk through the small example from the task. Mention when it fails (no tree found) and that it is a heuristic if not optimal.

**Pseudocode for a data structure / algorithm** (snippets in the same style as the exam)
Signature, base case, main loop, return. Handle empty / single element / null / duplicates explicitly. Give complexity afterwards. If unsure of optimal: write a correct simple version first, then improve.

**Model / justify questions** (graph modelling, matrix vs list, BFS vs Dijkstra vs A*)
Nodes = ..., edges = ..., directed? (why), weights = ... (time/distance/cost). Matrix vs list: give V and E; sparse (maps, roads) -> list O(V+E). Algorithm choice: weighted? negative? coordinates for a heuristic? one goal or many? -> BFS / Dijkstra / A* with one-line trade-off each.

## What examiners reward
- Explicit definitions (height = edges on longest path; what n means; what a step is).
- Invariants / reasons: "inorder of a BST is sorted", "Dijkstra needs non-negative weights because a finalised vertex is never improved".
- Edge cases: empty, one element, duplicates, null, disconnected graph, unreachable goal.
- Best / worst / average stated, and the input that causes the worst case.
- A justification sentence for every answer, not only the result. Small examples that show it works.

## 10-line checklist before handing in
1. Every task answered (partial answer beats blank; approximate algorithm beats none).
2. Definitions and conventions stated (height, n, directed/undirected).
3. Complexity given with best/worst case and the reason.
4. Edge cases mentioned (empty, single, null, duplicates, disconnected).
5. Drawings: one picture per step, labels, final result clearly marked.
6. Pseudocode: indentation, base case, return value, no undefined helpers.
7. Modifications marked, with a short explanation of the idea.
8. Trade-offs named (time vs space, optimal vs fast, list vs matrix).
9. Numbers re-checked (heights, sums, order of insertion, tie-breaks).
10. Language: Danish or English, short sentences, answers labelled `Task a`, `Task b`.

## Time plan (60 min, ~20/30/20/30 %)
| Min | Do |
|---|---|
| 0-5 | Read the whole exam, ask the teachers about unclear tasks, mark easy parts |
| 5-17 | Q1 (20 %): complexity + linear structure, about 12 min |
| 17-35 | Q2 (30 %): tree drawings and explanation, about 18 min |
| 35-47 | Q3 (20 %): modify algorithm, about 12 min |
| 47-58 | Q4 (30 %): graphs; model + matrix/list + algorithm choice first (cheap points), pseudocode last |
| 58-60 | Skim for blank tasks and missing complexity statements |

Rules: skip a stuck task after ~3 min and come back; never leave a question blank; spend leftover time on the (Difficulty: High) tasks.

## Quick snippet pointers
`snip.py` topics: trees (`bst-delete`, `avl-rotations`, `bst-build-order`), graphs (`bfs`, `dijkstra`, `astar`, `graph-algorithm-choice`, `multi-goal-dijkstra`, `bidirectional-bfs`), mst (`prim-array`, `prim-degree-constrained`, `union-find`), design (`dp-*`, `greedy-template`), strings/complexity (`kmp-*`, `loop-analysis-patterns`, `recurrence-master-theorem`).
