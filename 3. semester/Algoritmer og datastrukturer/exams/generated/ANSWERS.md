# Answer templates (generated, do not edit)

Plain text for a Word/text answer. Words that are tab stops in VS Code (the parts to tailor) are shown as their default words. Math is LaTeX: `\[ ... \]` display, `\( ... \)` inline (`python tools/snip.py <name> --latex` prints only the math).

## Index

- **array**: array, definition and properties (`ans-array-definition-properties`); why array access by index is O(1) (`ans-array-index-access-o1`); why insert at the front of an array is O(n) (`ans-array-insert-front-on`); array vs linked list, when to choose which (`ans-array-vs-linked-list`)
- **circular buffer**: circular buffer (ring buffer) (`ans-circular-buffer`)
- **comparison**: choosing between hash table, BST, sorted array and heap (`ans-choose-hash-bst-sorted-array-heap`)
- **complexity**: amortized analysis with the aggregate method (`ans-amortized-aggregate-method`); amortized O(1) append in a doubling dynamic array (`ans-amortized-dynamic-array`); BST lookup is O(h), balanced vs degenerate (`ans-bst-lookup-height`); compare the growth of two functions (`ans-compare-growth-rates`); definition of Big-O (`ans-def-big-o`); definition of Omega (lower bound) (`ans-def-omega`); definition of Theta (tight bound) (`ans-def-theta`); dropping constants and lower-order terms (`ans-drop-constants-lower-terms`); explain why an operation is O(log n) (`ans-explain-why-o-log-n`); number of halvings until the size is 1 (`ans-halving-recursion-depth`); last element of a doubly linked list with tail is O(1) (`ans-linked-list-last-doubly`); last element of a singly linked list is O(n) (`ans-linked-list-last-singly`); why the base of the logarithm does not matter (`ans-log-base-irrelevant`); loop that doubles the variable is O(log n) (`ans-loop-doubling-log`); loop with early exit, worst case vs best case (`ans-loop-early-exit-worst-case`); loop that halves the variable is O(log n) (`ans-loop-halving-log`); nested loops with O(n) access inside is O(n^3) (`ans-loop-index-access-cubic`); linear loop with inner halving loop is O(n log n) (`ans-loop-inner-halving-nlogn`); triangular nested loop is O(n^2) (`ans-loop-triangular-series`); loop calling an O(n) helper is O(n^2) (`ans-loop-with-linear-helper`); nested loops with different sizes is O(n*m) (`ans-loops-independent-bounds`); two full nested loops are O(n^2) (`ans-nested-loops-quadratic`); prove f(n) = O(g(n)) with explicit constants (`ans-prove-big-o-constants`); prove f(n) is not O(g(n)) by contradiction (`ans-prove-not-big-o`); ranking common functions by growth rate (`ans-rank-growth-order`); recursion branching n, n-1, ... is O(n!) (`ans-recursion-factorial-nfac`); recursion with two calls of size n-1 is O(2^n) (`ans-recursion-tree-2n`); filtering in one pass is O(n) (`ans-removeall-copy-linear`); removing elements one at a time from an array is O(n^2) (`ans-removeall-shifting-quadratic`); sequential code blocks, the largest term wins (`ans-sequential-blocks`); single loop is O(n) (`ans-single-loop-linear`); space complexity and in-place (`ans-space-in-place`); space complexity of recursion is the stack depth (`ans-space-recursion-stack`); summary of operation costs for the core structures (`ans-structure-operation-complexity-summary`); argue Theta by combining an upper and a lower bound (`ans-theta-from-o-and-omega`); closing sentence for any complexity analysis (worst, best, average, space) (`ans-time-complexity-final-statement`); tree height, visiting all nodes vs one path vs stored height (`ans-tree-height-trap`); why constants are ignored in Big-O (`ans-why-ignore-constants`); short justification for O(1) (`ans-why-o1`); short justification for O(log n) (`ans-why-ologn`); short justification for O(n) (`ans-why-on`); worst, best and average case wording (`ans-worst-best-average-wording`)
- **deque**: deque (double-ended queue) (`ans-deque-definition`)
- **design**: divide and conquer template with recurrence (`ans-divide-conquer`); coin change (minimum number of coins) by dynamic programming (`ans-dp-coin-change`); edit distance (Levenshtein) by dynamic programming (`ans-dp-edit-distance`); 0/1 knapsack by dynamic programming, pseudo-polynomial time (`ans-dp-knapsack`); longest common subsequence (LCS) by dynamic programming (`ans-dp-lcs`); rod cutting by dynamic programming (`ans-dp-rod-cutting`); dynamic programming template (subproblem, recurrence, base case, order, time, space) (`ans-dp-template`); greedy algorithm and the exchange argument template (`ans-greedy-exchange`); travelling salesman brute force O(n!) and NP-hardness (`ans-tsp-np`)
- **dynamic array**: dynamic array push_back is amortized O(1) (geometric sum) (`ans-dynamic-array-amortized-push-back`); why growing by a constant amount is not O(1) amortized (`ans-dynamic-array-constant-growth`); dynamic array (vector), definition (`ans-dynamic-array-definition`)
- **general**: when unsure, state a correct simple solution first (`ans-approximate-fallback`); how to state assumptions explicitly (`ans-assumptions`); Danish version, state assumptions (`ans-assumptions-da`); why is this the best or worst case (`ans-best-worst-case`); formal definition of big-O, Omega and Theta (`ans-bigo-definition`); Danish version, compare two solutions (`ans-compare-da`); compare two solutions to the same problem (`ans-compare-solutions`); closing sentence for time and space complexity (`ans-complexity-closing`); Danish version, closing sentence for time and space complexity (`ans-complexity-closing-da`); how to derive a running time from loops (`ans-complexity-loops`); proof by contradiction (`ans-contradiction`); how to state a counterexample (`ans-counterexample`); Danish version, state a counterexample (`ans-counterexample-da`); definitions of algorithm, data structure and ADT (`ans-definitions-basic`); definitions of amortized, deterministic, recursion and iteration (`ans-definitions-concepts`); definitions of stable, in-place and comparison sort (`ans-definitions-sorting`); Danish version, describe an algorithm or structure (`ans-describe-da`); caption and explanation of a diagram (`ans-diagram-caption`); Danish version, draw and explain a figure (`ans-draw-da`); how to handle edge cases in a sentence (`ans-edge-cases`); greedy correctness by exchange argument (`ans-exchange-argument`); last-minute final check sentence list (`ans-final-check`); Danish version, final check before handing in (`ans-final-check-da`); proof by induction (recursive algorithm) (`ans-induction`); define input size and cost model (`ans-input-size-model`); Danish version, justify or argue (`ans-justify-da`); correctness proof with a loop invariant (`ans-loop-invariant`); Danish version, correctness with a loop invariant (`ans-loop-invariant-da`); justify that a bound is tight or an algorithm is optimal (`ans-optimal-tight`); Danish to English term phrase bank (`ans-phrase-bank-da`); pigeonhole principle argument (`ans-pigeonhole`); polynomial versus exponential running time (`ans-poly-exp`); how to introduce a pseudocode solution (`ans-pseudocode-open`); Danish version, introduce a pseudocode solution (`ans-pseudocode-open-da`); solving a recurrence for a recursive algorithm (`ans-recurrence`); argue that an algorithm terminates (`ans-termination`); trade-off statements (time vs space, simplicity vs speed) (`ans-tradeoff`); how to answer an 'argue' question (`ans-verb-argue`); how to answer a 'compare' question (`ans-verb-compare`); how to answer a 'describe' question (`ans-verb-describe`); how to answer a 'draw' question (`ans-verb-draw`); how to give an example (`ans-verb-example`); how to answer an 'explain' question (`ans-verb-explain`); how to answer a 'justify' question (`ans-verb-justify`); how to answer a 'prove' question (`ans-verb-prove`); how to answer 'what is the output / result' (`ans-verb-result`); how to answer a 'show' question (`ans-verb-show`); how to write a trace of an algorithm (`ans-verb-trace`); short correctness statement for a simple algorithm (`ans-why-correct-short`)
- **graphs**: compare BFS, Dijkstra, A* and Bellman-Ford and choose (`ans-algorithm-choice-shortest-path`); A* search, heuristic, admissible and consistent (`ans-astar`); Bellman-Ford idea, running time and negative cycle detection (`ans-bellman-ford`); BFS running time and space with the argument (`ans-bfs-complexity`); how breadth-first search works (`ans-bfs-how`); why BFS finds shortest paths in unweighted graphs (layer argument) (`ans-bfs-shortest-unweighted`); bidirectional BFS idea, correctness and gain (`ans-bidirectional-bfs`); find connected components (`ans-connected-components`); the cut property of minimum spanning trees (`ans-cut-property`); detect a cycle in a directed graph (`ans-cycle-detection-directed`); detect a cycle in an undirected graph (`ans-cycle-detection-undirected`); the cycle property of minimum spanning trees (`ans-cycle-property`); DFS running time and space with the argument (`ans-dfs-complexity`); DFS edge classification and what DFS is used for (`ans-dfs-edge-classification`); how depth-first search works (`ans-dfs-how`); Dijkstra running time with array, binary heap and Fibonacci heap (`ans-dijkstra-complexity`); Dijkstra correctness invariant (`ans-dijkstra-correctness`); Dijkstra's algorithm idea and assumptions (`ans-dijkstra-idea`); why Dijkstra fails with negative edge weights (counterexample) (`ans-dijkstra-negative`); Floyd-Warshall idea, recurrence and running time (`ans-floyd-warshall`); graph definitions (directed, weighted, simple, connected, cycle, DAG, degree) (`ans-graph-definitions`); model a map or network as a graph (`ans-graph-model-map`); sparse versus dense graphs and the maximum number of edges (`ans-graph-sparse-dense`); Kruskal's algorithm, correctness and running time (`ans-kruskal`); layered graph model for line changes (transfer penalties) (`ans-layered-graph-transfers`); choose list or matrix for a given graph, with numbers (`ans-matrix-or-list-choice`); adjacency list versus adjacency matrix (space and operations) (`ans-matrix-vs-list`); when is the minimum spanning tree unique (`ans-mst-unique`); visit several goals with repeated Dijkstra (greedy, not optimal) (`ans-multi-goal-greedy`); Prim's algorithm, correctness and running time (`ans-prim`); topological sort with DFS (reverse finish order) (`ans-toposort-dfs`); topological sort with Kahn's algorithm (`ans-toposort-kahn`); why a topological order exists only for a DAG (`ans-toposort-only-dag`); tree, forest and spanning tree definitions (`ans-tree-definition`); union-find with path compression and union by rank (`ans-union-find`)
- **hashing**: why a digit-sum hash function is bad (`ans-hash-bad-function-digit-sum`); deleting in open addressing with tombstones (`ans-hash-delete-tombstones`); double hashing (`ans-hash-double-hashing`); hash table lookup is expected O(1) but worst case O(n) (`ans-hash-expected-o1-worst-on`); properties of a good hash function (`ans-hash-function-properties`); linear probing and primary clustering (`ans-hash-linear-probing-clustering`); load factor and why it matters (`ans-hash-load-factor`); quadratic probing and secondary clustering (`ans-hash-quadratic-probing`); quadratic probing, prime size and half-full guarantee (`ans-hash-quadratic-probing-guarantee`); rehashing, when and what it costs (`ans-hash-rehashing-cost`); separate chaining (`ans-hash-separate-chaining`); hash table, definition and idea (`ans-hash-table-definition`)
- **heap**: heap stored in an array, index formulas (`ans-heap-array-indexing`); build-heap is O(n) (the sum argument) (`ans-heap-build-heap-on`); binary heap, definition and properties (`ans-heap-definition`); heap extract-min with sift-down (`ans-heap-extract-sift-down`); heap insert with sift-up (`ans-heap-insert-sift-up`); heapsort, correctness and complexity (`ans-heapsort`)
- **invariants**: invariants that show each structure is correct (`ans-structure-invariants`)
- **linked list**: doubly linked list, definition and costs (`ans-doubly-linked-list-definition`); why access by index in a linked list is O(n) (`ans-linked-list-index-access-on`); singly linked list, definition and operation costs (`ans-singly-linked-list-definition`); finding the last element, singly list vs doubly list with tail (`ans-singly-vs-doubly-list-last-element`)
- **priority queue**: priority queue, ADT and choice of implementation (`ans-priority-queue-implementations`)
- **queue**: why a plain array queue has O(n) dequeue and how to fix it (`ans-queue-array-dequeue-shift`); queue, definition and implementation (`ans-queue-definition`)
- **recurrence**: statement of the master theorem (`ans-master-theorem`); applying the master theorem to a recurrence (`ans-master-theorem-apply`); T(n) = 2T(n-1) + O(1) is O(2^n) (`ans-recurrence-2t-n-1`); T(n) = T(n/2) + O(1) is O(log n) (binary search) (`ans-recurrence-binary-search`); T(n) = T(n/2) + O(n) is O(n) (`ans-recurrence-halving-linear`); T(n) = 2T(n/2) + O(n) is O(n log n) (merge sort) (`ans-recurrence-merge-sort`); T(n) = T(n-1) + O(1) is O(n) (`ans-recurrence-t-n-1-const`); T(n) = T(n-1) + O(n) is O(n^2) (`ans-recurrence-t-n-1-linear`)
- **recursion**: prove a recursive algorithm correct by induction and argue termination (`ans-recursion-induction`)
- **sorting**: counting sort and radix sort with their conditions (`ans-sort-counting-radix`); heap sort running time and properties (`ans-sort-heap`); insertion sort correctness and running time (`ans-sort-insertion`); comparison sort lower bound Omega(n log n) with decision tree (`ans-sort-lower-bound`); merge sort running time, space and stability (`ans-sort-merge`); quicksort average case O(n log n) with random pivot (`ans-sort-quick-average`); quicksort worst and best case with the recurrence (`ans-sort-quick-worst`); selection sort and bubble sort running time and properties (`ans-sort-selection-bubble`); definitions of stable sort and in-place algorithm (`ans-stable-inplace`)
- **stack**: stack, definition and implementation (`ans-stack-definition`)
- **strings**: KMP string search idea and running time (`ans-kmp`)
- **trees**: AVL tree, definition and balance factor (`ans-avl-definition-balance-factor`); why AVL height is O(log n) (minimum nodes recurrence) (`ans-avl-height-log-n`); AVL insertion needs at most one rotation, deletion up to O(log n) (`ans-avl-insert-one-rotation-delete-log`); the four AVL rotation cases (LL, RR, LR, RL) (`ans-avl-rotations-four-cases`); AVL tree vs plain BST (`ans-avl-vs-bst`); binary search tree, definition and BST property (`ans-bst-definition-property`); BST delete, three cases with in-order successor (`ans-bst-delete-cases`); BST height in the best and worst case (`ans-bst-height-best-worst`); in-order traversal of a BST gives sorted order (`ans-bst-inorder-sorted`); how insertion order decides the BST shape (forced structure) (`ans-bst-insertion-order-shape`); BST search and insert (`ans-bst-search-insert`); why sorted insertion makes a BST degenerate (O(n)) (`ans-bst-sorted-insertion-degenerate`)

## array

### Answer: array, definition and properties (`ans-array-definition-properties`)

Prefixes: `ans-array-definition-properties`, `svar-array-definition-properties`, `txt-array-definition-properties`, `docx-array-definition-properties` ...

Aliases: svar array, answer static array, forklaring tabel, txt array, docx array, array definition

Use: Opening definition for any array question. Tailor element type, the example index and the operation list.

```text
An array is a fixed-size, contiguous block of memory that holds n elements of the same type (for example int). Element i is stored at address base + i * s, where s is the size of one element.

Key properties
- Access by index is O(1): one multiplication and one addition give the address, independent of n.
- The size is fixed when the array is created. Growing it means allocating a new array and copying.
- Elements are contiguous, so traversal is cache friendly.
- Inserting or deleting in the middle needs elements to be shifted, which costs O(n) in the worst case.
- Searching an unsorted array is O(n); in a sorted array binary search gives O(log n).

Space complexity: O(n) for n elements and no per-element overhead beyond the elements themselves.
```

### Answer: why array access by index is O(1) (`ans-array-index-access-o1`)

Prefixes: `ans-array-index-access-o1`, `svar-array-index-access-o1`, `txt-array-index-access-o1`, `docx-array-index-access-o1` ...

Aliases: svar array adgang, answer random access, forklaring indeksering, txt array access, docx array access

Use: Short justification of constant-time indexing. Tailor the array name.

```text
Access A[i] in the array A takes O(1) time in the best, average and worst case.

Why: the elements are stored contiguously and all have the same size s. The address of element i is
\[ address(i) = base + i \cdot s \]
This is one multiplication and one addition, and the memory is then read directly. The number of operations does not depend on the number of elements n, so the cost is constant.

Assumption: the index is valid (0 \le i < n); otherwise the access is an error.
```

### Answer: why insert at the front of an array is O(n) (`ans-array-insert-front-on`)

Prefixes: `ans-array-insert-front-on`, `svar-array-insert-front-on`, `txt-array-insert-front-on`, `docx-array-insert-front-on` ...

Aliases: svar array indsaet forrest, answer insert at front array, forklaring indsaettelse tabel, txt array insert, docx array insert, shift elements

Use: Use for insert/delete at front or in the middle of an array or vector. Replace front with the index asked for.

```text
Inserting an element at the front (index 0) of an array that holds n elements is O(n) in the worst case.

Why: index 0 is occupied, so every existing element must move one position to the right to make room. This is done from the back: A[n] = A[n-1], A[n-1] = A[n-2], and so on until A[1] = A[0]. Then the new value is written at A[0].

Step-by-step: the number of shifts is n. Each shift is one constant-time assignment, so the total is
\[ n \cdot O(1) = O(n) \]
For an insertion at index i, the elements i, ..., n-1 move, which is n - i shifts. Inserting at the back needs no shifts (O(1) if there is spare capacity), and the average over random positions is about n/2 shifts, which is still O(n).

Assumption: there is free capacity; otherwise the array must also be reallocated, which costs a further O(n).
Deleting at the front is symmetric: the n - 1 remaining elements move one step left, so O(n).
```

### Answer: array vs linked list, when to choose which (`ans-array-vs-linked-list`)

Prefixes: `ans-array-vs-linked-list`, `svar-array-vs-linked-list`, `txt-array-vs-linked-list`, `docx-array-vs-linked-list` ...

Aliases: svar array eller liste, answer array versus linked list, forklaring tabel vs liste, txt array vs list, docx array vs list, compare linear structures

Use: Trade-off answer in prose. Tailor which operation the scenario uses most.

```text
Choose the structure because the dominant operation in this scenario is access by index / insertion at the front / appending.

Array or dynamic array
- Access by index is O(1) and the elements are contiguous, which is cache friendly.
- Insert or delete at the front or in the middle is O(n) because of shifting; appending is amortized O(1).
- Little memory overhead: no pointers.

Linked list
- Insert or delete at the front is O(1); insert or delete next to a node we already hold a pointer to is O(1).
- Access by index or search is O(n) because the list must be walked.
- One or two extra pointers per node, and poor cache behaviour because nodes are scattered.

Conclusion: use an array when we read by index often and mostly append; use a linked list when we insert or remove often at known positions (the ends, or via iterators) and rarely read by index. Both need O(n) space.
```

## circular buffer

### Answer: circular buffer (ring buffer) (`ans-circular-buffer`)

Prefixes: `ans-circular-buffer`, `svar-circular-buffer`, `txt-circular-buffer`, `docx-circular-buffer` ...

Aliases: svar cirkulaer buffer, answer ring buffer, forklaring ringbuffer, txt circular buffer, docx circular buffer, circular queue

Use: Definition, index formulas and full/empty detection. Tailor the capacity symbol.

```text
A circular buffer is a fixed-capacity array of size c used as if its end were connected to its start. It stores the index head of the front element and the number of elements size. Indices wrap around with the modulo operator.

Index formulas
\[ back = (head + size) mod c \]
\[ A[(head + i) mod c] \]
enqueue writes at the back index and increases size; dequeue reads A[head], sets head = (head + 1) mod c and decreases size. The buffer is empty when size = 0 and full when size = c. Keeping size explicitly avoids the ambiguity between full and empty when only head and tail indices are used.

Cost: enqueue and dequeue are O(1) worst case, with no shifting. Space is O(c). If the buffer is full, either the new element is rejected or overwrites the oldest, or the buffer is reallocated with a larger capacity (O(n) for that call, amortized O(1) with doubling).
```

## comparison

### Answer: choosing between hash table, BST, sorted array and heap (`ans-choose-hash-bst-sorted-array-heap`)

Prefixes: `ans-choose-hash-bst-sorted-array-heap`, `svar-choose-hash-bst-sorted-array-heap`, `txt-choose-hash-bst-sorted-array-heap`, `docx-choose-hash-bst-sorted-array-heap` ...

Aliases: svar vaelg datastruktur, answer choose data structure, forklaring hash eller bst, txt choose structure, docx choose structure, hash vs bst, compare structures

Use: Decision paragraph by required operations. Tailor with the concrete requirement of the task.

```text
The choice depends on which operations are needed most. For this scenario the main operation is lookup by key, so I choose a hash table.

Hash table: search, insert and delete in O(1) expected (O(n) worst case). No order, so minimum, successor and range queries cost O(n). Choose it for pure lookups by key.

Balanced BST (AVL): search, insert and delete in O(log n) worst case, and the keys are kept ordered: minimum, maximum, successor and range queries are efficient, and an in-order traversal gives the keys sorted in O(n). Choose it when order or guaranteed worst-case time is needed.

Sorted array: binary search in O(log n) and compact, cache friendly memory, but insert and delete are O(n) because of shifting. Choose it when the data is mostly static.

Binary heap: find-min in O(1), insert and remove-min in O(log n), but arbitrary search is O(n) and the data is not sorted. Choose it when only the smallest (or largest) element is needed repeatedly, as in a priority queue.

Space is O(n) for all four.
```

## complexity

### Answer: amortized analysis with the aggregate method (`ans-amortized-aggregate-method`)

Prefixes: `ans-amortized-aggregate-method`, `svar-amortized-aggregate-method`, `txt-amortized-aggregate-method`, `docx-amortized-aggregate-method` ...

Aliases: svar aggregate method, answer amortised cost general, forklaring aggregat metode, txt aggregate, docx aggregate, amortized vs worst case

Use: General wording for any amortized claim. Replace the operation and the total cost bound.

```text
The amortized cost of an operation is O(1). In the aggregate method we bound the total cost of any sequence of n operations and divide by n.
Step-by-step: let T(n) be the total cost of n operations starting from an empty data structure. Most operations are cheap, costing O(1). A few operations are expensive, costing O(n), but they are rare: the expensive resize happens only when the size reaches a power of two. Summing the cost of all operations gives T(n) \le 3n. The amortized cost per operation is
\[ \frac{T(n)}{n} \le 3 \]
which is O(1).
Note that the amortized bound is a worst-case guarantee over a sequence of operations, and a single operation may still be slow.
```

### Answer: amortized O(1) append in a doubling dynamic array (`ans-amortized-dynamic-array`)

Prefixes: `ans-amortized-dynamic-array`, `svar-amortized-dynamic-array`, `txt-amortized-dynamic-array`, `docx-amortized-dynamic-array` ...

Aliases: svar amortized dynamic array, answer vector push back amortized, forklaring amortiseret fordobling, txt amortized, docx amortized, array doubling geometric sum

Use: Use for ArrayList/vector push_back with capacity doubling. Tailor the starting capacity if the question gives one.

```text
The amortized time of an append is O(1), although a single append can cost O(n) in the worst case. Assume the array starts with capacity 1 and doubles its capacity when it is full, copying all elements to the new array.
Step-by-step (aggregate method): consider n appends in a row. Each append writes one element, costing 1, which is n in total. A resize happens when the array holds 1, 2, 4, 8, ..., 2^k elements, where 2^k < n, and costs 2^k copies. The total copying cost is
\[ 1 + 2 + 4 + \dots + 2^k = 2^{k+1} - 1 < 2n \]
This is a geometric series dominated by its last term. The total cost of n appends is therefore less than n + 2n = 3n, and the cost per append is
\[ \frac{3n}{n} = 3 = O(1) \]
So the worst case of one append is O(n), but the amortized cost over any sequence is O(1). Amortized is not average-case: it is a guarantee for every sequence of operations, with no probability involved. Space complexity: O(n).
```

### Answer: BST lookup is O(h), balanced vs degenerate (`ans-bst-lookup-height`)

Prefixes: `ans-bst-lookup-height`, `svar-bst-lookup-height`, `txt-bst-lookup-height`, `docx-bst-lookup-height` ...

Aliases: svar bst lookup complexity, answer binary search tree search, forklaring bst soegning kompleksitet, txt bstlookup, docx bstlookup, unbalanced bst worst case

Use: Use when asked for the worst case of lookup/insert/delete in a BST, possibly with a given tree shape.

```text
The worst-case time complexity of a lookup in a binary search tree with n = the number of nodes nodes is O(h), where h is the height of the tree.
Reasoning: at each node the search compares the key with the node and continues in exactly one subtree, using constant work per node. The search follows a single path from the root and ends at the latest at a leaf, so it visits at most h + 1 nodes.
The height depends on the shape of the tree:
- Balanced (for example AVL, or a perfectly balanced tree): h = \Theta(\log n), so the lookup is O(\log n).
- Degenerate (for example keys inserted in sorted order, so the tree is a chain): h = n - 1, so the lookup is O(n).
For this tree, the shape given in the question, we have h = n-1, so the worst case is O(n). Insertion and deletion follow one path in the same way and are also O(h).
```

### Answer: compare the growth of two functions (`ans-compare-growth-rates`)

Prefixes: `ans-compare-growth-rates`, `svar-compare-growth-rates`, `txt-compare-growth-rates`, `docx-compare-growth-rates` ...

Aliases: svar compare growth, answer n log n vs n squared, forklaring sammenlign vaekst, txt compare, docx compare, which grows faster

Use: Divide both functions by their common factor, or use the limit of the ratio. Example: n log n versus n^2.

```text
n^2 grows faster than n \log n, so n \log n = O(n^2) but n^2 is not O(n \log n).
Step-by-step: divide both functions by their common factor n. We compare \log n with n. Since \log n \le n for all n \ge 1, we get
\[ n \log n \le n^2 \quad \text{for all } n \ge 1 \]
which gives O with c = 1 and n_0 = 1. For the other direction we use the limit of the ratio:
\[ \lim_{n \rightarrow \infty} \frac{n^2}{n \log n} = \lim_{n \rightarrow \infty} \frac{n}{\log n} = \infty \]
The ratio is unbounded, so no constant c can make n^2 \le c \cdot n \log n for all large n.
```

### Answer: definition of Big-O (`ans-def-big-o`)

Prefixes: `ans-def-big-o`, `svar-def-big-o`, `txt-def-big-o`, `docx-def-big-o` ...

Aliases: svar big o definition, answer big oh definition, forklaring upper bound, txt bigo, docx bigo, definition of O notation

Use: Use when asked what O(g(n)) means or to justify a claim f(n) = O(g(n)). Tailor f, g and the constants.

```text
Definition (Big-O). Let f(n) and g(n) be functions from the natural numbers to the non-negative reals, where n = the input size. We write f(n) = O(g(n)) if there exist constants c > 0 and n_0 such that
\[ f(n) \le c \cdot g(n) \quad \text{for all } n \ge n_0 \]
In words: from some input size n_0 and onwards, f grows at most as fast as g, up to a constant factor c. Big-O is therefore an asymptotic upper bound.
Example: 3n^2+5n+2 = O(n^2), because it is at most 10 \cdot n^2 for all n \ge 1.
Note that Big-O only says "at most"; it does not say the bound is tight. A tight bound is written with Theta.
```

### Answer: definition of Omega (lower bound) (`ans-def-omega`)

Prefixes: `ans-def-omega`, `svar-def-omega`, `txt-def-omega`, `docx-def-omega` ...

Aliases: svar omega definition, answer big omega definition, forklaring lower bound, txt omega, docx omega, definition of Omega notation

Use: Use when asked for a lower bound or the meaning of Omega. Remember Omega is not the same as best case.

```text
Definition (Omega). Let f(n) and g(n) be non-negative functions, where n = the input size. We write f(n) = \Omega(g(n)) if there exist constants c > 0 and n_0 such that
\[ f(n) \ge c \cdot g(n) \quad \text{for all } n \ge n_0 \]
In words: from n_0 and onwards, f grows at least as fast as g, up to a constant factor. Omega is an asymptotic lower bound.
Example: 3n^2+5n+2 = \Omega(n^2), because it is at least 3 \cdot n^2 for all n \ge 1.
Omega is a statement about a function, not about a case: we can give an Omega bound for the worst case, the best case or the average case of an algorithm.
```

### Answer: definition of Theta (tight bound) (`ans-def-theta`)

Prefixes: `ans-def-theta`, `svar-def-theta`, `txt-def-theta`, `docx-def-theta` ...

Aliases: svar theta definition, answer big theta definition, forklaring tight bound, txt theta, docx theta, definition of Theta notation

Use: Use when asked what Theta means or to claim a tight bound. Show both the O and the Omega part.

```text
Definition (Theta). We write f(n) = \Theta(g(n)) if there exist constants c_1 > 0, c_2 > 0 and n_0 such that
\[ c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n) \quad \text{for all } n \ge n_0 \]
Equivalently, f(n) = \Theta(g(n)) exactly when both f(n) = O(g(n)) and f(n) = \Omega(g(n)). So Theta is a tight bound: f and g grow at the same rate up to constant factors.
Example: 3n^2+5n+2 = \Theta(n^2), because 3 \cdot n^2 \le 3n^2+5n+2 \le 10 \cdot n^2 for all n \ge 1.
```

### Answer: dropping constants and lower-order terms (`ans-drop-constants-lower-terms`)

Prefixes: `ans-drop-constants-lower-terms`, `svar-drop-constants-lower-terms`, `txt-drop-constants-lower-terms`, `docx-drop-constants-lower-terms` ...

Aliases: svar drop constants, answer simplify bigo, forklaring konstanter lavere led, txt simplify, docx simplify, highest order term

Use: Use as the last step of an operation count. Replace the polynomial and the dominant term.

```text
The exact number of operations is
\[ T(n) = 3n^2+5n+2 \]
where n = the input size. For large n the term with the highest growth rate dominates the sum: the lower-order terms 5n+2 are at most a constant times n^2 when n \ge 1, so they cannot change the growth rate.
We also drop the constant factor 3, because Big-O and Theta are defined up to a constant factor.
Therefore T(n) = \Theta(n^2).
```

### Answer: explain why an operation is O(log n) (`ans-explain-why-o-log-n`)

Prefixes: `ans-explain-why-o-log-n`, `svar-explain-why-o-log-n`, `txt-explain-why-o-log-n`, `docx-explain-why-o-log-n` ...

Aliases: svar hvorfor log n, answer why logarithmic, forklaring logaritmisk tid, txt why log n, docx why log n, halving argument

Use: General template for logarithmic claims: choose the halving version or the path-length version.

```text
The operation search in a balanced BST takes O(log n) time in the worst case.

Reason (path version): the operation follows one path from the root to a leaf and spends O(1) time at each node. The tree has n nodes and is balanced, so its height h satisfies n \ge 2^{\lfloor h/2 \rfloor} (and for a complete tree h = \lfloor \log_2 n \rfloor). Hence the path has O(log n) nodes and the total cost is
\[ O(h) \cdot O(1) = O(\log n) \]

Reason (halving version): in every step the remaining problem size is at most halved, from n to n/2 to n/4 and so on. After k steps the size is n / 2^k, which is 1 when
\[ k = \log_2 n \]
so there are at most \lceil \log_2 n \rceil steps with O(1) work each.

Assumption: the structure is balanced (an AVL tree, a heap, a sorted array for binary search). In an unbalanced BST the same operation is O(n) in the worst case. The base of the logarithm does not matter in Big-O, as logarithms of different bases differ by a constant factor.
```

### Answer: number of halvings until the size is 1 (`ans-halving-recursion-depth`)

Prefixes: `ans-halving-recursion-depth`, `svar-halving-recursion-depth`, `txt-halving-recursion-depth`, `docx-halving-recursion-depth` ...

Aliases: svar number of halvings, answer depth of halving recursion, forklaring antal halveringer, txt halvings, docx halvings, why log2 n levels

Use: A reusable lemma for the number of levels in merge sort, binary search and balanced trees.

```text
Starting from size n = the input size and halving the size in each step, the size after k steps is
\[ \frac{n}{2^k} \]
The size becomes at most 1 when
\[ 2^k \ge n \quad \Leftrightarrow \quad k \ge \log_2 n \]
so the number of halvings is \lceil \log_2 n \rceil, that is \Theta(\log n). This is the depth of the recursion in merge sort and binary search, and the height of a perfectly balanced binary tree with n nodes. Example: for n = 1024 we need 10 halvings, since 1024 = 2^{10}.
```

### Answer: last element of a doubly linked list with tail is O(1) (`ans-linked-list-last-doubly`)

Prefixes: `ans-linked-list-last-doubly`, `svar-linked-list-last-doubly`, `txt-linked-list-last-doubly`, `docx-linked-list-last-doubly` ...

Aliases: svar doubly linked list last, answer tail pointer last element, forklaring dobbelt laenket liste sidste, txt lastdoubly, docx lastdoubly, getLast doubly linked

Use: Assumes the implementation keeps a tail (or a sentinel whose prev is the last node). Mention the assumption explicitly.

```text
Finding the last element in a doubly linked list takes O(1) time. We assume the implementation keeps a tail pointer (or a sentinel node whose prev pointer points to the last node).
Reasoning: the last node is reached directly through the tail pointer, in one step, independent of the number of nodes n. No traversal is needed.
Deleting the last element is also O(1): the node's prev pointer gives its predecessor, whose next pointer is set to null, and the tail pointer is moved back one step. In a singly linked list the same deletion is O(n), because the predecessor of the last node can only be found by walking from the head.
Space complexity: O(1).
```

### Answer: last element of a singly linked list is O(n) (`ans-linked-list-last-singly`)

Prefixes: `ans-linked-list-last-singly`, `svar-linked-list-last-singly`, `txt-linked-list-last-singly`, `docx-linked-list-last-singly` ...

Aliases: svar singly linked list last, answer find last node singly, forklaring enkelt laenket liste sidste, txt lastsingly, docx lastsingly, getLast singly linked

Use: Assumes only a head pointer. If the list keeps a tail pointer, reading the last element is O(1) but deleting it is still O(n).

```text
Finding the last element in a singly linked list that only has a head pointer takes O(n) time, where n = the number of nodes.
Reasoning: every node only points forward, so there is no direct access to the last node. We must start at the head and follow the next pointers until we reach a node whose next is null. This visits all n nodes and does constant work for each, which is \Theta(n) in the worst case and also in the best case (for a list of n nodes).
Space complexity: O(1), since only one traversal pointer is needed.
If the list has a tail pointer, reading the last element is O(1).
```

### Answer: why the base of the logarithm does not matter (`ans-log-base-irrelevant`)

Prefixes: `ans-log-base-irrelevant`, `svar-log-base-irrelevant`, `txt-log-base-irrelevant`, `docx-log-base-irrelevant` ...

Aliases: svar log base, answer logarithm base, forklaring logaritme base, txt logbase, docx logbase, log2 vs ln

Use: Use when writing O(log n) without a base. Change the two bases if the question mentions a specific one.

```text
We write O(log n) without a base because logarithms with different bases differ only by a constant factor. By the change-of-base rule,
\[ \log_{2} n = \frac{\log_{10} n}{\log_{10} 2} = \frac{1}{\log_{10} 2} \cdot \log_{10} n \]
and 1 / \log_{10} 2 is a constant that does not depend on n. Since constant factors are absorbed by the constant c in the definition of Big-O, we get
\[ \log_{2} n = \Theta(\log_{10} n) \]
So O(\log_2 n), O(\ln n) and O(\log_{10} n) are the same class.
```

### Answer: loop that doubles the variable is O(log n) (`ans-loop-doubling-log`)

Prefixes: `ans-loop-doubling-log`, `svar-loop-doubling-log`, `txt-loop-doubling-log`, `docx-loop-doubling-log` ...

Aliases: svar doubling loop, answer loop multiplies by two, forklaring fordobling logaritme, txt doubling, docx doubling, i times two loop

Use: Use for loops of the form i = 1; while i < n; i = 2*i (or any constant factor k > 1).

```text
The time complexity is O(\log n), where n = the upper bound of the loop. Assuming the loop is: i = 1; while i < n: constant-time body; i = i * 2.
Step-by-step: the values of i are 1, 2, 4, 8, ..., so after k iterations i = 2^k. The loop stops at the first k where
\[ 2^k \ge n \]
that is k = \lceil \log_2 n \rceil iterations. Each iteration costs constant time, so the total time is \Theta(\log n).
The same holds for any constant factor 2: the loop runs about \log_{2} n times, which differs from \log_2 n only by a constant factor.
Space complexity: O(1).
```

### Answer: loop with early exit, worst case vs best case (`ans-loop-early-exit-worst-case`)

Prefixes: `ans-loop-early-exit-worst-case`, `svar-loop-early-exit-worst-case`, `txt-loop-early-exit-worst-case`, `docx-loop-early-exit-worst-case` ...

Aliases: svar early exit loop, answer loop with break, forklaring tidlig afslutning, txt earlyexit, docx earlyexit, contains duplicates worst case

Use: Use when the question asks which input gives the worst case. Typical: search or duplicate check that returns as soon as it finds a match.

```text
The worst-case time complexity of the function is O(n), where n = the number of elements, and the best case is O(1).
The function returns early as soon as it finds a match.
Best case: the match is found in the first iteration, so only 1 iteration is executed.
Worst case: there is no match (or the match is last), so the loop never exits early and executes all of its iterations: n iterations of constant-time work, giving O(n).
For the worst case the question asks about the input, so we state it explicitly: there is no match (or the match is last). The complexity we quote for the algorithm is the worst case, O(n).
```

### Answer: loop that halves the variable is O(log n) (`ans-loop-halving-log`)

Prefixes: `ans-loop-halving-log`, `svar-loop-halving-log`, `txt-loop-halving-log`, `docx-loop-halving-log` ...

Aliases: svar halving loop, answer loop divides by two, forklaring halvering logaritme, txt halving, docx halving, log n loop

Use: Use for while loops where the variable is divided by 2 each iteration (binary search style). Change the start value if needed.

```text
The time complexity is O(\log n), where n = the starting value or input size. Assuming the loop is: i = n; while i \ge 1: constant-time body; i = i / 2 (integer division).
Step-by-step: after k iterations the variable has the value
\[ \frac{n}{2^k} \]
The loop stops when this value drops below 1, that is when 2^k > n, so k > \log_2 n. The number of iterations is therefore
\[ \lfloor \log_2 n \rfloor + 1 \]
Each iteration costs constant time, so the total is \Theta(\log n). The base of the logarithm is irrelevant for Big-O, since different bases differ only by a constant factor.
Space complexity: O(1).
```

### Answer: nested loops with O(n) access inside is O(n^3) (`ans-loop-index-access-cubic`)

Prefixes: `ans-loop-index-access-cubic`, `svar-loop-index-access-cubic`, `txt-loop-index-access-cubic`, `docx-loop-index-access-cubic` ...

Aliases: svar cubic loop, answer double loop with getNodeAt, forklaring kubisk loekke, txt cubic, docx cubic, contains duplicates linked list

Use: Typical for containsDuplicates on a linked list that uses get(i) in a double loop. Replace with an array and the result is O(n^2).

```text
The time complexity is O(n^3), where n = the number of elements. Assuming the algorithm has two nested loops over indices i and j, and compares get(i) with get(j) in the body.
Step-by-step: on a singly linked list the call get(k) costs O(n) in the worst case, because it walks k nodes from the head. The body does two such calls, which costs O(n). The body runs for each pair (i, j), that is O(n^2) times, so
\[ O(n^2) \cdot O(n) = O(n^3) \]
On an array-based list get(k) costs O(1), so the same algorithm is O(n^2). The cost therefore comes from the data structure and not from the loop structure.
Space complexity: O(1) extra space.
```

### Answer: linear loop with inner halving loop is O(n log n) (`ans-loop-inner-halving-nlogn`)

Prefixes: `ans-loop-inner-halving-nlogn`, `svar-loop-inner-halving-nlogn`, `txt-loop-inner-halving-nlogn`, `docx-loop-inner-halving-nlogn` ...

Aliases: svar n log n loop, answer loop with log inner, forklaring n log n loekke, txt nlogn, docx nlogn, outer n inner log

Use: Use when an outer loop of n iterations contains an independent loop that halves or doubles. If the inner bound depends on i, redo the sum.

```text
The time complexity is \Theta(n \log n), where n = the number of elements. Assuming the loops are: for i = 1 to n, and inside it j = n; while j \ge 1: constant-time body; j = j / 2.
Step-by-step: the inner loop halves j each time, so it runs
\[ \lfloor \log_2 n \rfloor + 1 \]
iterations, independent of i. The outer loop starts the inner loop n times, so the total number of body executions is
\[ n \cdot (\lfloor \log_2 n \rfloor + 1) \]
Keeping the highest-order term gives \Theta(n \log n). Space complexity: O(1).
```

### Answer: triangular nested loop is O(n^2) (`ans-loop-triangular-series`)

Prefixes: `ans-loop-triangular-series`, `svar-loop-triangular-series`, `txt-loop-triangular-series`, `docx-loop-triangular-series` ...

Aliases: svar triangular loop, answer double loop, forklaring dobbelt loekke, txt loop, docx loop, arithmetic series loop

Use: Use when the inner loop starts at i or i+1 (or ends at i). Tailor the loops and the number of iterations per i.

```text
The time complexity is \Theta(n^2), where n = the number of elements. Assuming the loops are: for i = 0 to n-1, and inside it for j = i to n-1, with a constant-time body.
Step-by-step: the inner loop runs fewer times in each iteration of the outer loop: i = 0 gives n iterations, i = 1 gives n-1, ..., i = n-1 gives 1.
Total operations:
\[ n + (n-1) + \dots + 1 = \sum_{k=1}^{n} k \]
Using the arithmetic series formula:
\[ \frac{n(n+1)}{2} \]
Simplified:
\[ \frac{n^2+n}{2} \]
We keep only the highest-order term and drop the constant factor 1/2, so the complexity is \Theta(n^2). Space complexity: O(1).
Note: if the inner loop starts at i+1 instead, the sum is (n-1)+(n-2)+\dots+0 = \frac{n(n-1)}{2}, which is also \Theta(n^2).
```

### Answer: loop calling an O(n) helper is O(n^2) (`ans-loop-with-linear-helper`)

Prefixes: `ans-loop-with-linear-helper`, `svar-loop-with-linear-helper`, `txt-loop-with-linear-helper`, `docx-loop-with-linear-helper` ...

Aliases: svar loop helper call, answer loop calls linear function, forklaring loekke kalder hjaelpefunktion, txt helper, docx helper, getNodeAt in loop

Use: Use for algorithms like a loop with getNodeAt(i) or contains() inside. Multiply the number of calls by the cost per call, and check whether the cost depends on i.

```text
The time complexity is O(n^2), where n = the number of elements. The algorithm has a loop that runs n times and calls getNodeAt(i) in each iteration. First we state the cost of the helper: getNodeAt(i) takes O(n) time in the worst case, because it walks from the head through up to n nodes.
Step-by-step: n iterations, each doing one call of cost O(n), give
\[ n \cdot O(n) = O(n^2) \]
A more precise count, if the call costs about i steps in iteration i, is
\[ \sum_{i=0}^{n-1} i = \frac{n(n-1)}{2} \]
which is also \Theta(n^2). The other work inside the loop is constant and does not change the result.
Space complexity: O(1).
Remark: with an array-based list the helper is O(1), and the same loop would be O(n).
```

### Answer: nested loops with different sizes is O(n*m) (`ans-loops-independent-bounds`)

Prefixes: `ans-loops-independent-bounds`, `svar-loops-independent-bounds`, `txt-loops-independent-bounds`, `docx-loops-independent-bounds` ...

Aliases: svar two sizes loop, answer loops n and m, forklaring to input stoerrelser, txt nm, docx nm, product of sizes

Use: Use when the two loops run over two different inputs. Do not write n^2 unless n = m.

```text
The time complexity is \Theta(n \cdot m), where n = the length of the first input and m = the length of the second input. Assuming the loops are: for i = 0 to n-1, and inside it for j = 0 to m-1, with a constant-time body.
Step-by-step: the inner loop runs m times for each of the n iterations of the outer loop, so the body executes
\[ n \cdot m \]
times. We cannot simplify this to n^2, because n and m are independent input sizes. If n = m the bound becomes \Theta(n^2).
Space complexity: O(1).
```

### Answer: two full nested loops are O(n^2) (`ans-nested-loops-quadratic`)

Prefixes: `ans-nested-loops-quadratic`, `svar-nested-loops-quadratic`, `txt-nested-loops-quadratic`, `docx-nested-loops-quadratic` ...

Aliases: svar nested loops, answer double loop quadratic, forklaring dobbelt loekke kvadratisk, txt nested, docx nested, n squared loop

Use: Use when both loops run over the full range 0..n-1 independently of each other.

```text
The time complexity is \Theta(n^2), where n = the number of elements. Assuming the loops are: for i = 0 to n-1, and inside it for j = 0 to n-1, with a constant-time body.
Step-by-step: the inner loop runs n times every time it is started, and the outer loop starts it n times. The body therefore executes
\[ n \cdot n = n^2 \]
times, each at constant cost. The total is c \cdot n^2 plus lower-order constant work, so the complexity is \Theta(n^2).
This is the same in the best and worst case, because neither loop ends early. If a break could end the inner loop early, the best case would be smaller, but the worst case is still O(n^2).
Space complexity: O(1) extra space.
```

### Answer: prove f(n) = O(g(n)) with explicit constants (`ans-prove-big-o-constants`)

Prefixes: `ans-prove-big-o-constants`, `svar-prove-big-o-constants`, `txt-prove-big-o-constants`, `docx-prove-big-o-constants` ...

Aliases: svar prove big o, answer show f is O of g, forklaring bevis stor o, txt proof, docx proof, find c and n0

Use: Typical exam: show 3n^2+5n+2 = O(n^2). Replace f and the coefficients; the trick is bounding each lower term by the leading power for n >= 1.

```text
Claim: 3n^2+5n+2 = O(n^2).
Proof: we must find constants c > 0 and n_0 such that 3n^2+5n+2 \le c \cdot n^2 for all n \ge n_0. Choose n_0 = 1. For n \ge 1 we have n \le n^2 and 1 \le n^2, therefore
\[ 3n^2+5n+2 \le 3n^2 + 5n^2 + 2n^2 = 10\,n^2 \]
So the definition is satisfied with c = 10 and n_0 = 1, hence 3n^2+5n+2 = O(n^2).
For the lower bound, 3n^2+5n+2 \ge 3\,n^2 for all n \ge 1, so the function is also \Omega(n^2) with c = 3, and therefore \Theta(n^2).
```

### Answer: prove f(n) is not O(g(n)) by contradiction (`ans-prove-not-big-o`)

Prefixes: `ans-prove-not-big-o`, `svar-prove-not-big-o`, `txt-prove-not-big-o`, `docx-prove-not-big-o` ...

Aliases: svar not big o proof, answer show not upper bound, forklaring bevis ikke stor o, txt notbigo, docx notbigo, n squared not O of n

Use: Use for claims such as n^2 is not O(n). Replace the two functions and pick n larger than max(n0, c).

```text
Claim: n^2 is not O(n).
Proof by contradiction: assume n^2 = O(n). Then there are constants c > 0 and n_0 such that
\[ n^2 \le c \cdot n \quad \text{for all } n \ge n_0 \]
Dividing both sides by n (which is positive) gives n \le c for all n \ge n_0. But this is false for n = \max(n_0, \lceil c \rceil + 1), since then n > c. This contradicts the assumption, so n^2 is not O(n).
```

### Answer: ranking common functions by growth rate (`ans-rank-growth-order`)

Prefixes: `ans-rank-growth-order`, `svar-rank-growth-order`, `txt-rank-growth-order`, `docx-rank-growth-order` ...

Aliases: svar rank functions, answer order of growth, forklaring rangering vaekstrater, txt ranking, docx ranking, growth hierarchy

Use: Paste the chain and cut it down to the functions in the question. Justify each neighbour pair briefly.

```text
Ordered from slowest to fastest growth, for large n:
\[ 1 \; \ll \; \log n \; \ll \; \sqrt{n} \; \ll \; n \; \ll \; n \log n \; \ll \; n^2 \; \ll \; n^3 \; \ll \; 2^n \; \ll \; n! \]
Here f \ll g means f(n) = O(g(n)) but g(n) is not O(f(n)). The ranking of the functions in the question is therefore: list them in order.
Justification for the neighbours: a logarithm grows slower than any positive power of n; multiplying both sides of \log n \le n by n gives n \log n \le n^2; every polynomial n^k is eventually smaller than 2^n, because the exponential has a constant ratio 2 between consecutive terms and the polynomial ratio (1 + 1/n)^k tends to 1; and n! \ge 2^n for n \ge 4, since each factor from 4 upward is at least 2.
```

### Answer: recursion branching n, n-1, ... is O(n!) (`ans-recursion-factorial-nfac`)

Prefixes: `ans-recursion-factorial-nfac`, `svar-recursion-factorial-nfac`, `txt-recursion-factorial-nfac`, `docx-recursion-factorial-nfac` ...

Aliases: svar n factorial recursion, answer permutations complexity, forklaring fakultet rekursion, txt nfac, docx nfac, permutation generation complexity

Use: Use for generating all permutations or brute-force travelling salesman. Add the per-leaf work if each leaf costs more than O(1).

```text
The time complexity is O(n! \cdot n), where n = the number of elements. The algorithm generates all permutations: at depth k of the recursion it chooses one of the n-k remaining elements, so a call at depth k makes n-k recursive calls.
Step-by-step with a recursion tree: the number of calls at depth k is
\[ n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!} \]
The total number of calls is
\[ \sum_{k=0}^{n} \frac{n!}{(n-k)!} = n! \sum_{j=0}^{n} \frac{1}{j!} \le e \cdot n! \]
so the number of calls is \Theta(n!). If each leaf does n work (for example copying a permutation), the total is O(n! \cdot n).
Space complexity: O(n) for the recursion stack and the current permutation.
```

### Answer: recursion with two calls of size n-1 is O(2^n) (`ans-recursion-tree-2n`)

Prefixes: `ans-recursion-tree-2n`, `svar-recursion-tree-2n`, `txt-recursion-tree-2n`, `docx-recursion-tree-2n` ...

Aliases: svar recursion tree 2^n, answer exponential recursion, forklaring rekursionstrae eksponentiel, txt exp, docx exp, naive fibonacci complexity

Use: Use for naive Fibonacci, subset enumeration and similar. For Fibonacci the exact base is about 1.618, but O(2^n) is a valid upper bound.

```text
The time complexity is O(2^n), where n = the input parameter. The function fib makes two recursive calls on inputs of size n-1 (or n-2) and does constant work besides the calls, so
\[ T(n) = 2T(n-1) + c, \quad T(0) = d \]
Step-by-step with a recursion tree: the root is level 0. Every call has two children, so level k has 2^k calls. The recursion stops at depth at most n, so the tree has at most
\[ \sum_{k=0}^{n} 2^k = 2^{n+1} - 1 \]
calls. Each call costs a constant, so the total is O(2^n). Unrolling gives the same: T(n) = 2^n \cdot d + c(2^n - 1).
For Fibonacci the calls on n-2 make the tree smaller, so the tight bound is \Theta(\phi^n) with \phi \approx 1.618, but O(2^n) is still a correct upper bound.
Space complexity: O(n), since the recursion stack is at most n calls deep. Memoisation would reduce the time to O(n).
```

### Answer: filtering in one pass is O(n) (`ans-removeall-copy-linear`)

Prefixes: `ans-removeall-copy-linear`, `svar-removeall-copy-linear`, `txt-removeall-copy-linear`, `docx-removeall-copy-linear` ...

Aliases: svar removeAll copy, answer filter one pass, forklaring fjern flere elementer kopier, txt removeall2, docx removeall2, removeAll_B

Use: Algorithm B style: copy the elements to keep into a new array, or overwrite in place with a write index. Choose the space statement that matches.

```text
The worst-case time complexity of removeAll_B is O(n), where n = the number of elements in the array.
Step-by-step: the algorithm makes a single pass over the array. For each element it checks the condition (constant time) and, if the element is kept, copies it to the next free position of a result array. Every element is read once and written at most once, so the total work is
\[ n \cdot O(1) = O(n) \]
This is faster than removing elements one at a time with remove(i), because the elements are never shifted repeatedly: each kept element moves directly to its final position once.
Space complexity: O(n) extra space for the new array. If the kept elements are instead written back into the same array with a write index, the extra space is O(1).
```

### Answer: removing elements one at a time from an array is O(n^2) (`ans-removeall-shifting-quadratic`)

Prefixes: `ans-removeall-shifting-quadratic`, `svar-removeall-shifting-quadratic`, `txt-removeall-shifting-quadratic`, `docx-removeall-shifting-quadratic` ...

Aliases: svar removeAll shifting, answer remove in loop array, forklaring fjern flere elementer skift, txt removeall, docx removeall, removeAll_A

Use: Algorithm A style: for each match call remove(index), which shifts the tail. Tailor the name of the method and the number of matches.

```text
The worst-case time complexity of removeAll_A is O(n^2), where n = the number of elements in the array.
Step-by-step: the algorithm scans the array and, for every element that matches, calls remove(i). On an array-based list remove(i) must shift all elements after position i one step to the left, which costs O(n - i) = O(n) in the worst case. The scan itself costs O(n).
The worst case is when all elements match: then there are n removals, each shifting up to n - 1 elements, so the total number of moves is
\[ (n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2} \]
which is \Theta(n^2). In general the cost is O(n \cdot k) for k removals, and k can be as large as n.
Space complexity: O(1) extra space, because the removal happens in place.
```

### Answer: sequential code blocks, the largest term wins (`ans-sequential-blocks`)

Prefixes: `ans-sequential-blocks`, `svar-sequential-blocks`, `txt-sequential-blocks`, `docx-sequential-blocks` ...

Aliases: svar sequential blocks, answer sum of complexities, forklaring efter hinanden, txt sequence, docx sequence, max of complexities

Use: Use when a function does one thing and then another. Replace the two block costs.

```text
The time complexity is O(n^2), where n = the number of elements. The function consists of two blocks that run one after the other: block 1 (a single loop) takes O(n) and block 2 (a nested loop) takes O(n^2).
Step-by-step: the running times of code that runs in sequence are added, and the sum rule says that only the larger term matters:
\[ O(n) + O(n^2) = O(\max(n, n^2)) = O(n^2) \]
This is because n \le n^2 for n \ge 1, so the smaller block adds at most a constant factor. The block with the highest growth rate is the bottleneck.
```

### Answer: single loop is O(n) (`ans-single-loop-linear`)

Prefixes: `ans-single-loop-linear`, `svar-single-loop-linear`, `txt-single-loop-linear`, `docx-single-loop-linear` ...

Aliases: svar single loop, answer one loop linear, forklaring enkelt loekke, txt loop1, docx loop1, linear loop complexity

Use: Use for a for-loop over all elements with a constant-time body. Tailor the loop bound and the body.

```text
The time complexity is \Theta(n), where n = the number of elements. Assuming the loop is: for i = 0 to n-1, with a body that takes constant time (one addition and one assignment).
Step-by-step: the loop body is executed once for each value of i, so it runs exactly n times. Each execution costs a constant c operations. The work before and after the loop (initialisation and return) is also constant.
Total operations:
\[ c \cdot n + c' \]
We drop the constants, so the running time is \Theta(n). This holds in the best, average and worst case, because the loop does not depend on the values in the input, only on its size.
Space complexity: O(1) extra space, since only a few variables are used.
```

### Answer: space complexity and in-place (`ans-space-in-place`)

Prefixes: `ans-space-in-place`, `svar-space-in-place`, `txt-space-in-place`, `docx-space-in-place` ...

Aliases: svar space complexity, answer in place algorithm, forklaring pladskompleksitet, txt space, docx space, extra memory

Use: Say what you count (extra space beyond the input). Tailor the algorithm and the auxiliary memory.

```text
The space complexity of the algorithm is O(1) extra space, where n = the number of elements.
We count only the additional memory used beyond the input itself.
Reasoning: the algorithm uses a constant number of variables (loop counters and a temporary value), and their number does not grow with n. It modifies the input array directly, so it is in-place.
If the algorithm instead allocates an auxiliary array of size n (for example the merge buffer in merge sort or the copy in a non-in-place filter), the extra space is O(n).
```

### Answer: space complexity of recursion is the stack depth (`ans-space-recursion-stack`)

Prefixes: `ans-space-recursion-stack`, `svar-space-recursion-stack`, `txt-space-recursion-stack`, `docx-space-recursion-stack` ...

Aliases: svar recursion stack space, answer call stack depth, forklaring rekursion stak plads, txt stack, docx stack, recursion depth memory

Use: Use when asked for space complexity of a recursive function. Replace the depth by the worst-case depth.

```text
The space complexity is O(n), where n = the input size. Every active recursive call occupies a stack frame of constant size (parameters, local variables and return address), and the number of frames alive at the same time equals the maximum recursion depth.
Reasoning: in the worst case the recursion reaches depth n, because each call reduces the input size by one. The memory is therefore
\[ \text{depth} \cdot O(1) = O(n) \]
For comparison: a recursion that halves the input has depth \log_2 n, giving O(\log n) space, and the same algorithm written with a loop uses O(1) space.
Note that the total number of calls (the time) can be much larger than the depth: only the calls on the current path from the root are alive at once.
```

### Answer: summary of operation costs for the core structures (`ans-structure-operation-complexity-summary`)

Prefixes: `ans-structure-operation-complexity-summary`, `svar-structure-operation-complexity-summary`, `txt-structure-operation-complexity-summary`, `docx-structure-operation-complexity-summary` ...

Aliases: svar kompleksitet datastrukturer oversigt, answer complexity summary structures, forklaring operationer tider, txt complexity summary, docx complexity summary, cost overview

Use: Prose overview (no table) to paste when asked to compare complexities. Keep only the structures asked for.

```text
Worst-case time for n elements, unless stated otherwise.

Array: access by index O(1); search O(n) (O(log n) if sorted); insert or delete at the front or middle O(n); append O(1) if capacity is left.
Dynamic array: as the array, but append is O(1) amortized (O(n) for one resizing call).
Singly linked list (head only): access by index O(n); insert or delete at the front O(1); append O(n), or O(1) with a tail pointer; search O(n).
Doubly linked list with head and tail: insert or delete at either end O(1); remove a given node O(1); access by index O(n).
Stack, queue and deque (list or circular buffer): every operation at its ends O(1).
Hash table: search, insert and delete O(1) expected, O(n) worst case.
Binary search tree: search, insert and delete O(h), that is O(log n) at best and O(n) at worst.
AVL tree: search, insert and delete O(log n) worst case.
Binary heap: find-min O(1); insert and remove-min O(log n); build-heap O(n); search O(n).

Space is O(n) for all of them.
```

### Answer: argue Theta by combining an upper and a lower bound (`ans-theta-from-o-and-omega`)

Prefixes: `ans-theta-from-o-and-omega`, `svar-theta-from-o-and-omega`, `txt-theta-from-o-and-omega`, `docx-theta-from-o-and-omega` ...

Aliases: svar theta by bounds, answer tight bound argument, forklaring taet graense, txt tightbound, docx tightbound, O and Omega give Theta

Use: Use when you want to claim a tight bound for an algorithm in the worst case. Fill in one reason for each direction.

```text
The worst-case time complexity of the algorithm is \Theta(n^2), where n = the input size.
Upper bound (O): the algorithm executes at most n \cdot n constant-time steps, because both loops run at most n times. Hence T(n) = O(n^2).
Lower bound (Omega): on the input an array with all elements equal the algorithm executes at least n^2/2 steps, because the inner loop never exits early. Hence the worst-case running time is \Omega(n^2).
Since T(n) = O(n^2) and T(n) = \Omega(n^2), we conclude T(n) = \Theta(n^2).
```

### Answer: closing sentence for any complexity analysis (worst, best, average, space) (`ans-time-complexity-final-statement`)

Prefixes: `ans-time-complexity-final-statement`, `svar-time-complexity-final-statement`, `txt-time-complexity-final-statement`, `docx-time-complexity-final-statement` ...

Aliases: svar afsluttende tidskompleksitet, answer summarize complexity, forklaring worst best average, txt complexity conclusion, docx big o statement, complexity summary

Use: Closing paragraph for graph or sorting analyses: defines symbols, states cases and space. Tailor the bracketed results.

```text
Conclusion
Let V be the number of vertices and E the number of edges (or n the number of elements). Under the assumption that the graph is stored as an adjacency list, the algorithm has the following complexity.
- Worst case: \( O((V+E) \log V) \), reached when every edge causes a decrease-key in the heap.
- Best case: \( O(V+E) \), reached when no relaxation succeeds after the first.
- Average case: the same order as the worst case.
- Extra space: \( O(V) \) for the distance array, the predecessor array and the priority queue, in addition to the \( O(V+E) \) used by the graph itself.
We drop constant factors and lower-order terms, because Big-O describes how the running time grows with the input size. The bound is tight (Theta) if the same expression also bounds the running time from below.
```

### Answer: tree height, visiting all nodes vs one path vs stored height (`ans-tree-height-trap`)

Prefixes: `ans-tree-height-trap`, `svar-tree-height-trap`, `txt-tree-height-trap`, `docx-tree-height-trap` ...

Aliases: svar tree height complexity, answer height of tree O(n), forklaring traehoejde kompleksitet, txt height, docx height, compute height vs stored height

Use: Three different costs, easy to confuse. Pick the matching paragraph or keep all three to contrast them. Height here counts edges on the longest root-to-leaf path.

```text
Let n = the number of nodes and h = the height of the tree (the number of edges on the longest path from the root to a leaf). The cost depends on what the operation does.
- Computing the height by recursion, height(v) = 1 + max(height(left), height(right)), visits every node exactly once and does constant work in each, so it is \Theta(n), independent of the shape of the tree. The same holds for any traversal (inorder, preorder, postorder) and for counting nodes.
- Following one root-to-leaf path, for example a lookup, insertion or deletion in a binary search tree, visits at most h + 1 nodes, so it is O(h). In a balanced tree such as an AVL tree h = O(\log n), giving O(\log n). In a degenerate tree (a chain) h = n - 1, giving O(n).
- Reading a height that is stored in the node (as in an AVL tree, where every node keeps its height) is O(1). The price is that insertion and deletion must update the stored heights along the path, which is O(h).
For the task in the question the relevant case is the first one, so the complexity is \Theta(n).
```

### Answer: why constants are ignored in Big-O (`ans-why-ignore-constants`)

Prefixes: `ans-why-ignore-constants`, `svar-why-ignore-constants`, `txt-why-ignore-constants`, `docx-why-ignore-constants` ...

Aliases: svar why ignore constants, answer constant factors, forklaring hvorfor konstanter ignoreres, txt constants, docx constants, why drop constant factor

Use: Short justification paragraph for why we write O(n) and not O(3n) or O(n+5).

```text
Constant factors are ignored because they depend on the machine, the compiler and the exact way we count basic operations, whereas the growth rate depends only on the algorithm. Counting 3 operations or 5 operations per loop iteration does not change that the work grows linearly with n = the input size.
Formally, if f(n) \le c \cdot g(n) then also f(n) \le (2c) \cdot g(n), so O(g(n)) and O(5 \cdot g(n)) are the same set of functions.
Constants also cannot change the ranking for large inputs: an algorithm with running time c_1 n^2 is eventually slower than one with c_2 n, since
\[ c_1 n^2 > c_2 n \quad \text{when} \quad n > \frac{c_2}{c_1} \]
Therefore we only report the growth rate, here \Theta(n).
```

### Answer: short justification for O(1) (`ans-why-o1`)

Prefixes: `ans-why-o1`, `svar-why-o1`, `txt-why-o1`, `docx-why-o1` ...

Aliases: svar why constant time, answer justify O(1), forklaring hvorfor konstant tid, txt o1, docx o1, constant time reason

Use: One short paragraph to justify a constant-time claim. Name the exact operations and say why none depends on n.

```text
The operation takes O(1) time, because it performs a fixed number of steps that does not depend on the input size n = the number of elements.
The steps are: one array access by index, one comparison and one assignment.
There is no loop and no recursion over the input, and each step is a basic operation that takes constant time.
This holds in the worst case, so the bound is not only for the best case.
```

### Answer: short justification for O(log n) (`ans-why-ologn`)

Prefixes: `ans-why-ologn`, `svar-why-ologn`, `txt-why-ologn`, `docx-why-ologn` ...

Aliases: svar why logarithmic time, answer justify O(log n), forklaring hvorfor logaritmisk tid, txt ologn, docx ologn, logarithmic reason

Use: Use when the claim is that something halves (or follows a path in a balanced tree).

```text
The operation takes O(\log n) time, where n = the number of elements. In each step the algorithm discards half of the remaining elements, so the remaining size goes n, n/2, n/4, ..., 1. This takes
\[ \log_2 n \]
steps, and each step costs constant time.
In a balanced tree the same argument applies because the height is \Theta(\log n). The precondition is that the data is sorted or balanced; without it the bound is not valid.
```

### Answer: short justification for O(n) (`ans-why-on`)

Prefixes: `ans-why-on`, `svar-why-on`, `txt-why-on`, `docx-why-on` ...

Aliases: svar why linear time, answer justify O(n), forklaring hvorfor lineaer tid, txt on, docx on, linear time reason

Use: One short paragraph to justify a linear claim. Say what is visited in the worst case.

```text
The operation takes O(n) time in the worst case, where n = the number of elements.
In the worst case, the key is last or absent, the algorithm must inspect every element once, and it spends constant time on each one.
That gives n \cdot O(1) = O(n).
It cannot be better than linear in the worst case, because an element that is never inspected could be the one we are looking for, so the bound is also tight: \Theta(n).
```

### Answer: worst, best and average case wording (`ans-worst-best-average-wording`)

Prefixes: `ans-worst-best-average-wording`, `svar-worst-best-average-wording`, `txt-worst-best-average-wording`, `docx-worst-best-average-wording` ...

Aliases: svar worst best average case, answer cases of algorithm, forklaring vaerste bedste gennemsnit, txt cases, docx cases, worst case explanation

Use: Tailor the algorithm and the input that triggers each case. The example is linear search.

```text
We analyse linear search on an input of size n = the number of elements. The running time depends on the input, so we distinguish three cases.
- Worst case: the input that makes the algorithm do the most work, here the key is last or not present. The algorithm does n comparisons, so the worst case is O(n). This is an upper bound that holds for every input of size n.
- Best case: the input that makes the algorithm do the least work, here the key is the first element. The algorithm does 1 comparison, so the best case is \Omega(1).
- Average case: the expected cost over all inputs of size n under the assumption the key is equally likely to be at any position. This gives about \frac{n}{2} comparisons, which is \Theta(n).
Unless the question says otherwise, the complexity quoted for an algorithm is the worst case. Note that Big-O, Omega and Theta describe growth rates of a function, and each of the three cases has its own function.
```

## deque

### Answer: deque (double-ended queue) (`ans-deque-definition`)

Prefixes: `ans-deque-definition`, `svar-deque-definition`, `txt-deque-definition`, `docx-deque-definition` ...

Aliases: svar deque, answer double ended queue, forklaring dobbeltkoe, txt deque, docx deque

Use: Definition and the two common implementations. Tailor which one you pick.

```text
A deque (double-ended queue) is an abstract data type that allows insertion and removal at both ends: push_front, push_back, pop_front and pop_back, plus reading both ends. It generalizes both the stack and the queue (a stack uses only one end, a queue inserts at one end and removes at the other).

Implementation
- Doubly linked list with head and tail pointers: all four operations are O(1) (worst case).
- Circular buffer (dynamic array with a wrapping start index): all four operations are O(1), amortized when the buffer must grow.
A singly linked list is not enough, because pop_back needs the predecessor of the tail, which costs O(n).

Space: O(n). Access by index is O(1) in the circular buffer and O(n) in the linked list.
```

## design

### Answer: divide and conquer template with recurrence (`ans-divide-conquer`)

Prefixes: `ans-divide-conquer`, `svar-divide-conquer`, `txt-divide-conquer`, `docx-divide-conquer` ...

Aliases: svar del og hersk, answer divide and conquer, forklaring divide conquer rekursionsligning, txt divide conquer master theorem, docx recurrence master theorem, master theorem

Use: Fill a, b and f(n) from your algorithm and apply the master theorem. Merge sort numbers shown as default.

```text
Template
A divide and conquer algorithm has three steps.
- Divide: split the problem of size n into a subproblems of size about \( n/b \). Here the array is split into two halves, so \( a = 2 \) and \( b = 2 \).
- Conquer: solve each subproblem recursively. The base case is an array of size 0 or 1, which is already sorted.
- Combine: build the answer from the sub-answers, costing \( f(n) \) time. Here merging two sorted halves, so \( f(n) = \Theta(n) \).
Recurrence
\[ T(n) = a \, T(n/b) + f(n) \]
Master theorem
Compare f(n) with \( n^{\log_b a} \).
- If \( f(n) = O(n^{\log_b a - \epsilon}) \) for some \( \epsilon > 0 \), then \( T(n) = \Theta(n^{\log_b a}) \).
- If \( f(n) = \Theta(n^{\log_b a}) \), then \( T(n) = \Theta(n^{\log_b a} \log n) \).
- If \( f(n) = \Omega(n^{\log_b a + \epsilon}) \) and \( a f(n/b) \le c f(n) \) for some \( c < 1 \), then \( T(n) = \Theta(f(n)) \).
Result
For \( a = 2 \), \( b = 2 \) and \( f(n) = \Theta(n) \) we have \( n^{\log_2 2} = n \), which matches f(n), so
\[ T(n) = \Theta(n \log n) \]
The recursion tree has \( \log_2 n \) levels, each costing \( \Theta(n) \) in total. The extra space is \( O(n) \) for the merge buffer plus \( O(\log n) \) for the recursion stack.
```

### Answer: coin change (minimum number of coins) by dynamic programming (`ans-dp-coin-change`)

Prefixes: `ans-dp-coin-change`, `svar-dp-coin-change`, `txt-dp-coin-change`, `docx-dp-coin-change` ...

Aliases: svar moentveksling, answer coin change, forklaring coin change dp, txt coin change, docx coin change, making change

Use: Includes the counterexample showing that greedy fails for general coin systems.

```text
Problem
Given n coin values \( c_1, \dots, c_n \) (unlimited supply of each) and an amount A, find the smallest number of coins that sum to A, or report that it is impossible.
Subproblem and recurrence
Let \( C[a] \) be the minimum number of coins for amount a.
\[ C[a] = 1 + \min_{c_i \le a} C[a - c_i] \]
Base case: \( C[0] = 0 \). If no coin fits or all sub-results are infinity, then \( C[a] = \infty \). The answer is \( C[A] \).
The recurrence is correct because the last coin in an optimal solution for a has some value \( c_i \), and the remaining coins must be optimal for \( a - c_i \).
Order
Compute \( C[0], C[1], \dots, C[A] \) in increasing order, so that smaller amounts are ready when needed.
Running time and space
There are \( A+1 \) entries and each tries n coins, so the time is \( \Theta(nA) \), which is pseudo-polynomial in A, and the space is \( \Theta(A) \).
Why not greedy
Taking the largest coin first is optimal for some coin systems, but not in general. With coins 1, 3 and 4 and amount 6, greedy gives 4+1+1 (three coins), while the optimum is 3+3 (two coins).
```

### Answer: edit distance (Levenshtein) by dynamic programming (`ans-dp-edit-distance`)

Prefixes: `ans-dp-edit-distance`, `svar-dp-edit-distance`, `txt-dp-edit-distance`, `docx-dp-edit-distance` ...

Aliases: svar redigeringsafstand, answer edit distance, forklaring levenshtein, txt edit distance, docx levenshtein, string distance

Use: Operations: insert, delete, substitute, each costing 1.

```text
Problem
The edit distance between strings X of length n and Y of length m is the smallest number of single-character insertions, deletions and substitutions that turn X into Y.
Subproblem and recurrence
Let \( D[i][j] \) be the edit distance between the first i characters of X and the first j characters of Y.
\[ D[i][j] = \min \left( D[i-1][j] + 1, \; D[i][j-1] + 1, \; D[i-1][j-1] + c \right) \]
where \( c = 0 \) if \( x_i = y_j \) and \( c = 1 \) otherwise. The three terms are: delete \( x_i \), insert \( y_j \), and match or substitute.
Base cases: \( D[i][0] = i \) (delete all i characters) and \( D[0][j] = j \) (insert all j characters). The answer is \( D[n][m] \).
Order
Fill the table row by row, from small i and j to large, since every entry depends on the entry above, to the left and diagonally above-left.
Running time and space
\( (n+1)(m+1) \) entries at \( O(1) \) each give \( \Theta(nm) \) time and \( \Theta(nm) \) space, or \( O(\min(n,m)) \) space if only the distance is needed.
Example: the distance between kitten and sitting is 3.
```

### Answer: 0/1 knapsack by dynamic programming, pseudo-polynomial time (`ans-dp-knapsack`)

Prefixes: `ans-dp-knapsack`, `svar-dp-knapsack`, `txt-dp-knapsack`, `docx-dp-knapsack` ...

Aliases: svar rygsaek, answer knapsack dynamic programming, forklaring knapsack pseudopolynomiel, txt knapsack nW, docx knapsack, 0/1 knapsack

Use: n items with weights w_i and values v_i, capacity W (integers). Includes the pseudo-polynomial wording.

```text
Problem
Given n items with integer weights \( w_i \) and values \( v_i \), and a knapsack of capacity W, choose a subset of the items with total weight at most W and the largest total value. Each item is used at most once.
Subproblem and recurrence
Let \( K[i][c] \) be the best value using only the first i items with capacity c. For each item we choose between skipping it and taking it:
\[ K[i][c] = \max \left( K[i-1][c], \; v_i + K[i-1][c - w_i] \right) \quad \text{if } w_i \le c \]
and \( K[i][c] = K[i-1][c] \) if \( w_i > c \). Base cases: \( K[0][c] = 0 \) for all c, and \( K[i][0] = 0 \). The answer is \( K[n][W] \).
Running time and space
The table has \( (n+1)(W+1) \) entries, each computed in \( O(1) \), so the time is \( \Theta(nW) \). Filling it row by row, only the previous row is needed, so the space can be reduced to \( \Theta(W) \) if the row is updated from large c down to small c (so that an item is not used twice).
Pseudo-polynomial
\( \Theta(nW) \) is polynomial in the value of W but not in the size of the input, because W is written with only \( \log_2 W \) bits. If W doubles in value but gains just one bit, the running time doubles. The problem is NP-hard, so no polynomial-time algorithm is known. A greedy rule such as best value per weight is not optimal in general for the 0/1 version.
```

### Answer: longest common subsequence (LCS) by dynamic programming (`ans-dp-lcs`)

Prefixes: `ans-dp-lcs`, `svar-dp-lcs`, `txt-dp-lcs`, `docx-dp-lcs` ...

Aliases: svar laengste faelles delsekvens, answer LCS dynamic programming, forklaring lcs, txt longest common subsequence, docx lcs, lcs table

Use: Strings X of length n and Y of length m. A subsequence need not be contiguous (unlike a substring).

```text
Problem
A subsequence of a string keeps the characters in order but may skip characters. Given strings X of length n and Y of length m, find the length of the longest string that is a subsequence of both.
Subproblem and recurrence
Let \( L[i][j] \) be the LCS length of the first i characters of X and the first j characters of Y.
\[ L[i][j] = L[i-1][j-1] + 1 \quad \text{if } x_i = y_j \]
\[ L[i][j] = \max \left( L[i-1][j], \; L[i][j-1] \right) \quad \text{if } x_i \ne y_j \]
Base cases: \( L[i][0] = 0 \) and \( L[0][j] = 0 \). The answer is \( L[n][m] \).
Why the recurrence is correct
If the last characters match, some optimal common subsequence ends with that character, and the rest is an LCS of the shorter prefixes. If they differ, at least one of the two last characters is not used, so the LCS is the better of dropping the last character of X or of Y.
Running time and space
The table has \( (n+1)(m+1) \) entries, each computed in \( O(1) \), so the time is \( \Theta(nm) \) and the space is \( \Theta(nm) \). If only the length is needed, two rows suffice and the space is \( O(\min(n, m)) \). To print the subsequence itself, follow the choices back from \( L[n][m] \) in \( O(n+m) \) time.
For X = ABCB and Y = BDCAB the length is 3.
```

### Answer: rod cutting by dynamic programming (`ans-dp-rod-cutting`)

Prefixes: `ans-dp-rod-cutting`, `svar-dp-rod-cutting`, `txt-dp-rod-cutting`, `docx-dp-rod-cutting` ...

Aliases: svar stang opdeling, answer rod cutting, forklaring rod cutting dp, txt rod cutting, docx rod cutting, cut rod

Use: Rod of length n, price p_i for a piece of length i. Time Theta(n^2).

```text
Problem
A rod of length n can be cut into pieces of integer length. A piece of length i sells for the price \( p_i \). Find the cuts that give the largest total price.
Subproblem and recurrence
Let \( r[j] \) be the best total price for a rod of length j. The first piece in an optimal solution has some length i between 1 and j, and the rest is an optimal solution for length \( j - i \):
\[ r[j] = \max_{1 \le i \le j} \left( p_i + r[j-i] \right) \]
Base case: \( r[0] = 0 \). The answer is \( r[n] \).
Order
Compute \( r[1], r[2], \dots, r[n] \) in increasing order. To recover the cuts, store for each j the first-piece length i that gave the maximum.
Running time and space
Computing \( r[j] \) takes j steps, so the total is
\[ \sum_{j=1}^{n} j = \frac{n(n+1)}{2} = \Theta(n^2) \]
time and \( \Theta(n) \) space. Without storing results, the plain recursion recomputes subproblems and takes \( \Theta(2^n) \) time, which is why the table is needed.
```

### Answer: dynamic programming template (subproblem, recurrence, base case, order, time, space) (`ans-dp-template`)

Prefixes: `ans-dp-template`, `svar-dp-template`, `txt-dp-template`, `docx-dp-template` ...

Aliases: svar dynamisk programmering, answer dynamic programming steps, forklaring dp skabelon, txt dp template, docx dynamic programming, dp

Use: The general answer skeleton for any DP question; fill in the six items, then add a small table if asked.

```text
Why dynamic programming applies
The problem has optimal substructure (an optimal solution is built from optimal solutions to smaller subproblems) and overlapping subproblems (the same subproblem is needed many times, so storing its answer avoids repeated work).
Step-by-step
- Subproblem: let \( D[i][j] \) be the best value for the first i items and capacity j.
- Recurrence: \( D[i][j] = \max(D[i-1][j], \; v_i + D[i-1][j - w_i]) \), because the optimal solution either skips or takes item i.
- Base cases: \( D[0][j] = 0 \) and \( D[i][0] = 0 \).
- Order of computation: increasing i, and increasing j inside, so that every entry depends only on entries that are already computed.
- Answer: \( D[n][W] \). To recover the solution itself (not just its value), follow the choices backwards from this entry.
Running time and space
The table has \( (n+1)(W+1) \) entries and each is computed in \( O(1) \) time, so the time is \( \Theta(nW) \) and the table needs \( \Theta(nW) \) space. If each entry depends only on the previous row, two rows (or one row) suffice, which reduces the space to \( \Theta(W) \), but then the solution cannot be recovered by walking back through the table.
Memoisation (top-down recursion with a cache) computes the same entries and has the same running time, but only the entries that are needed.
```

### Answer: greedy algorithm and the exchange argument template (`ans-greedy-exchange`)

Prefixes: `ans-greedy-exchange`, `svar-greedy-exchange`, `txt-greedy-exchange`, `docx-greedy-exchange` ...

Aliases: svar graedig algoritme, answer greedy choice property, forklaring greedy bevis udskiftning, txt greedy exchange argument, docx greedy proof, greedy

Use: Fill the bracketed problem. If the greedy choice is not optimal, replace the proof by a counterexample and say the result is approximate.

```text
Greedy algorithm
A greedy algorithm builds a solution step by step and at each step makes the choice that looks best right now, without revisiting earlier choices. For the problem the greedy rule is: always take the interval that finishes first among those that do not overlap the chosen ones.
Why greedy may work
It works when the problem has two properties.
- Greedy-choice property: some optimal solution contains the greedy first choice.
- Optimal substructure: after making the choice, the rest of the problem is a smaller instance of the same problem, and an optimal solution to it combined with the choice is optimal for the whole.
Exchange argument
Let O be any optimal solution. If O already contains the greedy choice g, we are done. Otherwise take the first element x of O that differs from g. Replace x by g in O. We show that the result O' is still feasible (g finishes no later than x, so it does not overlap the following intervals) and has value at least as good as O. Hence O' is also optimal and contains g. By induction on the number of steps, the greedy algorithm produces an optimal solution.
Running time
Sorting costs \( O(n \log n) \) and the single pass costs \( O(n) \), so \( O(n \log n) \).
If no such argument holds, the greedy result may be only approximate: for example, with coins 1, 3 and 4 and amount 6, greedy gives 4+1+1 (three coins) while the optimum is 3+3 (two coins).
```

### Answer: travelling salesman brute force O(n!) and NP-hardness (`ans-tsp-np`)

Prefixes: `ans-tsp-np`, `svar-tsp-np`, `txt-tsp-np`, `docx-tsp-np` ...

Aliases: svar rejsende saelger, answer tsp brute force, forklaring np haard, txt tsp factorial, docx tsp np-hard, travelling salesman

Use: Use when a task is a route or ordering problem and the exam says an approximate solution is accepted.

```text
Problem
The travelling salesman problem asks for the shortest route that visits each of n cities exactly once and returns to the start.
Brute force
Fix the start city. The remaining \( n-1 \) cities can be visited in any order, so there are \( (n-1)! \) different tours (half of that if the direction does not matter). Computing the length of a tour takes \( O(n) \), so trying all tours costs \( O(n \cdot (n-1)!) = O(n!) \). Already for \( n = 15 \) there are about \( 8.7 \cdot 10^{10} \) tours, so this is only usable for very small n.
Better algorithms
- Dynamic programming over subsets (Held-Karp): \( O(n^2 \, 2^n) \) time and \( O(n \, 2^n) \) space. It is still exponential.
- Greedy nearest neighbour: always go to the closest unvisited city. It runs in \( O(n^2) \) but is not optimal, and it is not even guaranteed to be within a constant factor of the optimum.
Complexity class
The decision version of TSP is NP-complete, and the optimisation problem is NP-hard, so no polynomial-time algorithm is known (and none exists unless P = NP). For this reason an approximate answer, such as the nearest neighbour route, is acceptable when an exact solution is not required, as long as the answer states that the result is not necessarily optimal.
```

## dynamic array

### Answer: dynamic array push_back is amortized O(1) (geometric sum) (`ans-dynamic-array-amortized-push-back`)

Prefixes: `ans-dynamic-array-amortized-push-back`, `svar-dynamic-array-amortized-push-back`, `txt-dynamic-array-amortized-push-back`, `docx-dynamic-array-amortized-push-back` ...

Aliases: svar amortiseret push back, answer amortized analysis, forklaring amortiseret analyse, txt amortized, docx amortized, doubling argument, geometric sum

Use: Core amortized proof. Tailor n and the growth factor (2 here). Works for any factor greater than 1.

```text
Claim: n consecutive push_back operations on an initially empty dynamic array cost O(n) in total, so each push_back is amortized O(1), although a single push_back can cost O(n).

Assumptions: the capacity starts at 1 and doubles whenever the array is full. Writing one element costs 1 step; copying one element during a resize costs 1 step.

Step-by-step: a resize happens when the size is 1, 2, 4, ..., 2^k, where 2^k < n. A resize at size 2^j copies 2^j elements. The total copying cost is the geometric sum
\[ 1 + 2 + 4 + \dots + 2^k = 2^{k+1} - 1 \]
Since 2^k < n, we have 2^{k+1} \le 2n, so the copying costs less than 2n. The n writes cost n. Total:
\[ T(n) \le n + 2n = 3n \]
Amortized cost per operation:
\[ \frac{T(n)}{n} \le 3 = O(1) \]
Accounting view: charge 3 coins per push_back; one pays for the write and two are saved to pay for copying this element and one older element at the next resize.

Conclusion: push_back is O(1) amortized, O(n) in the worst single call. The result holds for any constant growth factor greater than 1, but not for growing by a constant amount (see the separate answer).
```

### Answer: why growing by a constant amount is not O(1) amortized (`ans-dynamic-array-constant-growth`)

Prefixes: `ans-dynamic-array-constant-growth`, `svar-dynamic-array-constant-growth`, `txt-dynamic-array-constant-growth`, `docx-dynamic-array-constant-growth` ...

Aliases: svar konstant vaekst, answer additive growth, forklaring lineaer vaekst array, txt additive growth, docx additive growth

Use: Use when asked why doubling is chosen instead of adding a fixed number of cells. Tailor c.

```text
If the capacity is increased by a fixed amount c (for example c = 10) instead of being multiplied, push_back is O(n) amortized and n pushes cost O(n^2).

Step-by-step: a resize happens at sizes c, 2c, 3c, ..., and the resize at size m copies m elements. For n pushes there are about n/c resizes, and the total copying cost is
\[ c + 2c + 3c + \dots + \frac{n}{c} \cdot c = c \cdot \frac{(n/c)(n/c+1)}{2} \approx \frac{n^2}{2c} \]
This is Theta(n^2) for constant c. Dividing by n pushes gives an amortized cost of about n/(2c) = O(n) per push_back.

Conclusion: growing by a constant gives a quadratic total, whereas multiplying the capacity by a constant factor (doubling) makes the copying sum geometric and gives O(n) in total.
```

### Answer: dynamic array (vector), definition (`ans-dynamic-array-definition`)

Prefixes: `ans-dynamic-array-definition`, `svar-dynamic-array-definition`, `txt-dynamic-array-definition`, `docx-dynamic-array-definition` ...

Aliases: svar dynamisk array, answer vector, answer arraylist, forklaring dynamisk tabel, txt vector, docx dynamic array, std vector

Use: Definition plus complexity list. Pair with ans-dynamic-array-amortized-push-back for the proof.

```text
A dynamic array (for example std::vector) is an array that keeps two numbers: its size n (elements in use) and its capacity c (allocated cells), with n \le c. Elements are stored contiguously, so access by index is O(1).

When push_back is called and n < c, the element is written at index n and n increases: O(1). When n = c, the array is full: a new array of capacity 2c is allocated, all n elements are copied, the old array is freed, and then the element is added. This single push_back costs O(n).

Complexities
- Access A[i]: O(1).
- push_back: O(1) amortized, O(n) worst case for one call (the call that resizes).
- Insert or erase at the front or in the middle: O(n) because of shifting.
- Space: O(n); between n and 2n cells are allocated when the capacity doubles.
```

## general

### Answer: when unsure, state a correct simple solution first (`ans-approximate-fallback`)

Prefixes: `ans-approximate-fallback`, `svar-approximate-fallback`, `txt-approximate-fallback`, `docx-approximate-fallback` ...

Aliases: svar usikker, answer unsure, partial answer, delvist svar, fallback simple solution, brute force first, txt fallback, docx fallback

Use: Use when the optimal algorithm is not clear. A correct slow solution earns more than a blank.

```text
I first give a simple correct solution and then improve it.

Simple solution: brute force, for example try every pair. It is correct because it checks all possibilities. Its running time is \( O(n^2) \).

Improvement: the repeated work is the inner search. If we sort first / use a hash table / keep a running value, the inner step becomes O(1) or O(log n), so the total time becomes \( O(n \log n) \) with O(n) extra space.
```

### Answer: how to state assumptions explicitly (`ans-assumptions`)

Prefixes: `ans-assumptions`, `svar-assumptions`, `txt-assumptions`, `docx-assumptions` ...

Aliases: svar antagelser, answer assumptions, state assumptions, forudsaetninger, preconditions, txt assumptions, docx assumptions

Use: Put at the top of the answer. Delete lines that do not apply, but state each one that your answer relies on.

```text
Assumptions. I assume that:
- the input has n >= 1 elements and n is the problem size used in all complexity statements,
- the array is sorted in ascending order / the keys are distinct / the weights are non-negative,
- indexing is 0-based, so the valid indices are 0 to n - 1,
- comparing two elements, reading and writing an element, and arithmetic on integers each take O(1) time,
- the graph is connected, simple and has V vertices and E edges.

If an assumption is violated, the algorithm may return a wrong result, for example Dijkstra with negative weights.
```

### Answer: Danish version, state assumptions (`ans-assumptions-da`)

Prefixes: `ans-assumptions-da`, `svar-assumptions-da`, `txt-assumptions-da`, `docx-assumptions-da` ...

Aliases: svar dansk antagelser, svar antagelser dansk, dansk forudsaetninger, angiv antagelser, svar da assumptions

Use: Danish version of the assumptions block.

```text
Antagelser. Jeg antager at:
- inputtet har n >= 1 elementer, og n er problemstørrelsen i alle kompleksitetsudsagn,
- arrayet er sorteret stigende / nøglerne er forskellige / vægtene er ikke-negative,
- indeksering er 0-baseret, så gyldige indeks er 0 til n - 1,
- sammenligning, læsning og skrivning af et element og heltalsregning tager O(1) tid,
- grafen er sammenhængende og simpel med V knuder og E kanter.

Hvis en antagelse brydes, kan algoritmen give et forkert resultat, fx Dijkstra med negative vægte.
```

### Answer: why is this the best or worst case (`ans-best-worst-case`)

Prefixes: `ans-best-worst-case`, `svar-best-worst-case`, `txt-best-worst-case`, `docx-best-worst-case` ...

Aliases: svar bedste vaerste tilfaelde, answer best case worst case, best case, worst case, average case, bedste tilfaelde, txt cases, docx cases

Use: Name the input, show the effect on the loop or recursion, and give the cost. Use the same format for best, worst and average.

```text
The worst case occurs when the input, for example the key is not present / the array is sorted and the pivot is always the smallest element.

In that case the loop runs the maximum number of times / the recursion has depth n / every probe fails, because the reason. The cost is therefore \( O(n) \).

The best case occurs when the input, for example the key is the first element, because then the algorithm stops after one step, giving \( O(1) \).

No input can be worse than the worst-case input, since each step is bounded by the loop limit.
```

### Answer: formal definition of big-O, Omega and Theta (`ans-bigo-definition`)

Prefixes: `ans-bigo-definition`, `svar-bigo-definition`, `txt-bigo-definition`, `docx-bigo-definition` ...

Aliases: svar store o definition, answer big o definition, big-o definition, asymptotisk notation, theta omega, txt bigo, docx bigo

Use: Use when asked to define or explain O-notation, or to justify a claim like 3n+5 = O(n) with explicit constants.

```text
Let f and g be functions from the natural numbers to the non-negative reals. We write \( f(n) = O(g(n)) \) if there are constants \( c > 0 \) and \( n_0 \ge 1 \) such that

\[ f(n) \le c \cdot g(n) \quad (n \ge n_0) \]

Similarly \( f(n) = \Omega(g(n)) \) if \( f(n) \ge c \cdot g(n) \) for all \( n \ge n_0 \), and \( f(n) = \Theta(g(n)) \) if both hold, so g is an upper and a lower bound.

Example: 3n + 5 is \( O(n) \), since 3n + 5 \le 4 \cdot n for all \( n \ge 5 \). So \( c = 4 \) and \( n_0 = 5 \) work.
```

### Answer: Danish version, compare two solutions (`ans-compare-da`)

Prefixes: `ans-compare-da`, `svar-compare-da`, `txt-compare-da`, `docx-compare-da` ...

Aliases: svar dansk sammenlign, svar sammenlign dansk, dansk sammenligning, sammenlign to loesninger, svar da compare

Use: Danish version of the compare template.

```text
Jeg sammenligner A og B på tid, plads, enkelhed og krav til input.

Tid: A kræver omkostning for A, mens B kræver omkostning for B. Plads: A bruger plads for A, B bruger plads for B.

Enkelhed og krav: hvilken er nemmest at implementere, og om en kræver sorteret input eller ikke-negative vægte.

Konklusion: brug A, når situation, og B, når anden situation. Her vælger jeg valget, fordi begrundelsen.
```

### Answer: compare two solutions to the same problem (`ans-compare-solutions`)

Prefixes: `ans-compare-solutions`, `svar-compare-solutions`, `txt-compare-solutions`, `docx-compare-solutions` ...

Aliases: svar sammenlign loesninger, answer compare solutions, compare solutions, solution comparison, loesning a versus b, txt solutions, docx solutions

Use: Use when the exam gives or asks for two approaches. Same four criteria for both, then a decision.

```text
Solution A describe in one phrase takes \( O(n^2) \) time and \( O(1) \) extra space. Solution B describe in one phrase takes \( O(n \log n) \) time and \( O(n) \) extra space.

A is simpler because it needs no extra data structure. B is faster for large n, but it needs the extra memory or the precondition, such as sorted input.

For small n or tight memory, A is sufficient. For large n, B is better since the difference \( n^2 \) versus \( n \log n \) grows with n. I recommend A or B here because the reason based on the task constraints.
```

### Answer: closing sentence for time and space complexity (`ans-complexity-closing`)

Prefixes: `ans-complexity-closing`, `svar-complexity-closing`, `txt-complexity-closing`, `docx-complexity-closing` ...

Aliases: svar kompleksitet afslutning, answer complexity, time complexity sentence, tidskompleksitet svar, worst case sentence, txt complexity, docx complexity

Use: Closing sentence for any complexity answer: case, symbols defined, cost per step, total, tightness, space.

```text
Let n be the number of elements. In the worst case, which occurs when the input that is worst, for example the array is sorted in reverse, the loop runs n times and each iteration costs O(1).

\[ T(n) = n \cdot 1 = n \]

Hence the worst-case running time is \( \Theta(n) \). The bound is tight because the worst input really performs that many steps. The best case is \( O(1) \) when the input that is best.

The extra space is \( O(1) \), not counting the input and not counting the recursion stack.
```

### Answer: Danish version, closing sentence for time and space complexity (`ans-complexity-closing-da`)

Prefixes: `ans-complexity-closing-da`, `svar-complexity-closing-da`, `txt-complexity-closing-da`, `docx-complexity-closing-da` ...

Aliases: svar dansk kompleksitet, svar kompleksitet dansk, dansk tidskompleksitet, kompleksitet afslutning, svar da complexity

Use: Danish version of the complexity closing sentence.

```text
Lad n være antallet af elementer. I værste tilfælde, som opstår når det værste input, fx arrayet er sorteret omvendt, kører løkken n gange, og hver iteration koster O(1).

\[ T(n) = n \cdot 1 = n \]

Køretiden i værste tilfælde er derfor \( \Theta(n) \). Grænsen er skarp, fordi det værste input faktisk udfører så mange skridt. Bedste tilfælde er \( O(1) \), når det bedste input.

Den ekstra plads er \( O(1) \), uden at medregne inputtet.
```

### Answer: how to derive a running time from loops (`ans-complexity-loops`)

Prefixes: `ans-complexity-loops`, `svar-complexity-loops`, `txt-complexity-loops`, `docx-complexity-loops` ...

Aliases: svar loop analyse, answer loop analysis, count iterations, tael iterationer, nested loops, txt loops, docx loops

Use: Use when asked for the complexity of given code. Count the innermost step exactly, then simplify.

```text
I count how often the innermost statement statement is executed, where n is the input size. I assume that each basic operation (comparison, assignment, array access) costs O(1).

The outer loop runs for i = 0 to n - 1. For a given i the inner loop runs n - i times. The total number of executions is

\[ \sum_{i=0}^{n-1} (n - i) = \frac{n(n+1)}{2} \]

Dropping the constant factor and the lower-order term gives \( \Theta(n^2) \). The helper calls cost O(1) each, so they do not change the result.
```

### Answer: proof by contradiction (`ans-contradiction`)

Prefixes: `ans-contradiction`, `svar-contradiction`, `txt-contradiction`, `docx-contradiction` ...

Aliases: svar modstrid, answer contradiction, proof by contradiction, modstridsbevis, indirect proof, txt contradiction, docx contradiction

Use: Use when the claim is a negative or uniqueness statement. State the negation, derive an impossibility, and name it.

```text
Claim: the statement.

Assume for contradiction that the negation of the statement.

Then first consequence, with the reason. From this it follows that second consequence. But this contradicts the definition, assumption or earlier fact, since the explicit reason it is impossible.

The assumption was therefore false, and the statement holds.
```

### Answer: how to state a counterexample (`ans-counterexample`)

Prefixes: `ans-counterexample`, `svar-counterexample`, `txt-counterexample`, `docx-counterexample` ...

Aliases: svar modeksempel, answer counterexample, counterexample, modeksempel, disprove, txt counterexample, docx counterexample

Use: Use to refute a claim such as 'greedy is optimal' or 'Dijkstra works with negative weights'. Smallest input, full trace, compare with the true answer.

```text
The claim "the claim" is false. A counterexample is the following input: the smallest input that breaks it, with all values listed.

The algorithm what the algorithm does on this input, step by step, and returns the algorithm's result.

The correct answer is the true result, which is different, because the reason, for example a path of weight 1 + 1 = 2 is shorter than the direct edge of weight 3.

So the claim does not hold in general. It holds only under the additional assumption the extra condition.
```

### Answer: Danish version, state a counterexample (`ans-counterexample-da`)

Prefixes: `ans-counterexample-da`, `svar-counterexample-da`, `txt-counterexample-da`, `docx-counterexample-da` ...

Aliases: svar dansk modeksempel, svar modeksempel dansk, dansk modeksempel, giv et modeksempel, svar da counterexample

Use: Danish version of the counterexample template.

```text
Påstanden "påstanden" er falsk. Et modeksempel er dette input: det mindste input der bryder påstanden, med alle værdier.

Algoritmen hvad algoritmen gør trin for trin, og returnerer algoritmens resultat.

Det rigtige svar er det sande resultat, som er forskelligt, fordi begrundelsen.

Påstanden gælder derfor ikke generelt. Den gælder kun under den ekstra antagelse den ekstra betingelse.
```

### Answer: definitions of algorithm, data structure and ADT (`ans-definitions-basic`)

Prefixes: `ans-definitions-basic`, `svar-definitions-basic`, `txt-definitions-basic`, `docx-definitions-basic` ...

Aliases: svar definitioner, answer definitions, definition algorithm, definition datastruktur, abstract data type, adt, abstrakt datatype, txt definitions, docx definitions

Use: Paste the definitions you need and delete the rest. Examiners want the distinction between ADT (what) and data structure (how).

```text
Algorithm: a finite sequence of well-defined steps that takes an input, always terminates, and produces an output that solves a given problem.

Data structure: a concrete way of organising data in memory so that certain operations are efficient, for example an array, a linked list, a hash table or a binary search tree.

Abstract data type (ADT): a specification of a set of values and the operations on them, and what the operations do, without saying how they are implemented. For example, the ADT stack has push, pop and top. It can be implemented with an array or a linked list, with different costs.
```

### Answer: definitions of amortized, deterministic, recursion and iteration (`ans-definitions-concepts`)

Prefixes: `ans-definitions-concepts`, `svar-definitions-concepts`, `txt-definitions-concepts`, `docx-definitions-concepts` ...

Aliases: svar begreber, answer concepts, amortized, amortiseret, deterministic, recursion, iteration, txt concepts, docx concepts

Use: Short definitions to paste. Amortized is a worst-case average over a sequence, not an average over random inputs.

```text
Amortized cost: the cost of an operation averaged over a worst-case sequence of operations. It is not an average over random inputs. For example, push_back on a dynamic array that doubles its capacity costs O(1) amortized, although a single push_back that triggers a copy costs O(n).

Deterministic algorithm: for the same input it always performs the same steps and gives the same output, without randomness.

Recursion: a function solves a problem by calling itself on smaller instances, with a base case that stops the calls.

Iteration: repeating a block of code with a loop until a condition fails, without the function calling itself.
```

### Answer: definitions of stable, in-place and comparison sort (`ans-definitions-sorting`)

Prefixes: `ans-definitions-sorting`, `svar-definitions-sorting`, `txt-definitions-sorting`, `docx-definitions-sorting` ...

Aliases: svar sorteringsdefinitioner, answer sorting definitions, stable sort, in-place, comparison sort, stabil sortering, txt stable, docx stable

Use: Definitions of the three properties examiners ask about when comparing sorting algorithms.

```text
Stable sort: a sorting algorithm is stable if elements with equal keys keep their original relative order in the output. For example, if two records with key 5 appear as a then b in the input, a still appears before b after sorting.

In-place: an algorithm is in-place if it uses only O(1) extra memory besides the input array (some definitions allow O(log n) for the recursion stack).

Comparison sort: an algorithm that learns the order of the elements only by comparing pairs of them. Every comparison sort needs \( \Omega(n \log n) \) comparisons in the worst case. Counting sort and radix sort are not comparison sorts.
```

### Answer: Danish version, describe an algorithm or structure (`ans-describe-da`)

Prefixes: `ans-describe-da`, `svar-describe-da`, `txt-describe-da`, `docx-describe-da` ...

Aliases: svar dansk beskriv, svar beskriv dansk, dansk beskriv, beskriv algoritme, beskriv datastruktur, svar da describe

Use: Danish version of the describe template, use if the exam is answered in Danish.

```text
X er en kort definition: hvad det er, og hvilket problem det løser.

Det virker således: Trin 1: startsituationen. Trin 2: det gentagne hovedtrin og hvad det ændrer. Trin 3: hvornår det stopper, og hvad resultatet er.

De vigtige egenskaber er den vigtigste invariant eller garanti og omkostningen, fx O(n) tid og O(1) ekstra plads.
```

### Answer: caption and explanation of a diagram (`ans-diagram-caption`)

Prefixes: `ans-diagram-caption`, `svar-diagram-caption`, `txt-diagram-caption`, `docx-diagram-caption` ...

Aliases: svar billedtekst figur, answer diagram caption, figure caption, figurtekst, explain drawing, txt diagram, docx diagram

Use: Paste under every drawing. Say what the picture shows, what nodes, edges and colours mean, and which property to check.

```text
Figure 1: the structure after the operation, for example inserting 7.

Each circle is a node with its key inside. A line from a node to a node below it is a child pointer; left child to the left, right child to the right. The number beside a node is its balance factor / distance / weight. Grey or marked nodes are already visited / finalised. Bold edges are in the tree.

The picture shows that the property holds, for example all keys in the left subtree are smaller. The height is h edges.
```

### Answer: Danish version, draw and explain a figure (`ans-draw-da`)

Prefixes: `ans-draw-da`, `svar-draw-da`, `txt-draw-da`, `docx-draw-da` ...

Aliases: svar dansk tegn, svar tegn dansk, dansk figurtekst, tegn og forklar, svar da draw

Use: Danish version of the draw and caption templates.

```text
Jeg tegner strukturen efter hver indsættelse i rækkefølgen den givne rækkefølge.

Figur 1 viser strukturen efter indsættelse af første nøgle. Figur 2 viser den efter anden nøgle: hvad der ændrede sig og hvorfor.

Hver cirkel er en knude med nøglen indeni. En linje nedad er en børnepeger; venstre barn til venstre, højre barn til højre. Markerede knuder er besøgt.

Figur sidste er det endelige resultat. Det opfylder den definerende egenskab, fx inorder er sorteret, og højden er h kanter.
```

### Answer: how to handle edge cases in a sentence (`ans-edge-cases`)

Prefixes: `ans-edge-cases`, `svar-edge-cases`, `txt-edge-cases`, `docx-edge-cases` ...

Aliases: svar graensetilfaelde, answer edge cases, edge cases, tom liste, empty input, special cases, txt edge, docx edge

Use: One or two sentences at the end of a pseudocode answer. Name the case and the exact line or check that handles it.

```text
Edge cases. If the input is empty (n = 0), the function returns null / returns 0 / does nothing because the first check handles it. If there is only one element, the loop does not run and the element itself is returned. If the input contains duplicates, they are kept / ignored because the comparison uses < and not <=, which means the effect on the result. If the key is not found, the function returns -1 / null.
```

### Answer: greedy correctness by exchange argument (`ans-exchange-argument`)

Prefixes: `ans-exchange-argument`, `svar-exchange-argument`, `txt-exchange-argument`, `docx-exchange-argument` ...

Aliases: svar exchange argument, answer exchange, greedy proof, graadig bevis, greedy correctness, txt exchange, docx exchange

Use: Use to justify a greedy choice (Kruskal, Prim, interval scheduling). Take any optimal solution and swap in the greedy choice.

```text
Claim: the greedy choice choose the item x with the smallest weight / earliest finish is part of some optimal solution.

Let O be any optimal solution. If O contains x we are done. Otherwise, let y be the element of O that conflicts with x or takes its place. Replace y by x in O to obtain O'.

O' is still feasible because x does not conflict with the rest of O. Its cost is no worse, since x is at least as good as y by the greedy rule, for example w(x) <= w(y). So O' is optimal and contains x.

By repeating this argument on the remaining subproblem, the greedy algorithm builds an optimal solution.
```

### Answer: last-minute final check sentence list (`ans-final-check`)

Prefixes: `ans-final-check`, `svar-final-check`, `txt-final-check`, `docx-final-check` ...

Aliases: svar sidste tjek, answer final check, final check, afsluttende tjek, before handing in, last minute, txt final, docx final

Use: Read through before handing in. Each line is a sentence you can add to the answer if it is missing.

```text
Final check, one line per question:
- I stated the assumptions (sorted input, distinct keys, non-negative weights, 0-based indexing, n >= 1).
- I defined n (and V, E, m where relevant) and what a step is.
- The complexity states worst case (and best case when different), the input that causes it, and whether the bound is tight.
- The complexity includes the cost of every helper function and the recursion stack for space.
- I handled empty input, one element, duplicates and key not found.
- Every answer has a reason, not only a result.
- Drawings are labelled, there is one drawing per step, and the final result is marked.
- Pseudocode has a base case, a return value and no undefined helper functions.
- Every sub-question (a, b, c ...) is answered, even if only approximately.
```

### Answer: Danish version, final check before handing in (`ans-final-check-da`)

Prefixes: `ans-final-check-da`, `svar-final-check-da`, `txt-final-check-da`, `docx-final-check-da` ...

Aliases: svar dansk sidste tjek, svar sidste tjek dansk, dansk afsluttende tjek, tjek foer aflevering, svar da final check

Use: Danish version of the final check list.

```text
Sidste tjek:
- Jeg har angivet antagelserne (sorteret input, forskellige nøgler, ikke-negative vægte, 0-baseret indeksering, n >= 1).
- Jeg har defineret n (og V, E, m hvor relevant) og hvad et skridt er.
- Kompleksiteten angiver værste tilfælde (og bedste, hvis forskelligt), inputtet der giver det, og om grænsen er skarp.
- Kompleksiteten medregner alle hjælpefunktioner og rekursionsstakken for pladsen.
- Jeg har håndteret tomt input, ét element, dubletter og nøgle ikke fundet.
- Hvert svar har en begrundelse, ikke kun et resultat.
- Tegninger er mærket, med en tegning pr. trin og det endelige resultat markeret.
- Pseudokoden har basistilfælde, returværdi og ingen udefinerede hjælpefunktioner.
- Alle delspørgsmål er besvaret, også hvis kun tilnærmet.
```

### Answer: proof by induction (recursive algorithm) (`ans-induction`)

Prefixes: `ans-induction`, `svar-induction`, `txt-induction`, `docx-induction` ...

Aliases: svar induktion, answer induction, induction proof, induktionsbevis, recursion correctness, txt induction, docx induction

Use: Use for correctness of recursive functions or closed formulas. Induct on input size, name the hypothesis and where it is used.

```text
Claim: for every n >= 0, the function f(n) returns / the formula holds.

Base case: for n = 0, the function returns the correct value directly, so the claim holds.

Inductive hypothesis: assume the claim holds for all inputs smaller than n, where n is at least 1.

Inductive step: for input n the function makes the recursive call on the smaller input. By the hypothesis this returns the correct result for the smaller input. The function then combines it with the current element, which gives the correct result for n.

By induction the claim holds for all n >= 0.
```

### Answer: define input size and cost model (`ans-input-size-model`)

Prefixes: `ans-input-size-model`, `svar-input-size-model`, `txt-input-size-model`, `docx-input-size-model` ...

Aliases: svar inputstoerrelse, answer input size, cost model, omkostningsmodel, define n, elementary operation, txt model, docx model

Use: Put as the first lines of a complexity answer. Prevents lost points for undefined n.

```text
Notation: n is the number of elements in the array / list. For graphs, V is the number of vertices and E is the number of edges. For strings, n is the text length and m is the pattern length.

Cost model: I count comparisons / node visits / recursive calls as the dominant operation. Each elementary operation (assignment, comparison, arithmetic, array access, pointer dereference) takes constant time O(1). Height is measured in edges, so a single node has height 0.
```

### Answer: Danish version, justify or argue (`ans-justify-da`)

Prefixes: `ans-justify-da`, `svar-justify-da`, `txt-justify-da`, `docx-justify-da` ...

Aliases: svar dansk begrund, svar begrund dansk, dansk argumenter, begrund dit svar, svar da justify

Use: Danish version of justify/argue. The answer must contain a because-part.

```text
Mit svar er resultatet eller valget.

Begrundelse: Det er korrekt, fordi egenskaben eller reglen der giver resultatet. I dette tilfælde gælder egenskaben, da fakta fra opgaven.

Hvis i stedet det andet valg, ville hvorfor det fejler. Derfor er resultatet eller valget det rigtige svar.
```

### Answer: correctness proof with a loop invariant (`ans-loop-invariant`)

Prefixes: `ans-loop-invariant`, `svar-loop-invariant`, `txt-loop-invariant`, `docx-loop-invariant` ...

Aliases: svar loop invariant, answer loop invariant, loop invariant proof, korrekthed invariant, invariant bevis, txt invariant, docx invariant

Use: Use for 'argue that the algorithm is correct' when there is a loop. Three parts: initialization, maintenance, termination.

```text
Loop invariant: at the start of each iteration, the property, stated in terms of the loop variable i, for example A[0..i-1] holds the minimum of the first i elements.

Initialization: before the first iteration, i has its initial value, so the invariant holds trivially, for example the prefix is empty.

Maintenance: assume the invariant holds at the start of an iteration. The body what the body does. Therefore the invariant holds for the next value of i.

Termination: the loop ends when the condition fails, for example i = n. Together with the invariant this gives the property for the whole input, which is the required postcondition. The loop terminates because the loop variable moves towards the bound in each iteration.
```

### Answer: Danish version, correctness with a loop invariant (`ans-loop-invariant-da`)

Prefixes: `ans-loop-invariant-da`, `svar-loop-invariant-da`, `txt-loop-invariant-da`, `docx-loop-invariant-da` ...

Aliases: svar dansk loop invariant, svar loopinvariant dansk, dansk korrekthed, korrekthedsbevis, svar da invariant

Use: Danish version of initialization, maintenance, termination.

```text
Loopinvariant: ved starten af hver iteration gælder egenskaben udtrykt ved løbevariablen i, fx A[0..i-1] indeholder minimum af de første i elementer.

Initialisering: før første iteration er i lig startværdien, så invarianten gælder trivielt, fx præfikset er tomt.

Vedligeholdelse: antag at invarianten gælder ved starten af en iteration. Kroppen hvad kroppen gør. Derfor gælder invarianten for den næste værdi af i.

Terminering: løkken stopper, når betingelsen bliver falsk, fx i = n. Sammen med invarianten giver det egenskaben for hele inputtet, som er det krævede slutresultat. Løkken terminerer, fordi løbevariablen nærmer sig grænsen i hver iteration.
```

### Answer: justify that a bound is tight or an algorithm is optimal (`ans-optimal-tight`)

Prefixes: `ans-optimal-tight`, `svar-optimal-tight`, `txt-optimal-tight`, `docx-optimal-tight` ...

Aliases: svar optimal, answer optimal tight, tight bound, optimal algoritme, lower bound, stram graense, txt optimal, docx optimal

Use: Upper bound from the algorithm, lower bound from an input or an information argument; they match so the bound is tight.

```text
Upper bound: the algorithm performs at most n steps, so its worst-case time is \( O(n) \).

Lower bound: any algorithm for this problem must read every element, since an unread element could change the answer, so it needs at least \( \Omega(n) \) steps.

The two bounds match, so the running time is \( \Theta(n) \), the bound is tight, and the algorithm is asymptotically optimal.

For comparison-based sorting, the lower bound is that the decision tree has at least \( n! \) leaves and therefore height at least \( \log_2 (n!) = \Omega(n \log n) \).
```

### Answer: Danish to English term phrase bank (`ans-phrase-bank-da`)

Prefixes: `ans-phrase-bank-da`, `svar-phrase-bank-da`, `txt-phrase-bank-da`, `docx-phrase-bank-da` ...

Aliases: svar ordliste, answer phrase bank, dansk engelsk ordbog, danish english terms, ordforraad, gloser, kompleksitet, haegtet liste, hobe, txt glossary, docx glossary

Use: Danish exam term to the English term to use in an English answer. One pair per line.

```text
Danish term = English term:
- kompleksitet = complexity (tidskompleksitet = time complexity, pladskompleksitet = space complexity)
- værste / bedste / gennemsnitligt tilfælde = worst / best / average case
- hægtet liste = linked list (enkelthægtet = singly linked, dobbelthægtet = doubly linked)
- hob = heap (min-hob = min-heap, prioritetskø = priority queue)
- stak = stack, kø = queue, tabel / array = array
- hashtabel, hashfunktion, kollision = hash table, hash function, collision
- binært søgetræ = binary search tree (BST), balanceret = balanced, rotation = rotation
- knude / node = node or vertex, kant = edge, vægt = weight, nabo = neighbour
- nabomatrix / naboliste = adjacency matrix / adjacency list
- sti = path, kreds = cycle, sammenhængende = connected, rettet / urettet = directed / undirected
- mindste udspændende træ = minimum spanning tree (MST)
- korteste vej = shortest path, bredde først / dybde først = breadth-first / depth-first search
- rekursion = recursion, basistilfælde = base case, løkkeinvariant = loop invariant
- sortering = sorting, stabil = stable, på stedet = in place
- amortiseret = amortized, skarp grænse = tight bound, øvre / nedre grænse = upper / lower bound
- begrund = justify, argumenter = argue, vis = show, forklar = explain, beskriv = describe, tegn = draw
```

### Answer: pigeonhole principle argument (`ans-pigeonhole`)

Prefixes: `ans-pigeonhole`, `svar-pigeonhole`, `txt-pigeonhole`, `docx-pigeonhole` ...

Aliases: svar pigeonhole, answer pigeonhole, pigeonhole principle, skuffeprincippet, duehul, txt pigeonhole, docx pigeonhole

Use: Use for hash collisions or 'two items must share ...' claims.

```text
Pigeonhole principle: if more than m items are placed into m boxes, at least one box contains two or more items.

Here the items are the n keys and the boxes are the m table slots. Since n > m, at least two keys must share a slot.

Hence collisions cannot be avoided in general, so a collision strategy such as chaining or probing is required.
```

### Answer: polynomial versus exponential running time (`ans-poly-exp`)

Prefixes: `ans-poly-exp`, `svar-poly-exp`, `txt-poly-exp`, `docx-poly-exp` ...

Aliases: svar polynomiel eksponentiel, answer polynomial exponential, polynomial time, exponential time, polynomiel tid, eksponentiel tid, txt polynomial, docx polynomial

Use: Use for questions about tractability or why brute force over subsets or permutations is infeasible.

```text
An algorithm runs in polynomial time if its worst-case running time is \( O(n^k) \) for some constant k, for example \( n \), \( n \log n \) or \( n^3 \). It runs in exponential time if the running time is at least \( c^n \) for some constant \( c > 1 \), for example \( 2^n \) or \( n! \).

Exponential time grows much faster: for n = 50, \( 2^n \) is about \( 10^{15} \) steps, which is far too slow, while \( n^3 \) is only 125000. Exponential algorithms, such as trying all subsets or permutations, are therefore only usable for very small n.
```

### Answer: how to introduce a pseudocode solution (`ans-pseudocode-open`)

Prefixes: `ans-pseudocode-open`, `svar-pseudocode-open`, `txt-pseudocode-open`, `docx-pseudocode-open` ...

Aliases: svar pseudokode intro, answer pseudocode, forklaring pseudokode, write pseudocode, txt pseudocode, docx pseudocode

Use: Open every 'write pseudocode' answer with assumptions and the idea, then the code, then complexity. Tailor all parts.

```text
Assumptions: the input is the input and its type, with preconditions, for example n >= 1 and keys are distinct. The function returns the result. I use 0-based indexing.

Idea: the algorithm in one sentence, for example scan the array once and keep the best value seen so far.

Pseudocode:
function name(parameters):
    body

The special cases empty input, one element, duplicates are handled by the line or check that handles them. The running time is O(n) in the worst case, because the reason, and the extra space is O(1).
```

### Answer: Danish version, introduce a pseudocode solution (`ans-pseudocode-open-da`)

Prefixes: `ans-pseudocode-open-da`, `svar-pseudocode-open-da`, `txt-pseudocode-open-da`, `docx-pseudocode-open-da` ...

Aliases: svar dansk pseudokode, svar pseudokode dansk, dansk pseudokode intro, skriv pseudokode, svar da pseudocode

Use: Danish version of the pseudocode opening: assumptions, idea, code, special cases, complexity.

```text
Antagelser: inputtet er input og type, med forudsætninger, fx n >= 1 og forskellige nøgler. Funktionen returnerer resultatet. Jeg bruger 0-baseret indeksering.

Idé: algoritmen i én sætning, fx gennemløb arrayet én gang og husk den bedste værdi indtil nu.

Pseudokode:
function navn(parametre):
    krop

Særtilfældene tomt input, ét element, dubletter håndteres af linjen eller tjekket. Køretiden er O(n) i værste tilfælde, fordi begrundelsen, og den ekstra plads er O(1).
```

### Answer: solving a recurrence for a recursive algorithm (`ans-recurrence`)

Prefixes: `ans-recurrence`, `svar-recurrence`, `txt-recurrence`, `docx-recurrence` ...

Aliases: svar rekursionsligning, answer recurrence, recurrence relation, master theorem, rekursion tid, recursion complexity, txt recurrence, docx recurrence

Use: Use for the running time of a recursive function. State the recurrence with its reasons, solve it by unrolling or the master theorem.

```text
Let T(n) be the worst-case time for input size n. The function makes a recursive calls on inputs of size n/b and does O(n) other work (splitting and combining). The base case costs O(1). So

\[ T(n) = a  \cdot T(\frac{n}{b}) + c n \]

Unrolling gives log_2 n levels, and each level costs c n in total, so

\[ T(n) = c n \cdot \log_2 n = \Theta(n \log n) \]

The same result follows from the master theorem, case 2, because \( n^{\log_b a} = n \) has the same growth as the work c n per call.
```

### Answer: argue that an algorithm terminates (`ans-termination`)

Prefixes: `ans-termination`, `svar-termination`, `txt-termination`, `docx-termination` ...

Aliases: svar terminering, answer termination, terminates, stopper algoritmen, termination argument, txt termination, docx termination

Use: Use with the correctness proof. Name a non-negative quantity that strictly decreases (or an index that strictly grows to a bound).

```text
The algorithm terminates. Define the measure m, for example the number of unvisited vertices / the size hi - lo of the remaining range. It is an integer, it is never negative, and it starts at n.

In every iteration / recursive call the measure decreases by at least 1, because the step that makes progress, for example the pointer moves to next. A non-negative integer cannot decrease forever, so after at most n steps the stopping condition the condition is true.

Recursive calls always go to a strictly smaller input and the base case the base case stops the recursion.
```

### Answer: trade-off statements (time vs space, simplicity vs speed) (`ans-tradeoff`)

Prefixes: `ans-tradeoff`, `svar-tradeoff`, `txt-tradeoff`, `docx-tradeoff` ...

Aliases: svar afvejning, answer trade-off, trade off, tradeoff, time versus space, afvejning tid plads, txt tradeoff, docx tradeoff

Use: Use for 'discuss' and 'why would you choose' questions. Name the gain and the price of each choice.

```text
There is a trade-off between time and space. By storing extra information, for example a hash table or a precomputed array of size n, we reduce the time from O(n) to O(1) per query, but we pay with O(n) extra memory and a more complex implementation.

The choice depends on the use: if there are many queries and memory is plentiful, the faster structure is better. If memory is limited or the input is small, the simple version is preferable, because its constant factors are smaller and it is easier to get right.
```

### Answer: how to answer an 'argue' question (`ans-verb-argue`)

Prefixes: `ans-verb-argue`, `svar-verb-argue`, `txt-verb-argue`, `docx-verb-argue` ...

Aliases: svar argumenter, answer argue, argue question, argumenter opgave, txt argue, docx argue

Use: Use for 'Argue that ...' or 'Argue for your choice'. Claim, 2-3 numbered reasons, one limitation, conclusion.

```text
Claim: the statement to be argued.

Argument:
- Reason 1: a fact or property that supports the claim, which means the consequence.
- Reason 2: a second independent reason, for example a cost bound.
- Reason 3: an assumption that makes it valid, stated explicitly.

This relies on the assumption that the condition. If it does not hold, what changes.

Therefore the statement to be argued.
```

### Answer: how to answer a 'compare' question (`ans-verb-compare`)

Prefixes: `ans-verb-compare`, `svar-verb-compare`, `txt-verb-compare`, `docx-verb-compare` ...

Aliases: svar sammenlign, answer compare, compare question, sammenlign opgave, versus, txt compare, docx compare

Use: Use for 'Compare A and B'. Same criteria for both, then a recommendation that names the situation.

```text
I compare A and B on time, space, simplicity and restrictions.

Time: A needs cost of A, while B needs cost of B. Space: A uses space of A, B uses space of B.

Simplicity and restrictions: which is easier to implement and which requires extra conditions such as sorted input or non-negative weights.

Conclusion: use A when situation, and B when other situation. For this task I choose the choice because the reason.
```

### Answer: how to answer a 'describe' question (`ans-verb-describe`)

Prefixes: `ans-verb-describe`, `svar-verb-describe`, `txt-verb-describe`, `docx-verb-describe` ...

Aliases: svar beskriv, answer describe, describe question, beskriv opgave, txt describe, docx describe

Use: Use for 'Describe X'. State what it is, how it works step by step, and one property or cost. Tailor the three parts.

```text
X is a one-sentence definition: what it is and what problem it solves.

It works as follows. Step 1: the initial state or setup. Step 2: the main repeated step and what it changes. Step 3: when it stops and what the result is.

The important properties are the key invariant or guarantee and the cost, for example O(n) time and O(1) extra space.
```

### Answer: how to answer a 'draw' question (`ans-verb-draw`)

Prefixes: `ans-verb-draw`, `svar-verb-draw`, `txt-verb-draw`, `docx-verb-draw` ...

Aliases: svar tegn, answer draw, draw question, tegn opgave, diagram step, txt draw, docx draw

Use: Use for 'Draw the tree/graph/table after ...'. One picture per step, labelled, and a final marked result.

```text
I draw the structure after each insertion, in the order the given order.

Figure 1 shows the structure after inserting first key. Figure 2 shows it after inserting second key: what changed and why.

Figure last is the final result. It satisfies the defining property, for example inorder traversal is sorted, and its height is h (counted in edges).
```

### Answer: how to give an example (`ans-verb-example`)

Prefixes: `ans-verb-example`, `svar-verb-example`, `txt-verb-example`, `docx-verb-example` ...

Aliases: svar eksempel, answer example, give an example, giv et eksempel, txt example, docx example

Use: Use for 'Give an example of ...'. The example must be concrete, small and checked against the definition.

```text
Example: a concrete small input, for instance the array [3, 1, 2] or a graph with vertices A, B, C.

Why it is an example: the definition requires the property. In this input show the property holds, with the actual numbers.

So this input satisfies the definition.
```

### Answer: how to answer an 'explain' question (`ans-verb-explain`)

Prefixes: `ans-verb-explain`, `svar-verb-explain`, `txt-verb-explain`, `docx-verb-explain` ...

Aliases: svar forklar, answer explain, explain question, forklar opgave, txt explain, docx explain

Use: Use for 'Explain how/why'. Give the answer first, then the mechanism, then a small concrete example.

```text
Short answer: the claim in one sentence.

The reason is the mechanism: which property or step causes the claim. This holds because the definition or invariant it relies on.

Example: for a small concrete input, what happens step by step and the result. This agrees with the claim above.
```

### Answer: how to answer a 'justify' question (`ans-verb-justify`)

Prefixes: `ans-verb-justify`, `svar-verb-justify`, `txt-verb-justify`, `docx-verb-justify` ...

Aliases: svar begrund, answer justify, justify question, begrund opgave, motivate, txt justify, docx justify

Use: Use for 'Justify your answer/choice'. The answer must be followed by because; never give only the result.

```text
My answer is the result or choice.

Justification: this is correct because the property or rule that forces the result. In this case the property holds since the fact from the task.

If instead the other possibility, then why it fails. So the result or choice is the right answer.
```

### Answer: how to answer a 'prove' question (`ans-verb-prove`)

Prefixes: `ans-verb-prove`, `svar-verb-prove`, `txt-verb-prove`, `docx-verb-prove` ...

Aliases: svar bevis, answer prove, prove question, bevis opgave, proof structure, txt prove, docx prove

Use: Use for 'Prove that ...'. Announce the proof method first, then follow it exactly. See the induction, contradiction and loop invariant templates.

```text
Claim: the statement to be proved.

Proof method: induction on n / contradiction / loop invariant / exchange argument / direct.

Proof. Step 1 of the proof with justification. Step 2 with justification. This gives the statement.

Every step uses only the definitions and assumptions stated above. This completes the proof.
```

### Answer: how to answer 'what is the output / result' (`ans-verb-result`)

Prefixes: `ans-verb-result`, `svar-verb-result`, `txt-verb-result`, `docx-verb-result` ...

Aliases: svar output, answer output, what is the output, hvad er resultatet, result of code, txt output, docx output

Use: Use for 'What is the output/result of this code?'. Give the result first, then the evidence from a short trace.

```text
The output is the exact output, in the exact order and format.

Explanation: the function one-sentence description of what the code computes. For the input input, the loop or recursion goes through the values ..., and finally the printed or returned value.

For a general input the function computes this general result.
```

### Answer: how to answer a 'show' question (`ans-verb-show`)

Prefixes: `ans-verb-show`, `svar-verb-show`, `txt-verb-show`, `docx-verb-show` ...

Aliases: svar vis, answer show, show question, vis at opgave, txt show, docx show

Use: Use for 'Show that ...' or 'Show how ...'. For 'show that' give a short derivation; for 'show how' give a worked example.

```text
We show that the statement.

Setup: let symbols and what they mean. We assume assumptions.

Derivation: first step, with the reason. Then second step, with the reason. Hence the result.

This is exactly the statement to be shown.
```

### Answer: how to write a trace of an algorithm (`ans-verb-trace`)

Prefixes: `ans-verb-trace`, `svar-verb-trace`, `txt-verb-trace`, `docx-verb-trace` ...

Aliases: svar trace, answer trace, trace algorithm, kørsel trin for trin, step by step execution, txt trace, docx trace

Use: Use for 'Show how the algorithm runs on ...'. Give the start state, one sentence per step with the changed variables, then the final state.

```text
Initial state: the input and the initial values of all variables.

Step 1: what is examined or chosen, and why. Now the changed variables and their new values.
Step 2: what is examined or chosen. Now the changed variables.
Step 3: next step, repeat as needed.

The algorithm stops because the stopping condition is met. The final state is the result, which is the output.
```

### Answer: short correctness statement for a simple algorithm (`ans-why-correct-short`)

Prefixes: `ans-why-correct-short`, `svar-why-correct-short`, `txt-why-correct-short`, `docx-why-correct-short` ...

Aliases: svar korrekthed kort, answer correctness short, why does it work, hvorfor virker det, correctness sketch, txt correctness, docx correctness

Use: When a full invariant proof is too long for the exam: precondition, key property, postcondition in three sentences.

```text
Correctness. Precondition: the input is .... Key property: after each iteration / each recursive call, the invariant, for example the first i elements are sorted. When the algorithm stops, the stopping condition holds, and together with the key property this gives the postcondition the output is .... The algorithm terminates because the loop variable or the input size strictly decreases.
```

## graphs

### Answer: compare BFS, Dijkstra, A* and Bellman-Ford and choose (`ans-algorithm-choice-shortest-path`)

Prefixes: `ans-algorithm-choice-shortest-path`, `svar-algorithm-choice-shortest-path`, `txt-algorithm-choice-shortest-path`, `docx-algorithm-choice-shortest-path` ...

Aliases: svar vaelg algoritme korteste vej, answer bfs vs dijkstra vs astar, forklaring fordele ulemper bfs dijkstra, txt algorithm choice, docx pros cons shortest path, which algorithm

Use: Exam Q4c: pros and cons of each and the graph features that decide. Tailor the final recommendation.

```text
Comparison
The choice depends on whether the graph is weighted, whether weights can be negative, whether a good heuristic exists, and whether we need one goal or all vertices.
- BFS: time \( O(V+E) \). Finds the path with the fewest edges, which is a cheapest path only when the graph is unweighted or all weights are equal. Pro: simple and fastest. Con: ignores weights, so on a weighted graph it can return an expensive route.
- Dijkstra: time \( O((V+E)\log V) \) with a binary heap. Finds cheapest paths to all vertices, for non-negative weights. Pro: correct on any weighted graph with non-negative weights, no extra information needed. Con: expands vertices in all directions, also away from the goal, and fails with negative weights.
- A*: same worst case as Dijkstra. Finds a cheapest path to one goal if the heuristic is admissible. Pro: usually expands far fewer vertices. Con: needs a heuristic such as coordinates, handles one goal, and gives wrong results with an inadmissible heuristic.
- Bellman-Ford: time \( O(VE) \). Handles negative weights and detects negative cycles, but is slower.
Features that decide
Weighted or unweighted, negative weights, coordinates for a heuristic, one goal or many, size and density of the graph, and whether an approximate answer is enough.
Choice for this task
The graph is weighted with non-negative distances and coordinates are available, so I would use A* with the Euclidean heuristic; Dijkstra is the safe alternative if no coordinates exist.
```

### Answer: A* search, heuristic, admissible and consistent (`ans-astar`)

Prefixes: `ans-astar`, `svar-astar`, `txt-astar`, `docx-astar` ...

Aliases: svar a stjerne, answer a star heuristic admissible, forklaring A* heuristik, txt astar, docx a* search, a*

Use: Course covers A*. Tailor the heuristic: Euclidean distance on a map with coordinates; weights must not be smaller than the straight-line distance.

```text
Idea
A* finds a shortest path from a start vertex s to one goal vertex t. It works like Dijkstra but orders the priority queue by
\[ f(n) = g(n) + h(n) \]
where \( g(n) \) is the cost of the best path found so far from s to n, and \( h(n) \) is a heuristic estimate of the cheapest cost from n to t. The search stops when t is extracted from the queue. With \( h(n) = 0 \) for all n, A* is exactly Dijkstra.
Conditions for optimality
- Admissible: \( h(n) \le h^*(n) \) for all n, where \( h^*(n) \) is the true cheapest cost from n to t. The heuristic never overestimates. Then A* returns an optimal path.
- Consistent: \( h(n) \le w(n,m) + h(m) \) for every edge (n, m), and \( h(t) = 0 \). A consistent heuristic is admissible, and with it each vertex is expanded at most once.
Heuristic for this task
Straight-line (Euclidean) distance to the goal is admissible, because no path between two points is shorter than the straight line, provided the edge weights are measured in the same unit and are at least the straight-line distance between their end points. (Manhattan distance is admissible only if movement is restricted to horizontal and vertical steps.)
Why use A*
The heuristic steers the search towards the goal, so fewer vertices are expanded than with Dijkstra, which expands in all directions. In the worst case, with a poor heuristic, A* is no better than Dijkstra, \( O((V+E)\log V) \) with a binary heap. It needs a heuristic (coordinates) and handles one goal at a time.
```

### Answer: Bellman-Ford idea, running time and negative cycle detection (`ans-bellman-ford`)

Prefixes: `ans-bellman-ford`, `svar-bellman-ford`, `txt-bellman-ford`, `docx-bellman-ford` ...

Aliases: svar bellman ford, answer bellman-ford negative cycle, forklaring negative cyklus, txt bellman ford O(VE), docx bellman-ford, bellman ford

Use: Use when the graph may have negative weights. Includes why V-1 rounds are enough.

```text
Claim
Bellman-Ford finds the shortest distances from a source s to all vertices in \( O(VE) \) time and \( O(V) \) space, also when edges have negative weights, and it detects a negative cycle that is reachable from s.
Algorithm
- Set \( dist[s] = 0 \) and all other distances to infinity.
- Repeat \( V-1 \) times: relax every edge (u, v), that is, if \( dist[u] + w(u,v) < dist[v] \) then update \( dist[v] \) and \( prev[v] \).
- Do one more pass over all edges. If any edge can still be relaxed, the graph has a negative cycle reachable from s, and the distances are not defined. Otherwise the distances are correct.
Why V-1 rounds are enough
If there is no negative cycle, a shortest path to any vertex is simple, so it has at most \( V-1 \) edges. After round i, every vertex whose shortest path has at most i edges has its correct distance (induction on i: the last edge of the path is relaxed in round i, using the correct distance of its predecessor). Hence after \( V-1 \) rounds all distances are correct and no edge can be relaxed further.
Why the extra pass detects a negative cycle
If a reachable negative cycle exists, going around it lowers the total weight, so some edge on it can always be relaxed again, however many rounds we run.
Running time
Each pass costs \( O(E) \) and there are V passes, so \( O(VE) \). Dijkstra is faster, \( O((V+E)\log V) \), but needs non-negative weights.
```

### Answer: BFS running time and space with the argument (`ans-bfs-complexity`)

Prefixes: `ans-bfs-complexity`, `svar-bfs-complexity`, `txt-bfs-complexity`, `docx-bfs-complexity` ...

Aliases: svar bfs tid, answer bfs complexity, forklaring bfs kompleksitet, txt bfs O(V+E), docx bfs running time, bfs runtime

Use: State the assumption (adjacency list). With a matrix the answer changes to O(V^2); a sentence for that is included.

```text
Claim
BFS runs in \( O(V+E) \) time and uses \( O(V) \) extra space, when the graph is stored as an adjacency list. Here V is the number of vertices and E the number of edges.
Justification
- Each vertex is put in the queue at most once, because it is marked visited at the moment it is queued. So there are at most V queue insertions and V removals, each \( O(1) \). This gives \( O(V) \).
- When a vertex u is removed, we scan its adjacency list once, which costs \( O(\deg(u)) \). Summing over all vertices:
\[ \sum_{u \in V} \deg(u) = E \quad \text{(directed)} \qquad \text{or} \qquad 2E \quad \text{(undirected)} \]
so every edge is looked at once in a directed graph and twice in an undirected graph. This gives \( O(E) \).
- Initialising the arrays visited, dist and prev costs \( O(V) \).
In total \( O(V) + O(E) = O(V+E) \). The bound is the same in the best, average and worst case when the whole graph is reachable (if BFS stops early at a goal, the best case can be smaller).
Space
The arrays and the queue hold at most V entries, so \( O(V) \) extra space (the graph itself takes \( O(V+E) \)).
With an adjacency matrix the neighbours of u are found by scanning a row of length V, so the total becomes \( O(V^2) \).
```

### Answer: how breadth-first search works (`ans-bfs-how`)

Prefixes: `ans-bfs-how`, `svar-bfs-how`, `txt-bfs-how`, `docx-bfs-how` ...

Aliases: svar bredde foerst soegning, answer explain BFS, forklaring BFS, txt bfs, docx bfs explanation, breadth first

Use: Short prose description of BFS with its data structures. Add the trace of the specific graph after it.

```text
Idea
Breadth-first search (BFS) explores a graph in layers around a start vertex s: first s, then all vertices one edge away, then all vertices two edges away, and so on.
Step-by-step
- Mark every vertex as unvisited, set \( dist[s] = 0 \), mark s as visited and put s in a FIFO queue.
- While the queue is not empty: remove the vertex u at the front. For every neighbour v of u that is not visited, mark v as visited, set \( dist[v] = dist[u] + 1 \), set \( prev[v] = u \) and put v at the back of the queue.
- When the queue is empty, every vertex reachable from s has been visited exactly once.
Because the queue is first-in first-out, all vertices at distance d are removed before any vertex at distance \( d+1 \). The visited marks prevent a vertex from being queued twice, so the search also terminates on graphs with cycles.
Result for this graph
Starting at A, the order in which the vertices are removed from the queue is A, B, C, D, E.
```

### Answer: why BFS finds shortest paths in unweighted graphs (layer argument) (`ans-bfs-shortest-unweighted`)

Prefixes: `ans-bfs-shortest-unweighted`, `svar-bfs-shortest-unweighted`, `txt-bfs-shortest-unweighted`, `docx-bfs-shortest-unweighted` ...

Aliases: svar bfs korteste vej, answer bfs shortest path, forklaring bfs lag bevis, txt bfs correctness, docx bfs shortest, bfs layers

Use: Also state the limit: fewest edges, not least weight. Use for 'what does BFS give' and 'why not BFS on a weighted graph'.

```text
Claim
In an unweighted graph, BFS from s computes for every reachable vertex v the smallest number of edges \( \delta(s, v) \) on any path from s to v, and the predecessor pointers give such a path.
Justification
Define layer \( L_d \) as the set of vertices with \( \delta(s, v) = d \). We show by induction on d that BFS removes the vertices of \( L_d \) from the queue after those of \( L_{d-1} \) and assigns them \( dist = d \).
- Base: \( L_0 = \{ s \} \) and \( dist[s] = 0 \).
- Step: every vertex in \( L_{d} \) has a neighbour in \( L_{d-1} \). The queue is first-in first-out, so all vertices of \( L_{d-1} \) are processed before any vertex of \( L_{d} \) (they were queued earlier). The first time a vertex v of \( L_d \) is discovered it is from a vertex u of \( L_{d-1} \) with \( dist[u] = d-1 \), so \( dist[v] = d \). It cannot be discovered earlier, because that would give a path with fewer than d edges.
Following prev from v back to s gives a path with exactly \( dist[v] \) edges, which is therefore a shortest path.
Limit
BFS minimises the number of edges, not the total weight. On a weighted graph it can return a path that has few edges but a large weight, so Dijkstra must be used there (unless all weights are equal).
```

### Answer: bidirectional BFS idea, correctness and gain (`ans-bidirectional-bfs`)

Prefixes: `ans-bidirectional-bfs`, `svar-bidirectional-bfs`, `txt-bidirectional-bfs`, `docx-bidirectional-bfs` ...

Aliases: svar tovejs bfs, answer bidirectional search, forklaring bidirektional soegning, txt bidirectional bfs, docx bidirectional bfs, two-sided bfs

Use: Exam question: modify BFS to search from both ends. Works for unweighted graphs; for directed graphs the backward search must follow edges in reverse.

```text
Idea
Bidirectional BFS runs two breadth-first searches at the same time: one forward from the source s and one backward from the target t, each with its own queue, visited set and distance array. When one search reaches a vertex that the other has already visited, the two searches have met.
Step-by-step
- Expand the two searches one full layer at a time (or always expand the smaller frontier).
- If a vertex m is discovered by the forward search and has already been visited by the backward search (or the other way around), the path from s to m joined with the path from m to t is a candidate.
- The shortest length is \( dist_s[m] + dist_t[m] \), minimised over all meeting vertices found while finishing the layer that caused the first meeting. (Stopping at the very first meeting without finishing the layer can return a path that is one edge too long.)
Why it helps
If the shortest path has length d and each vertex has about b neighbours, a normal BFS visits about \( b^d \) vertices, while the two searches each go only to depth \( d/2 \) and visit about \( 2 b^{d/2} \) vertices. In the worst case, the running time is still \( O(V+E) \).
Applied to this graph, the searches meet at vertex p3 after 3 rounds, and the shortest path has length 6.
```

### Answer: find connected components (`ans-connected-components`)

Prefixes: `ans-connected-components`, `svar-connected-components`, `txt-connected-components`, `docx-connected-components` ...

Aliases: svar sammenhaengende komponenter, answer connected components, forklaring komponenter, txt components bfs dfs, docx connected components, is graph connected

Use: Undirected graphs. For directed graphs the question is about strongly connected components, which needs two DFS passes.

```text
Definition
A connected component of an undirected graph is a maximal set of vertices in which every two vertices are joined by a path. The graph is connected if it has exactly one component.
Method with BFS or DFS
- Set component[v] = unassigned for all vertices and a counter \( c = 0 \).
- For each vertex v in turn: if v is unassigned, increase c, and run BFS (or DFS) from v, giving every vertex it reaches the label c.
- When all vertices are labelled, c is the number of components, and vertices with the same label are connected.
Why it is correct
A search from v reaches exactly the vertices that have a path from v, which is the component of v. A vertex that is already labelled was reached from an earlier start, so it is never searched twice.
Running time
Each vertex is started or reached once and each adjacency list is scanned once, so \( O(V+E) \) time and \( O(V) \) space.
Alternative
With union-find, start with V single sets and call union(u, v) for every edge. The components are the final sets. This costs \( O(E \cdot \alpha(V)) \), which is almost linear, and works when edges arrive one at a time.
```

### Answer: the cut property of minimum spanning trees (`ans-cut-property`)

Prefixes: `ans-cut-property`, `svar-cut-property`, `txt-cut-property`, `docx-cut-property` ...

Aliases: svar snit egenskab, answer cut property mst, forklaring cut property bevis, txt cut property, docx mst cut, light edge

Use: This is the correctness basis for both Prim and Kruskal. Use the exchange proof.

```text
Definition
A cut of a graph is a split of the vertices into two non-empty sets S and \( V \setminus S \). An edge crosses the cut if it has one end in each set.
Cut property
Let A be a set of edges that is part of some minimum spanning tree, and let (S, \( V \setminus S \)) be a cut that no edge of A crosses. Then the lightest edge e that crosses the cut can be added to A, and \( A \cup \{e\} \) is still part of some minimum spanning tree. If e is the unique lightest crossing edge, it belongs to every minimum spanning tree.
Proof (exchange argument)
Let T be a minimum spanning tree that contains A. If e is in T we are done. Otherwise adding e to T creates a cycle. That cycle crosses the cut at e and must cross it again at another edge f of T. Then \( w(e) \le w(f) \), since e is the lightest crossing edge. Remove f and add e:
\[ T' = T - \{f\} + \{e\}, \qquad w(T') = w(T) - w(f) + w(e) \le w(T) \]
T' is still a spanning tree (it is connected and has \( V-1 \) edges), contains A (f is not in A, because A has no crossing edge), and is not heavier than T. So T' is also a minimum spanning tree and contains e.
Use
Prim chooses the cut to be the tree built so far against the rest. Kruskal chooses the cut to be one component of the current forest against the rest.
```

### Answer: detect a cycle in a directed graph (`ans-cycle-detection-directed`)

Prefixes: `ans-cycle-detection-directed`, `svar-cycle-detection-directed`, `txt-cycle-detection-directed`, `docx-cycle-detection-directed` ...

Aliases: svar cyklus rettet graf, answer find cycle directed graph, forklaring cykel dirigeret, txt cycle detection directed, docx cycle directed, back edge

Use: Grey/black colouring is the key. A visited vertex is not enough in a directed graph (cross and forward edges are fine).

```text
Method
A directed graph has a cycle if and only if DFS finds a back edge, that is, an edge to a vertex that is still on the current recursion path. Use three states for each vertex: white (unvisited), grey (its DFS call is active) and black (finished).
- DFS(u): colour u grey. For each edge (u, v): if v is grey, report a cycle; if v is white, call DFS(v). Afterwards colour u black.
- Run DFS from every white vertex.
Why it is correct
- If DFS meets a grey vertex v from u, then v is an ancestor of u in the DFS tree, so there is a path from v to u. Together with the edge (u, v) this is a directed cycle.
- Conversely, suppose a cycle exists and let v be the first vertex of the cycle that DFS discovers. All other vertices on the cycle are reachable from v and white at that time, so they become descendants of v. The vertex u just before v on the cycle is then a descendant, and when DFS examines the edge (u, v), v is still grey. So the back edge is found.
A visited vertex alone is not enough: an edge to a black vertex is a forward or cross edge and does not give a cycle.
Running time
\( O(V+E) \) with an adjacency list; space \( O(V) \).
```

### Answer: detect a cycle in an undirected graph (`ans-cycle-detection-undirected`)

Prefixes: `ans-cycle-detection-undirected`, `svar-cycle-detection-undirected`, `txt-cycle-detection-undirected`, `docx-cycle-detection-undirected` ...

Aliases: svar cyklus udirigeret, answer find cycle undirected graph, forklaring cykel detektion, txt cycle detection undirected, docx cycle undirected, cycle dfs undirected

Use: Exam: re-exam 2026 asked for cycle detection with DFS. Remember the parent exception.

```text
Method
To find out whether an undirected graph has a cycle, run DFS from every unvisited vertex and pass the parent of each vertex along in the recursive call.
- When DFS is at vertex u and looks at a neighbour v:
- If v is unvisited, call DFS(v) with parent u.
- If v is visited and v is not the parent of u, then there is a cycle: the path in the DFS tree from v down to u together with the edge (u, v) forms it.
- If v is the parent of u, ignore it, since that edge is the one we just came along.
- If the search ends without such an edge, the graph has no cycle (it is a forest).
Why it is correct
In an undirected graph every non-tree edge goes between an ancestor and a descendant, so a visited neighbour that is not the parent is an ancestor reached by a back edge, which closes a cycle. If there is no such edge, all edges are tree edges and a graph that consists only of tree edges has no cycle.
Running time
\( O(V+E) \) with an adjacency list, since it is a normal DFS with \( O(1) \) extra work per edge. Observation: a connected graph with \( E \ge V \) edges always has a cycle, so we can stop early when this holds. If parallel edges are allowed, compare edges instead of parent vertices.
```

### Answer: the cycle property of minimum spanning trees (`ans-cycle-property`)

Prefixes: `ans-cycle-property`, `svar-cycle-property`, `txt-cycle-property`, `docx-cycle-property` ...

Aliases: svar cyklus egenskab, answer cycle property mst, forklaring cycle property, txt cycle property, docx mst cycle, heaviest edge cycle

Use: Explains why Kruskal may skip an edge that closes a cycle.

```text
Cycle property
In a weighted undirected graph, if an edge e is the heaviest edge on some cycle, and it is strictly heavier than every other edge of that cycle, then e does not belong to any minimum spanning tree.
Proof
Suppose a minimum spanning tree T contains e. Removing e splits T into two components. The rest of the cycle is a path between the two end points of e, so it contains another edge f that connects the two components. Then
\[ T' = T - \{e\} + \{f\}, \qquad w(T') = w(T) - w(e) + w(f) < w(T) \]
because \( w(f) < w(e) \). T' is a spanning tree that is lighter than T, which contradicts that T is minimum. So e is not in any minimum spanning tree.
Use
Kruskal's algorithm considers the edges in increasing weight order and skips an edge whose end points are already in the same component. That edge would close a cycle in which it is the heaviest edge among the edges already chosen, so skipping it is safe. (If the weights are not distinct, an edge that ties for heaviest may be skipped without making the tree heavier, but it may not be the only choice.)
```

### Answer: DFS running time and space with the argument (`ans-dfs-complexity`)

Prefixes: `ans-dfs-complexity`, `svar-dfs-complexity`, `txt-dfs-complexity`, `docx-dfs-complexity` ...

Aliases: svar dfs tid, answer dfs complexity, forklaring dfs kompleksitet, txt dfs O(V+E), docx dfs running time, dfs runtime

Use: Assumes adjacency list. Mention the recursion depth, which can be V on a path graph.

```text
Claim
DFS runs in \( O(V+E) \) time on a graph stored as an adjacency list, and uses \( O(V) \) extra space in the worst case. V is the number of vertices and E the number of edges.
Justification
- DFS is called on a vertex only if it is unvisited, and it is marked visited at the start of the call. So the body of DFS runs exactly once per vertex, which gives \( O(V) \) work for the calls themselves.
- Inside the call for u we scan the adjacency list of u once, costing \( O(\deg(u)) \). Since
\[ \sum_{u \in V} \deg(u) = E \quad \text{(directed)} \qquad \text{or} \qquad 2E \quad \text{(undirected)} \]
all adjacency lists together are scanned in \( O(E) \) time. Edges to already visited vertices cost \( O(1) \) each and do not start a new call.
- Initialising the visited array costs \( O(V) \).
Total: \( O(V+E) \), in the best, average and worst case when the whole graph is explored.
Space
The visited and prev arrays take \( O(V) \). The recursion depth equals the length of the current path, which is at most V, reached for example on a path graph. So the call stack takes \( O(V) \) in the worst case.
With an adjacency matrix the time becomes \( O(V^2) \).
```

### Answer: DFS edge classification and what DFS is used for (`ans-dfs-edge-classification`)

Prefixes: `ans-dfs-edge-classification`, `svar-dfs-edge-classification`, `txt-dfs-edge-classification`, `docx-dfs-edge-classification` ...

Aliases: svar dfs kanttyper, answer tree back forward cross edges, forklaring dfs anvendelse, txt dfs edge types, docx dfs uses, dfs applications

Use: Use for questions about what DFS can be used for or how to detect cycles. Colours: white = unvisited, grey = on the current path, black = finished.

```text
Edge classification
Colour a vertex white while unvisited, grey while its DFS call is active (it is on the current path), and black when its call has finished. When DFS follows an edge (u, v) from u:
- Tree edge: v is white. The edge is used to discover v and is part of the DFS tree.
- Back edge: v is grey. The edge goes to an ancestor of u, so it closes a cycle.
- Forward edge: v is black and was discovered after u. It goes from u to a descendant that is not a child. (Directed graphs only.)
- Cross edge: v is black and was discovered before u, in a different branch. (Directed graphs only.)
In an undirected graph only tree edges and back edges occur, where the edge back to the parent does not count as a back edge.
Uses of DFS
- Cycle detection: a directed graph has a cycle if and only if DFS finds a back edge. An undirected graph has a cycle if and only if DFS finds an edge to a visited vertex other than the parent.
- Topological sorting of a DAG: list vertices in decreasing finish time.
- Connected components (undirected) or reachability: each DFS start covers one component.
- Strongly connected components (two DFS passes), and finding paths or solving maze and backtracking problems.
All of these run in \( O(V+E) \).
```

### Answer: how depth-first search works (`ans-dfs-how`)

Prefixes: `ans-dfs-how`, `svar-dfs-how`, `txt-dfs-how`, `docx-dfs-how` ...

Aliases: svar dybde foerst soegning, answer explain DFS, forklaring DFS, txt dfs, docx dfs explanation, depth first

Use: Prose description with discovery and finish times. DFS uses recursion (call stack) or an explicit stack.

```text
Idea
Depth-first search (DFS) follows one path as far as possible before backing up. From the current vertex it moves to an unvisited neighbour; when a vertex has no unvisited neighbours left, the search returns to the vertex it came from and tries the next neighbour.
Step-by-step
- Mark all vertices as unvisited. Start DFS in the start vertex s.
- DFS(u): mark u as visited and record its discovery time. For each neighbour v of u: if v is unvisited, set \( prev[v] = u \) and call DFS(v). When all neighbours are handled, record the finish time of u and return.
- To cover a graph that is not connected, start a new DFS from every vertex that is still unvisited after the previous search has finished.
The recursion is the stack: the current path from the start vertex to u is exactly the set of active calls. An explicit stack gives the same running time but may visit neighbours in a different order.
Result for this graph
With neighbours taken in alphabetical order, the visit order is A, B, D, C, E.
```

### Answer: Dijkstra running time with array, binary heap and Fibonacci heap (`ans-dijkstra-complexity`)

Prefixes: `ans-dijkstra-complexity`, `svar-dijkstra-complexity`, `txt-dijkstra-complexity`, `docx-dijkstra-complexity` ...

Aliases: svar dijkstra tid, answer dijkstra complexity, forklaring dijkstra kompleksitet, txt dijkstra O((V+E) log V), docx dijkstra running time, dijkstra runtime

Use: Gives all three variants with the counting argument. Pick the one that matches the code in the task.

```text
Claim
Dijkstra's algorithm runs in \( O((V+E) \log V) \) time with a binary heap, \( O(V^2) \) time with an unsorted array, and \( O(E + V \log V) \) with a Fibonacci heap. The space is \( O(V) \) for dist, prev and the queue, plus the graph. V is the number of vertices and E the number of edges, and the graph is stored as an adjacency list.
Justification
The algorithm performs V extract-min operations (one per vertex) and at most E decrease-key operations (one per successful relaxation, at most one per edge). So the total cost is
\[ V \cdot T_{extract} + E \cdot T_{decrease} \]
- Unsorted array: extract-min scans all entries, \( T_{extract} = O(V) \), and decrease-key is \( O(1) \). Total \( O(V^2 + E) = O(V^2) \), since \( E = O(V^2) \). This is best for dense graphs.
- Binary heap: both operations cost \( O(\log V) \). Total \( O(V \log V + E \log V) = O((V+E) \log V) \). On a connected graph \( E \ge V - 1 \), so this is \( O(E \log V) \). On a sparse graph with \( E = O(V) \) it is \( O(V \log V) \).
- Fibonacci heap: extract-min is \( O(\log V) \) amortised and decrease-key is \( O(1) \) amortised, giving \( O(E + V \log V) \). It is rarely faster in practice because of large constants.
If a heap without decrease-key is used, a vertex may be inserted several times (up to E entries), but \( \log E \le 2 \log V \), so the bound stays \( O((V+E) \log V) \).
The best, average and worst case have the same order when the whole graph is processed. With a binary heap on this graph, \( V = 1000 \) and \( E = 3000 \) give roughly \( (V+E) \log_2 V \approx 40000 \) steps.
```

### Answer: Dijkstra correctness invariant (`ans-dijkstra-correctness`)

Prefixes: `ans-dijkstra-correctness`, `svar-dijkstra-correctness`, `txt-dijkstra-correctness`, `docx-dijkstra-correctness` ...

Aliases: svar dijkstra korrekthed, answer why dijkstra correct, forklaring dijkstra bevis invariant, txt dijkstra proof, docx dijkstra correctness, dijkstra invariant

Use: Proof by contradiction on the first wrongly finalised vertex. Needs non-negative weights, which is used in the last step.

```text
Claim
When Dijkstra extracts a vertex u from the priority queue, \( dist[u] \) equals the true shortest distance \( \delta(s, u) \). The weights must be non-negative.
Invariant
For every vertex already extracted, \( dist \) is final and correct; for every other vertex, \( dist[v] \) is the length of the shortest path from s that uses only extracted vertices as intermediate vertices.
Proof sketch
Assume u is the first extracted vertex with \( dist[u] > \delta(s, u) \). Take a true shortest path from s to u, and let y be the first vertex on it that is not extracted, with x its predecessor, which is extracted. Since x was correctly finalised and the edge (x, y) was relaxed when x was extracted, \( dist[y] = \delta(s, y) \). Because all weights are non-negative, \( \delta(s, y) \le \delta(s, u) \). Then
\[ dist[y] = \delta(s,y) \le \delta(s,u) < dist[u] \]
so y has a smaller key than u. But Dijkstra extracted u and not y, which means \( dist[u] \le dist[y] \). This is a contradiction, so u cannot exist.
Where non-negativity is used
The step \( \delta(s,y) \le \delta(s,u) \) holds only if the rest of the path from y to u cannot have a negative weight.
Conclusion
Each vertex is extracted once and then never changes, so at the end all distances are correct.
```

### Answer: Dijkstra's algorithm idea and assumptions (`ans-dijkstra-idea`)

Prefixes: `ans-dijkstra-idea`, `svar-dijkstra-idea`, `txt-dijkstra-idea`, `docx-dijkstra-idea` ...

Aliases: svar dijkstra idee, answer explain dijkstra, forklaring dijkstra korteste vej, txt dijkstra, docx dijkstra, shortest path single source

Use: Start with the assumptions an examiner wants stated: weighted, non-negative, single source.

```text
Problem and assumptions
Dijkstra's algorithm solves the single-source shortest path problem: given a weighted graph \( G = (V, E) \) with source s, it finds the minimum total weight \( dist[v] \) from s to every vertex v. It assumes that all edge weights are non-negative; the graph may be directed or undirected.
Idea
The algorithm keeps for every vertex a tentative distance \( dist[v] \) (initially 0 for s and infinity for all others) and a priority queue ordered by this value. It repeatedly takes the unfinished vertex u with the smallest tentative distance, declares \( dist[u] \) final, and relaxes all edges (u, v):
\[ \text{if } dist[u] + w(u,v) < dist[v] \text{ then } dist[v] = dist[u] + w(u,v), \; prev[v] = u \]
Step-by-step
- Set \( dist[s] = 0 \), all other distances to infinity, and put all vertices in the priority queue.
- While the queue is not empty: extract the vertex u with the smallest dist and relax every outgoing edge of u.
- At the end \( dist \) holds the shortest distances, and following prev from a vertex back to s gives a shortest path (reverse it to read it from s).
Vertices that cannot be reached from s keep the distance infinity.
```

### Answer: why Dijkstra fails with negative edge weights (counterexample) (`ans-dijkstra-negative`)

Prefixes: `ans-dijkstra-negative`, `svar-dijkstra-negative`, `txt-dijkstra-negative`, `docx-dijkstra-negative` ...

Aliases: svar dijkstra negative kanter, answer dijkstra negative weights, forklaring negative vaegte, txt dijkstra negative, docx dijkstra counterexample, negative edge

Use: Concrete counterexample with three vertices; check the numbers if you change them.

```text
Claim
Dijkstra's algorithm can give wrong answers when the graph has an edge with negative weight.
Reason
Dijkstra finalises the distance of a vertex when it is extracted, because it assumes that any other route to it must pass through vertices that are at least as far away, and adding more edges can only increase the length. A negative edge breaks this assumption: a longer route can become shorter after a later negative edge.
Counterexample
Take a directed graph with vertices s, a and b and edges s to a with weight 2, s to b with weight 3, and b to a with weight -2.
- Dijkstra starts with \( dist[s] = 0 \). It relaxes the edges from s: \( dist[a] = 2 \) and \( dist[b] = 3 \).
- It extracts a, the smallest, and finalises \( dist[a] = 2 \). Then it extracts b and relaxes the edge to a, but a is already finalised and is not updated (or is not re-extracted).
- The true shortest path to a is s, b, a with weight \( 3 + (-2) = 1 \), which is less than 2. So the result for a is wrong.
Remedy
Use Bellman-Ford, which allows negative weights and detects negative cycles, in \( O(VE) \) time. Adding a constant to all weights does not help, because paths with more edges are then penalised more.
```

### Answer: Floyd-Warshall idea, recurrence and running time (`ans-floyd-warshall`)

Prefixes: `ans-floyd-warshall`, `svar-floyd-warshall`, `txt-floyd-warshall`, `docx-floyd-warshall` ...

Aliases: svar floyd warshall, answer all pairs shortest path, forklaring alle par korteste vej, txt floyd warshall O(V^3), docx floyd-warshall, apsp

Use: Exam E2023 asked for the all-pairs method. State why it fits (all pairs, matrix input, small V).

```text
Claim
Floyd-Warshall computes the shortest distance between every pair of vertices in \( \Theta(V^3) \) time and \( \Theta(V^2) \) space. It allows negative edge weights but no negative cycles.
Idea
Number the vertices 1 to V. Let \( d_k[i][j] \) be the length of the shortest path from i to j that uses only vertices 1 to k as intermediate vertices. Then
\[ d_k[i][j] = \min \left( d_{k-1}[i][j], \; d_{k-1}[i][k] + d_{k-1}[k][j] \right) \]
because a shortest path either does not use vertex k (first case) or passes through k once, in which case it is a shortest path from i to k followed by a shortest path from k to j, both using only vertices below k.
Base case: \( d_0[i][j] \) is the weight of the edge from i to j, 0 if \( i = j \), and infinity if there is no edge.
Algorithm
Three nested loops over k, then i, then j (k must be the outermost loop), updating the matrix in place. After the loop, \( d[i][j] \) is the shortest distance. If some \( d[i][i] < 0 \), there is a negative cycle.
Running time
There are \( V^3 \) iterations, each \( O(1) \), so \( \Theta(V^3) \) in the best, average and worst case. The space is the V by V matrix.
When to use it
All pairs are needed, the graph is dense or small, or the input is already a matrix. For sparse graphs with non-negative weights, running Dijkstra from every vertex costs \( O(V(V+E)\log V) \), which is better.
```

### Answer: graph definitions (directed, weighted, simple, connected, cycle, DAG, degree) (`ans-graph-definitions`)

Prefixes: `ans-graph-definitions`, `svar-graph-definitions`, `txt-graph-definitions`, `docx-graph-definitions` ...

Aliases: svar graf definitioner, answer graph terminology, forklaring graf begreber, txt graph definition, docx graph definition, dag definition

Use: Paste the definitions the question needs and delete the rest. Always say which kind of graph you assume (directed or undirected, weighted or not).

```text
Definition
A graph \( G = (V, E) \) consists of a set of vertices V and a set of edges E, where each edge connects two vertices. We write \( V \) for the number of vertices and \( E \) for the number of edges when we analyse running times.
- Undirected graph: an edge \( \{u, v\} \) has no direction, so it can be used both from u to v and from v to u.
- Directed graph: an edge \( (u, v) \) goes from u to v only.
- Weighted graph: every edge has a weight \( w(u,v) \), for example distance, time or cost. In an unweighted graph every edge counts as 1.
- Simple graph: no self-loops (an edge from a vertex to itself) and at most one edge between the same pair of vertices.
- Path: a sequence of vertices where each consecutive pair is joined by an edge. Its length is the number of edges (unweighted) or the sum of the weights (weighted).
- Cycle: a path of at least one edge that starts and ends in the same vertex and repeats no other vertex.
- Connected: in an undirected graph, there is a path between every pair of vertices.
- DAG: a directed graph with no directed cycle.
- Degree: the number of edges at a vertex. In a directed graph we separate in-degree and out-degree.
In this task I assume that the graph is undirected, weighted, simple and connected.
```

### Answer: model a map or network as a graph (`ans-graph-model-map`)

Prefixes: `ans-graph-model-map`, `svar-graph-model-map`, `txt-graph-model-map`, `docx-graph-model-map` ...

Aliases: svar graf model, answer model as graph, forklaring modeller graf kort, txt graph model, docx graph modelling, model graph

Use: Typical exam task: nodes, edges, directed or not, weights, small example subgraph. Replace all bracketed parts with the concrete map.

```text
Graph model
I model the map as a weighted graph \( G = (V, E) \).
- Vertices: each junction, building entrance or station. Each vertex represents one physical place where a choice of direction or a stop is possible.
- Edges: a direct path between two neighbouring places with no other vertex in between.
- Directed or undirected: the graph is undirected, because every connection can be travelled in both directions. A one-way connection would be modelled as a directed edge.
- Weights: the weight of an edge is the travel distance in metres (or travel time in minutes). The weight of a path is the sum of its edge weights, so a cheapest path is a shortest route. All weights are non-negative, which Dijkstra and A* require.
Example
A connected subgraph of five neighbouring vertices is A, B, C, D, E with edges A-B (40), B-C (25), B-D (30), C-D (15), D-E (50).
The graph is connected and sparse: each vertex has only a few neighbours, so \( E = O(V) \).
```

### Answer: sparse versus dense graphs and the maximum number of edges (`ans-graph-sparse-dense`)

Prefixes: `ans-graph-sparse-dense`, `svar-graph-sparse-dense`, `txt-graph-sparse-dense`, `docx-graph-sparse-dense` ...

Aliases: svar sparse dense, answer sparse graph, forklaring tynd tæt graf, txt dense graph, docx sparse dense, max edges

Use: Use when you must justify list versus matrix or state E in terms of V. Tailor the example graph.

```text
Definition
Let V be the number of vertices and E the number of edges of a simple graph. The maximum number of edges is
\[ \frac{V(V-1)}{2} \]
in an undirected graph, because each of the V vertices can be joined to the other \( V-1 \) vertices and every edge is counted twice. In a directed graph the maximum is
\[ V(V-1) \]
because (u, v) and (v, u) are different edges. In both cases \( E = O(V^2) \).
A graph is sparse if \( E = O(V) \), that is, the number of edges grows at most linearly with the number of vertices. A graph is dense if \( E = \Theta(V^2) \), that is, a constant fraction of all possible edges is present.
Why it matters
Running times such as \( O(V+E) \) become \( O(V) \) on a sparse graph and \( O(V^2) \) on a dense graph. A road or underground map is sparse, because each junction or station has only a few neighbours (degree at most a small constant), so \( E = O(V) \).
```

### Answer: Kruskal's algorithm, correctness and running time (`ans-kruskal`)

Prefixes: `ans-kruskal`, `svar-kruskal`, `txt-kruskal`, `docx-kruskal` ...

Aliases: svar kruskal, answer kruskal algorithm, forklaring kruskals algoritme mst, txt kruskal, docx kruskal mst, kruskal running time

Use: Shows why log E equals O(log V). Pair it with ans-union-find.

```text
Idea
Kruskal's algorithm builds a minimum spanning tree of a weighted undirected graph by sorting all edges by weight and adding them one by one, skipping any edge that would close a cycle.
Step-by-step
- Sort the edges in non-decreasing order of weight.
- Start with V single-vertex sets in a union-find structure.
- For each edge (u, v) in sorted order: if find(u) differs from find(v), add the edge to the tree and call union(u, v). Otherwise skip it.
- Stop when the tree has \( V-1 \) edges. If the graph is not connected, the result is a minimum spanning forest.
Correctness
When an edge (u, v) joins two different components, consider the cut formed by the component of u against the rest. No chosen edge crosses it, and (u, v) is the lightest remaining edge that crosses it (all lighter edges were already considered and either added or skipped because they stayed inside a component). By the cut property it is safe. Skipped edges close cycles in which they are the heaviest, so by the cycle property they are not needed.
Running time
- Sorting: \( O(E \log E) \).
- At most E find and union operations on union-find with path compression and union by rank: \( O(E \cdot \alpha(V)) \), almost linear.
Since \( E \le V^2 \), we have \( \log E \le 2 \log V \), so \( O(E \log E) = O(E \log V) \). The sorting dominates, so the total is \( O(E \log V) \). The space is \( O(V + E) \).
```

### Answer: layered graph model for line changes (transfer penalties) (`ans-layered-graph-transfers`)

Prefixes: `ans-layered-graph-transfers`, `svar-layered-graph-transfers`, `txt-layered-graph-transfers`, `docx-layered-graph-transfers` ...

Aliases: svar lagdelt graf skift, answer graph model transfer time, forklaring linjeskift model, txt layered graph, docx transfer graph dijkstra, underground model

Use: Re-exam 2026 Q4c (London Underground). Replace station and line names; keep the argument that all weights are non-negative.

```text
Graph model
Each physical station s is split into one vertex \( (s, L) \) for every line L that serves it. A vertex means that the passenger is at station s on line L.
- Ride edges: between \( (s, L) \) and \( (s', L) \) for neighbouring stations s and s' on the same line L, with weight equal to the travel time between them.
- Transfer edges: between \( (s, L_1) \) and \( (s, L_2) \) at an interchange station, with weight equal to the time needed to change line (walking and waiting), for example 4 minutes. They are used in both directions if the graph is undirected.
- Source and target: the start station is reached by a new source vertex with edges of weight 0 to all vertices \( (S, L) \), and similarly a new target vertex receives edges of weight 0 from all \( (T, L) \). Alternatively take the minimum of dist over all \( (T, L) \).
Why Dijkstra gives the quickest route
Every weight is non-negative, so Dijkstra is correct. The weight of a path in this graph equals the sum of ride times plus one transfer time for each line change, because a line change can only happen by taking a transfer edge. Hence the minimum-weight path is the route with the smallest total journey time including changes.
Size
With V' vertices and E' edges in the new graph, Dijkstra runs in \( O((V' + E') \log V') \). V' is at most the sum over stations of the number of lines, so the graph is only a small constant factor larger.
```

### Answer: choose list or matrix for a given graph, with numbers (`ans-matrix-or-list-choice`)

Prefixes: `ans-matrix-or-list-choice`, `svar-matrix-or-list-choice`, `txt-matrix-or-list-choice`, `docx-matrix-or-list-choice` ...

Aliases: svar vaelg naboliste, answer would you use list or matrix, forklaring begrund repraesentation, txt choose representation, docx justify adjacency list, matrix or list

Use: Exam wording: 'would you use a matrix or a list, justify'. Fill in V and E from the task and keep the numbers.

```text
Answer
I would use an adjacency list.
Justification
The graph has about \( V = 300 \) vertices and about \( E = 400 \) edges, and each vertex has only a few neighbours, so the graph is sparse: \( E = O(V) \), far below the maximum of \( \frac{V(V-1)}{2} \).
- An adjacency list needs \( \Theta(V+E) \) memory, here about 700 entries.
- An adjacency matrix needs \( \Theta(V^2) \) memory, here about 90000 entries, and almost all of them would be empty.
- The main algorithms (BFS, DFS, Dijkstra) repeatedly ask for the neighbours of a vertex. With a list this costs \( O(\deg(u)) \); with a matrix it costs \( \Theta(V) \) for every vertex, which makes a full traversal \( \Theta(V^2) \) instead of \( \Theta(V+E) \).
- The only advantage of the matrix, an \( O(1) \) test for whether a given edge exists, is rarely needed here.
Therefore the list is smaller and faster for this graph. The matrix would only be preferable if the graph were dense, \( E = \Theta(V^2) \).
```

### Answer: adjacency list versus adjacency matrix (space and operations) (`ans-matrix-vs-list`)

Prefixes: `ans-matrix-vs-list`, `svar-matrix-vs-list`, `txt-matrix-vs-list`, `docx-matrix-vs-list` ...

Aliases: svar naboliste nabomatrix, answer adjacency matrix list, forklaring graf repraesentation, txt adjacency, docx adjacency list matrix, matrix vs list

Use: General comparison with justification of every number. For a concrete choice use ans-matrix-or-list-choice.

```text
Comparison
Let V be the number of vertices and E the number of edges.
Adjacency matrix: a \( V \times V \) table where entry (u, v) stores the weight, or 1 or 0, for the edge from u to v.
- Space: \( \Theta(V^2) \), because the table has \( V^2 \) entries regardless of how many edges exist.
- Edge test (is there an edge from u to v): \( O(1) \), by reading one entry.
- Iterate the neighbours of u: \( \Theta(V) \), because we must scan the whole row of u, also when u has few neighbours.
- Iterate all edges: \( \Theta(V^2) \).
Adjacency list: an array with one list of neighbours for each vertex.
- Space: \( \Theta(V+E) \), one list head per vertex plus one entry per edge (two entries per edge in an undirected graph).
- Edge test: \( O(\deg(u)) \), because we scan the list of u. It is \( O(1) \) on average if the neighbours are stored in a hash set.
- Iterate the neighbours of u: \( \Theta(\deg(u)) \), because only existing edges are visited.
- Iterate all edges: \( \Theta(V+E) \).
Conclusion
The list is better when the graph is sparse, because both space and traversals depend on E rather than \( V^2 \). The matrix is better when the graph is dense, or when constant-time edge tests dominate, or for algorithms that work on the whole matrix such as Floyd-Warshall.
```

### Answer: when is the minimum spanning tree unique (`ans-mst-unique`)

Prefixes: `ans-mst-unique`, `svar-mst-unique`, `txt-mst-unique`, `docx-mst-unique` ...

Aliases: svar entydig mst, answer is mst unique, forklaring unikt udspaendende trae, txt unique mst, docx mst uniqueness, distinct weights

Use: The MST weight is always unique; the tree is unique if all weights are distinct (sufficient, not necessary).

```text
Claim
All minimum spanning trees of a graph have the same total weight, but there may be several different trees. If all edge weights are distinct, the minimum spanning tree is unique. The converse does not hold: the tree can be unique even if some weights are equal.
Example without uniqueness
A triangle with three edges of weight 1 has three different minimum spanning trees, each consisting of two of the edges and having weight 2.
Proof for distinct weights
Assume two different minimum spanning trees \( T_1 \) and \( T_2 \) exist. Let e be the lightest edge that is in exactly one of them, say in \( T_1 \). Adding e to \( T_2 \) creates a cycle. This cycle contains an edge f that is not in \( T_1 \), since \( T_1 \) has no cycle. Then f is in exactly one of the trees, so \( w(f) > w(e) \) by the choice of e and distinct weights. Now
\[ T_2' = T_2 - \{f\} + \{e\} \]
is a spanning tree with \( w(T_2') = w(T_2) - w(f) + w(e) < w(T_2) \). This contradicts that \( T_2 \) is minimum. So there is only one minimum spanning tree.
Consequence
Prim and Kruskal may give different trees on a graph with equal weights, depending on tie-breaking, but both trees have the same weight.
```

### Answer: visit several goals with repeated Dijkstra (greedy, not optimal) (`ans-multi-goal-greedy`)

Prefixes: `ans-multi-goal-greedy`, `svar-multi-goal-greedy`, `txt-multi-goal-greedy`, `docx-multi-goal-greedy` ...

Aliases: svar flere maal, answer multiple goals nearest neighbour, forklaring flere destinationer, txt multi goal, docx multi goal dijkstra, delivery robot

Use: Exam 2026 Q4d. Pseudocode is in the code snippets (multi-goal-dijkstra); this is the prose and the complexity and optimality statements.

```text
Idea
Visiting k goals in a good order is a travelling-salesman-like problem, which is NP-hard, so I use a greedy approximation: always go to the nearest remaining goal.
Algorithm
- Let current be the start vertex and remaining the set of goals. The path so far is empty and the total cost is 0.
- While remaining is not empty: run Dijkstra from current (once, giving the distance to all vertices) and pick the goal g in remaining with the smallest distance. If that distance is infinity, g is unreachable and is reported or skipped.
- Append the shortest path to g (without repeating the vertex current), add its cost to the total, set current to g and remove g from remaining.
- Return the full path and the total cost.
Complexity
Dijkstra with a binary heap costs \( O((V+E)\log V) \) and it is run k times (one per goal chosen), so the total is \( O(k (V+E) \log V) \). If instead Dijkstra is called separately for each pair (current, goal), it is \( O(k^2) \) calls.
Optimality
The result is not optimal in general: the nearest goal first can force a long detour later. The optimal order would try all \( k! \) orders (or use dynamic programming over subsets in \( O(k^2 2^k) \) after computing all pairwise distances). Since an approximate solution is accepted, the greedy version is a reasonable answer.
```

### Answer: Prim's algorithm, correctness and running time (`ans-prim`)

Prefixes: `ans-prim`, `svar-prim`, `txt-prim`, `docx-prim` ...

Aliases: svar prim, answer prim algorithm, forklaring prims algoritme mst, txt prim, docx prim mst, prim running time

Use: Includes array and heap variants. The course Prim code uses an array, O(V^2).

```text
Idea
Prim's algorithm builds a minimum spanning tree of a connected, undirected, weighted graph by growing one tree from a start vertex. In every step it adds the cheapest edge that connects a vertex in the tree to a vertex outside the tree.
Step-by-step
- Start with the tree containing only vertex A.
- Keep for every vertex outside the tree the weight of the cheapest edge connecting it to the tree (key), initially infinity.
- Repeat \( V-1 \) times: pick the vertex u outside the tree with the smallest key, add it and its edge to the tree, and update the key of each neighbour v of u outside the tree if \( w(u,v) < key[v] \).
Correctness
At every step the tree and the rest of the graph form a cut that no tree edge crosses. The chosen edge is the lightest edge crossing this cut, so by the cut property it belongs to a minimum spanning tree. After \( V-1 \) edges the tree spans all vertices.
Running time
- With an array and a linear scan for the minimum key: V rounds with an \( O(V) \) scan, plus \( O(E) \) updates, so \( O(V^2) \). Good for dense graphs.
- With a binary heap: V extract-min operations and at most E decrease-key operations, each \( O(\log V) \), so \( O(E \log V) \) on a connected graph.
- With a Fibonacci heap: \( O(E + V \log V) \).
The space is \( O(V) \) beyond the graph. In this task the order in which vertices are added is A, C, B, D, E.
```

### Answer: topological sort with DFS (reverse finish order) (`ans-toposort-dfs`)

Prefixes: `ans-toposort-dfs`, `svar-toposort-dfs`, `txt-toposort-dfs`, `docx-toposort-dfs` ...

Aliases: svar topologisk sortering dfs, answer topological sort dfs, forklaring finish time orden, txt toposort dfs, docx topological dfs, reverse postorder

Use: Contains the correctness argument via finish times.

```text
Method
Run DFS from every unvisited vertex of the DAG. When a vertex u finishes (all its out-neighbours have been handled), put u at the front of a list (or push it on a stack). When all vertices have finished, the list is a topological order, which equals the vertices in decreasing finish time.
Why it is correct
We must show that for every edge (u, v), u finishes after v. Consider the moment DFS examines the edge (u, v):
- If v is white, v becomes a descendant of u and finishes before u.
- If v is black, v has already finished, so it finishes before u.
- If v is grey, v is an ancestor of u and the edge closes a cycle. This cannot happen in a DAG.
So in the list u always stands before v.
Running time
\( O(V+E) \), the same as DFS, and \( O(V) \) space. If DFS ever meets a grey vertex, the graph has a cycle and no topological order exists.
Example
For the graph in the task, one valid order is A, C, B, D. Topological orders are usually not unique.
```

### Answer: topological sort with Kahn's algorithm (`ans-toposort-kahn`)

Prefixes: `ans-toposort-kahn`, `svar-toposort-kahn`, `txt-toposort-kahn`, `docx-toposort-kahn` ...

Aliases: svar topologisk sortering kahn, answer topological sort in-degree, forklaring topologisk orden, txt kahn, docx toposort kahn, topo sort

Use: Also detects a cycle: if fewer than V vertices are output the graph has a cycle.

```text
Definition
A topological order of a directed graph is a list of all vertices such that for every edge (u, v), u comes before v in the list.
Kahn's algorithm
- Compute the in-degree of every vertex.
- Put all vertices with in-degree 0 in a queue.
- While the queue is not empty: remove a vertex u, append it to the output, and for every edge (u, v) decrease the in-degree of v by one. If the in-degree of v becomes 0, put v in the queue.
- If the output contains V vertices, it is a topological order. If it contains fewer, the remaining vertices all lie on or after a cycle, so the graph is not a DAG.
Why it is correct
A vertex is output only when all its predecessors have been output (its in-degree has dropped to 0), so every edge (u, v) has u before v. In a DAG there is always a vertex with in-degree 0 among the remaining vertices (otherwise, following edges backwards would eventually repeat a vertex and give a cycle), so the algorithm never gets stuck.
Running time
Computing in-degrees costs \( O(V+E) \). Each vertex is queued and removed once, and each edge is processed once when its start vertex is removed. In total \( O(V+E) \) time and \( O(V) \) space.
```

### Answer: why a topological order exists only for a DAG (`ans-toposort-only-dag`)

Prefixes: `ans-toposort-only-dag`, `svar-toposort-only-dag`, `txt-toposort-only-dag`, `docx-toposort-only-dag` ...

Aliases: svar kun dag topologisk, answer why toposort needs dag, forklaring topologisk cyklus, txt toposort dag only, docx toposort acyclic, dag requirement

Use: Both directions: cycle implies no order, DAG implies an order exists.

```text
Claim
A directed graph has a topological order if and only if it is a DAG, that is, it has no directed cycle.
No order if there is a cycle
Suppose the graph has a cycle \( v_1 \rightarrow v_2 \rightarrow \dots \rightarrow v_k \rightarrow v_1 \). In a topological order each edge must point forward, so \( v_1 \) must come before \( v_2 \), \( v_2 \) before \( v_3 \), and so on up to \( v_k \) before \( v_1 \). This gives that \( v_1 \) comes before itself, which is impossible. So a graph with a cycle has no topological order.
An order exists if there is no cycle
Every DAG has a vertex with in-degree 0: otherwise, start anywhere and keep stepping backwards along an incoming edge. After at most V steps a vertex repeats, which gives a cycle. Place that vertex first, remove it, and repeat on the remaining graph, which is still a DAG. This builds a topological order (this is exactly Kahn's algorithm).
Consequence
The algorithms for topological sorting also work as cycle tests: Kahn's algorithm outputs fewer than V vertices, and DFS finds a back edge, when the graph is not a DAG.
```

### Answer: tree, forest and spanning tree definitions (`ans-tree-definition`)

Prefixes: `ans-tree-definition`, `svar-tree-definition`, `txt-tree-definition`, `docx-tree-definition` ...

Aliases: svar trae definition, answer what is a tree, forklaring udspaendende trae, txt tree graph, docx spanning tree definition, mst definition

Use: Gives the V-1 edges fact with its reason. Tailor for a spanning tree or minimum spanning tree question.

```text
Definition
A tree is a connected undirected graph with no cycle. A forest is an undirected graph with no cycle (each connected part is a tree).
A tree with V vertices has exactly \( V-1 \) edges. Reason: start with V isolated vertices, which form V components. Every edge added without creating a cycle joins two different components, so it lowers the number of components by one. To reach one connected component we need \( V-1 \) such edges, and a further edge would close a cycle.
A spanning tree of a connected graph G is a subgraph that contains all vertices of G, is a tree, and uses only edges of G. If G is weighted, a minimum spanning tree (MST) is a spanning tree whose total edge weight
\[ \sum_{e \in T} w(e) \]
is as small as possible among all spanning trees. In this task the graph has \( V = 7 \) vertices, so every spanning tree has \( 6 \) edges.
```

### Answer: union-find with path compression and union by rank (`ans-union-find`)

Prefixes: `ans-union-find`, `svar-union-find`, `txt-union-find`, `docx-union-find` ...

Aliases: svar union find, answer disjoint set path compression, forklaring disjunkte maengder, txt union find, docx union-find, dsu

Use: State the amortised bound with the inverse Ackermann function and say it is at most 4 for all practical n.

```text
Definition
A union-find (disjoint-set) structure maintains a partition of n elements into disjoint sets. It supports find(x), which returns the representative of the set containing x, and union(x, y), which merges the sets of x and y.
Implementation
Each set is a tree in which every element points to a parent, and the root is the representative. The elements are stored in an array parent[].
- find(x): follow parent pointers up to the root.
- Path compression: during find, make every visited vertex point directly to the root.
- union(x, y): find both roots and make one root the child of the other.
- Union by rank (or size): attach the root of the shorter (smaller) tree below the root of the taller (larger) tree, so trees stay shallow.
Running time
With union by rank alone the height of a tree is at most \( \log_2 n \), so find and union cost \( O(\log n) \). With both path compression and union by rank, a sequence of m operations on n elements costs
\[ O(m \cdot \alpha(n)) \]
where \( \alpha \) is the inverse Ackermann function, which grows so slowly that \( \alpha(n) \le 4 \) for any practical n. So each operation is almost constant amortised time. The cost is amortised: a single find can still be expensive, but the average over a sequence is almost constant.
Space
\( O(n) \) for the parent and rank arrays.
```

## hashing

### Answer: why a digit-sum hash function is bad (`ans-hash-bad-function-digit-sum`)

Prefixes: `ans-hash-bad-function-digit-sum`, `svar-hash-bad-function-digit-sum`, `txt-hash-bad-function-digit-sum`, `docx-hash-bad-function-digit-sum` ...

Aliases: svar daarlig hashfunktion, answer bad hash function, forklaring ciffersum hash, txt bad hash, docx bad hash, cpr hash, sum of digits

Use: Modelled on the 2025 autumn exam (sum of the digits of a CPR number, mod 10). Tailor the key length, the range and the proposed improvement.

```text
The function h(k) = (sum of the digits of k) mod 10 gives many collisions for three reasons.

- Small range: a 10-digit number has a digit sum between 0 and 90, so at most 91 different sums exist, no matter how many keys there are. With more than 91 keys, collisions are certain.
- Order is ignored: all permutations of the same digits have the same sum, so many different keys map to the same index.
- Non-uniform: sums near the middle of the range are much more likely than the extremes (the distribution is bell shaped), so some cells get many keys and others get none. Taking the sum mod 10 additionally keeps only the last digit of the sum, and a table size of 10 is not prime.

Better design: use all digits with position-dependent weights, for example
\[ h(k) = \left( \sum_{i=0}^{L-1} d_i \cdot 31^{i} \right) mod m \]
with m a prime such as 11 or 101. This makes the order matter and spreads the keys much more evenly.
```

### Answer: deleting in open addressing with tombstones (`ans-hash-delete-tombstones`)

Prefixes: `ans-hash-delete-tombstones`, `svar-hash-delete-tombstones`, `txt-hash-delete-tombstones`, `docx-hash-delete-tombstones` ...

Aliases: svar slet hashtabel, answer tombstone, forklaring gravsten deleted marker, txt tombstone, docx tombstone, lazy deletion

Use: Why deletion cannot simply empty the cell. Tailor the probing method.

```text
In an open-addressing table a deleted cell must not simply be set to empty.

Why: a search stops as soon as it meets an empty cell, because the key would have been placed there or earlier. If a cell in the middle of a probe sequence is emptied, keys that were inserted further along the same sequence (because of a collision) can no longer be found.

Solution: mark the cell as deleted (a tombstone) instead of empty. The three states are EMPTY, OCCUPIED and DELETED.
- Search: continue past DELETED cells and stop only at EMPTY (key absent) or at the matching key.
- Insert: follow the sequence to confirm the key is not already present (until EMPTY), and then place it in the first DELETED or EMPTY cell encountered.
- Delete: find the key with the search procedure and set the cell to DELETED.

Cost: operations stay O(1) expected, but tombstones count towards the probe length and increase the effective load. Therefore the table is rebuilt (rehashed) when tombstones accumulate. With separate chaining no tombstones are needed: the node is just unlinked.
```

### Answer: double hashing (`ans-hash-double-hashing`)

Prefixes: `ans-hash-double-hashing`, `svar-hash-double-hashing`, `txt-hash-double-hashing`, `docx-hash-double-hashing` ...

Aliases: svar double hashing, answer double hashing, forklaring dobbelt hashing, txt double hashing, docx double hashing, second hash function

Use: Probe formula, requirements on the second hash function, and benefit. Tailor h2.

```text
Double hashing uses a second hash function h2 to decide the step size of the probe sequence:
\[ probe_i(k) = (h_1(k) + i \cdot h_2(k)) mod m \]
Requirements: h2(k) must never be 0, and it must be relatively prime to m so that the sequence visits every cell. This is easily achieved with a prime table size m and, for example,
\[ h_2(k) = 1 + (k mod (m - 1)) \]
Here h2(k) = 1 + (k mod (m - 1)).

Benefit: two keys with the same h1 usually have different h2, so they follow different probe sequences. This avoids both primary and secondary clustering, and the behaviour is close to ideal uniform probing. Cost: a second hash computation per probe sequence and worse cache behaviour than linear probing.
Deletion needs tombstones, as in all open addressing.
```

### Answer: hash table lookup is expected O(1) but worst case O(n) (`ans-hash-expected-o1-worst-on`)

Prefixes: `ans-hash-expected-o1-worst-on`, `svar-hash-expected-o1-worst-on`, `txt-hash-expected-o1-worst-on`, `docx-hash-expected-o1-worst-on` ...

Aliases: svar hash forventet konstant, answer hash expected constant, forklaring hash worst case, txt hash o1, docx hash o1, simple uniform hashing

Use: Both cases with the load-factor argument. Tailor chaining versus open addressing.

```text
Search, insert and delete in a hash table take O(1) expected time and O(n) time in the worst case.

Expected case. Assume simple uniform hashing: each key is equally likely to hash to any of the m cells, independently of the others. With n stored keys the expected number of keys in one cell is
\[ \alpha = \frac{n}{m} \]
For separate chaining a search computes h(k) in O(1) and scans one list of expected length alpha, so the expected cost is Theta(1 + alpha). If the table is rehashed so that alpha is bounded by a constant (for example alpha \le 1), the expected cost is O(1). For open addressing the expected number of probes is a function of alpha only (about 1/(1 - alpha)), which is also constant for fixed alpha < 1.

Worst case. If all n keys hash to the same cell (a bad hash function, or adversarial keys), the chain has length n, or the probe sequence passes n occupied cells, so a search costs O(n).

Conclusion: O(1) expected under a good hash function and a bounded load factor; O(n) worst case; O(1) amortized for insertion including rehashing.
```

### Answer: properties of a good hash function (`ans-hash-function-properties`)

Prefixes: `ans-hash-function-properties`, `svar-hash-function-properties`, `txt-hash-function-properties`, `docx-hash-function-properties` ...

Aliases: svar hashfunktion egenskaber, answer good hash function, forklaring hashfunktion, txt hash function, docx hash function

Use: Lists the properties an examiner expects. Tailor with the concrete function from the task.

```text
A good hash function h maps a key to an index in {0, ..., m-1} and satisfies the following properties.

- Deterministic: the same key always gives the same index; otherwise a stored key could not be found again.
- Fast to compute: ideally O(1) in the key size, since it is evaluated on every operation.
- Uniform: the keys are spread evenly over the m cells, so each cell receives about n/m keys. This keeps collisions few.
- Uses the whole key: all parts of the key should affect the result. For a string use a polynomial such as
\[ h(s) = \left( \sum_{i=0}^{L-1} s_i \cdot b^{i} \right) mod m \]
which also makes the order of the characters matter.
- Table size: choose m prime (or use a good mixing step) so that patterns in the keys, such as common factors with m, do not map many keys to the same cell.

Note that collisions cannot be avoided completely, since there are more possible keys than cells (pigeonhole principle).
```

### Answer: linear probing and primary clustering (`ans-hash-linear-probing-clustering`)

Prefixes: `ans-hash-linear-probing-clustering`, `svar-hash-linear-probing-clustering`, `txt-hash-linear-probing-clustering`, `docx-hash-linear-probing-clustering` ...

Aliases: svar linear probing, answer primary clustering, forklaring lineaer probing klynger, txt linear probing, docx linear probing, open addressing

Use: Probe formula, clustering explanation and expected cost. Tailor m and alpha.

```text
Linear probing is an open-addressing method: all keys are stored in the table itself. If cell h(k) is occupied, the cells h(k)+1, h(k)+2, ... are tried in order, wrapping around:
\[ probe_i(k) = (h(k) + i) mod m, \quad i = 0, 1, 2, \dots \]
Insert uses the first empty cell, and search follows the same sequence until it finds the key or an empty cell (the key is then absent).

Primary clustering: occupied cells form long contiguous runs (clusters). A key that hashes anywhere into a cluster is placed at its end, so the cluster grows, and the larger a cluster is, the more likely it is to be hit again. Long clusters make insertions and unsuccessful searches slow.

Expected number of probes for load factor alpha (uniform hashing assumed)
Unsuccessful search:
\[ \frac{1}{2}\left(1 + \frac{1}{(1-\alpha)^2}\right) \]
Successful search:
\[ \frac{1}{2}\left(1 + \frac{1}{1-\alpha}\right) \]
For alpha = 0.5 these are 2.5 and 1.5 probes; as alpha approaches 1 the cost explodes. Worst case is O(n). Linear probing has good cache behaviour and always finds a free cell if one exists.
```

### Answer: load factor and why it matters (`ans-hash-load-factor`)

Prefixes: `ans-hash-load-factor`, `svar-hash-load-factor`, `txt-hash-load-factor`, `docx-hash-load-factor` ...

Aliases: svar loadfaktor, answer load factor, forklaring fyldningsgrad, txt load factor, docx load factor, alpha

Use: Define lambda and state the thresholds. Tailor n, m and the strategy.

```text
The load factor of a hash table with n stored elements and m cells is
\[ \alpha = \frac{n}{m} \]
It measures how full the table is and it controls the cost of every operation.

- Separate chaining: each cell holds a list, so alpha can exceed 1; it is the average list length. The expected cost of a search is Theta(1 + alpha). Keep alpha below about 1.
- Open addressing (linear probing, quadratic probing, double hashing): every element occupies one cell, so alpha is at most 1 and the expected number of probes grows quickly as alpha approaches 1. Keep alpha below about 0.5 to 0.7. For quadratic probing the guarantee that insertion succeeds needs alpha at most 0.5.

Here n = 6 and m = 11, so alpha = 0.55. When alpha passes the threshold, the table is rehashed into a larger one (see the rehashing answer).
```

### Answer: quadratic probing and secondary clustering (`ans-hash-quadratic-probing`)

Prefixes: `ans-hash-quadratic-probing`, `svar-hash-quadratic-probing`, `txt-hash-quadratic-probing`, `docx-hash-quadratic-probing` ...

Aliases: svar quadratic probing, answer secondary clustering, forklaring kvadratisk probing, txt quadratic probing, docx quadratic probing

Use: Probe formula plus what it fixes and what it does not. Pair with ans-hash-quadratic-probing-guarantee.

```text
Quadratic probing resolves a collision by trying cells at quadratically growing distances from the original position:
\[ probe_i(k) = (h(k) + i^2) mod m, \quad i = 0, 1, 2, \dots \]
that is h, h+1, h+4, h+9, ... (always measured from h(k), not from the previous probe).

Advantage: the jumps get larger, so keys do not pile up in long contiguous runs. Primary clustering from linear probing is avoided.

Disadvantage: secondary clustering. Two keys with the same initial index h(k) follow exactly the same probe sequence, so they compete for the same cells. Also the sequence may reach only some of the cells, so insertion can fail even when free cells exist unless the conditions in the guarantee below hold.
For this task: m = 7, h(k) = k mod 7, so the key 13 tries the cells 6, 0, 3, 1, ....
```

### Answer: quadratic probing, prime size and half-full guarantee (`ans-hash-quadratic-probing-guarantee`)

Prefixes: `ans-hash-quadratic-probing-guarantee`, `svar-hash-quadratic-probing-guarantee`, `txt-hash-quadratic-probing-guarantee`, `docx-hash-quadratic-probing-guarantee` ...

Aliases: svar kvadratisk probing garanti, answer quadratic probing prime half full, forklaring primtal halvt fuld, txt quadratic guarantee, docx quadratic guarantee, load factor 0.5

Use: Statement and proof of the guarantee. Modelled on the Jan 2024 exam (N = 7, inserting 13 fails). Tailor m and n.

```text
Statement: if m is prime and the table is at most half full (n \le m/2), quadratic probing with probe_i = (h + i^2) mod m always finds an empty cell for a new key. Without these conditions insertion can fail even though free cells exist.

Proof idea. Consider the first (m+1)/2 probes, i = 0, 1, ..., (m-1)/2 (m is an odd prime). Suppose two of them coincide: for 0 \le i < j \le (m-1)/2
\[ h + i^2 \equiv h + j^2 (mod m) \;\Rightarrow\; (j - i)(j + i) \equiv 0 (mod m) \]
Because m is prime, m divides j - i or j + i. But 0 < j - i < m and 0 < j + i < m, so neither is possible. Hence the first (m+1)/2 probes visit different cells. At most (m-1)/2 cells are occupied, so at least one of these probes hits an empty cell.

Why it fails otherwise: the squares modulo m take only about (m+1)/2 different values, so at most half of the cells are ever reached. For m = 7 the squares 0, 1, 4, 9, 16, 25, ... are 0, 1, 4, 2, 2, 4 mod 7, so a key only reaches the offsets 0, 1, 2 and 4, which is 4 cells. If those are full the insertion fails (this happened for 13).

Practical rule: keep m prime and rehash into a larger prime when alpha exceeds 0.5.
```

### Answer: rehashing, when and what it costs (`ans-hash-rehashing-cost`)

Prefixes: `ans-hash-rehashing-cost`, `svar-hash-rehashing-cost`, `txt-hash-rehashing-cost`, `docx-hash-rehashing-cost` ...

Aliases: svar rehashing, answer rehash, forklaring genhashing, txt rehash, docx rehash, resize hash table

Use: Procedure, cost and amortized argument. Tailor the threshold and the sizes.

```text
Rehashing means building a larger table and moving all elements into it. It is triggered when the load factor exceeds a threshold 0.5 (for quadratic probing, to keep the half-full guarantee) or becomes large in chaining.

Procedure
- Allocate a new array of about twice the size, rounded up to the next prime (for example 11 becomes 23).
- Insert every element again using the new hash function h(k) = k mod m_new. The old positions cannot be copied, because the index depends on the table size.
- Free the old array.

Cost: for n elements one rehash costs O(n), since each element is hashed and inserted in expected O(1) (plus O(m) to scan the old table, with m = O(n)). Because the size doubles, rehashes happen at geometrically spaced sizes and the total rehashing cost over n insertions is
\[ n + \frac{n}{2} + \frac{n}{4} + \dots \le 2n = O(n) \]
so insertion remains O(1) amortized, although a single insertion that triggers a rehash costs O(n).
```

### Answer: separate chaining (`ans-hash-separate-chaining`)

Prefixes: `ans-hash-separate-chaining`, `svar-hash-separate-chaining`, `txt-hash-separate-chaining`, `docx-hash-separate-chaining` ...

Aliases: svar separate chaining, answer chaining hash, forklaring kaedning hashtabel, txt chaining, docx chaining, closed addressing

Use: Definition and costs. Tailor the list type and the load factor.

```text
In separate chaining each cell of the table stores a pointer to a linked list (a chain) of all keys that hash to that index. A collision is handled by adding the key to the list.

Operations
- Insert: compute i = h(k) and add the element at the front of list i: O(1) (after checking for a duplicate, O(length of the list)).
- Search: compute i = h(k) and scan list i.
- Delete: find the element in list i and unlink it. No special marker is needed.

Cost: with load factor alpha = n/m and a uniform hash function, the expected list length is alpha, so an unsuccessful search costs about 1 + alpha and a successful search about 1 + alpha/2, that is Theta(1 + alpha). With alpha bounded by a constant this is O(1). Worst case: all n keys land in the same list, giving O(n).
Space: O(m + n). The table never becomes full, but it is rehashed when alpha gets large.
```

### Answer: hash table, definition and idea (`ans-hash-table-definition`)

Prefixes: `ans-hash-table-definition`, `svar-hash-table-definition`, `txt-hash-table-definition`, `docx-hash-table-definition` ...

Aliases: svar hashtabel, answer hash table, forklaring hash tabel, txt hash table, docx hash table, hashing definition, hash map

Use: Opening definition for any hashing question. Tailor the key type and table size.

```text
A hash table stores key-value pairs in an array of m cells (buckets). A hash function h maps a key k to an index
\[ h(k) \in \{0, 1, \dots, m-1\} \]
and the element is stored at (or searched for around) that index. This gives direct access without searching the whole structure.

Operations: insert, search and delete. With a good hash function and a low load factor, each is O(1) in the expected case. Because two keys can map to the same index (a collision), the table needs a collision strategy such as separate chaining or open addressing. In the worst case all n keys collide and the operations cost O(n).

Limits: the table does not keep the keys in sorted order, so minimum, maximum, successor and range queries are not efficient (O(n) or worse). Space is O(m + n), usually O(n).
For this task: keys are integers / CPR numbers, the table size is m = 10, and the hash function is h(k) = k mod m.
```

## heap

### Answer: heap stored in an array, index formulas (`ans-heap-array-indexing`)

Prefixes: `ans-heap-array-indexing`, `svar-heap-array-indexing`, `txt-heap-array-indexing`, `docx-heap-array-indexing` ...

Aliases: svar heap array indeks, answer heap array representation, forklaring heap indeksering, txt heap indexing, docx heap indexing, parent left right index

Use: Both 0-based and 1-based formulas plus justification. State which one you use.

```text
Because a heap is a complete binary tree, it is stored level by level in an array without pointers. With 0-based indexing (root at index 0) the node at index i has
\[ left(i) = 2i + 1, \quad right(i) = 2i + 2, \quad parent(i) = \left\lfloor \frac{i-1}{2} \right\rfloor \]
With 1-based indexing (root at index 1) the formulas are 2i, 2i + 1 and \lfloor i/2 \rfloor.

Why it works: level d contains 2^d nodes, stored in the positions 2^d - 1 to 2^{d+1} - 2. The children of node i are the two nodes at the same relative position in the next level, which gives 2i + 1 and 2i + 2. Because the last level is filled from the left, there are no gaps in the array.

With n elements the leaves are the indices \lfloor n/2 \rfloor, ..., n - 1, and the last internal node is index \lfloor n/2 \rfloor - 1. All index calculations are O(1).
For this task: the array [2, 5, 3, 9, 6] has the root 2 with children 5 and 3.
```

### Answer: build-heap is O(n) (the sum argument) (`ans-heap-build-heap-on`)

Prefixes: `ans-heap-build-heap-on`, `svar-heap-build-heap-on`, `txt-heap-build-heap-on`, `docx-heap-build-heap-on` ...

Aliases: svar byg heap lineaer, answer build heap linear, forklaring heapify o n, txt build heap, docx build heap, heapify, bottom up heap construction

Use: Proof that bottom-up heap construction is linear, versus n inserts in O(n log n). Tailor n.

```text
Claim: building a heap from an unsorted array of n elements takes O(n) time with bottom-up construction.

Algorithm: for i from \lfloor n/2 \rfloor - 1 down to 0, sift element i down. The leaves (the second half of the array) are already heaps and are skipped.

Proof. Sifting down a node of height k costs at most k swaps, each O(1). In a heap with n nodes there are at most \lceil n / 2^{k+1} \rceil \le n / 2^k nodes of height k. Summing over all heights (k up to \lfloor \log_2 n \rfloor):
\[ T(n) \le \sum_{k=0}^{\lfloor \log_2 n \rfloor} \frac{n}{2^k} \cdot k = n \sum_{k=0}^{\lfloor \log_2 n \rfloor} \frac{k}{2^k} \le n \sum_{k=0}^{\infty} \frac{k}{2^k} = 2n \]
The infinite sum equals 2, so T(n) = O(n). Intuitively most nodes are near the leaves and move down only a few levels; only the single root can move down log n levels.

Comparison: inserting n elements one at a time with sift-up costs O(n log n) in the worst case. The O(n) bound is tight, since every element must be examined, so the cost is Theta(n). Space: O(1) extra (in place).
```

### Answer: binary heap, definition and properties (`ans-heap-definition`)

Prefixes: `ans-heap-definition`, `svar-heap-definition`, `txt-heap-definition`, `docx-heap-definition` ...

Aliases: svar binaer hob, answer binary heap, forklaring heap hob, txt heap, docx heap, min heap max heap, heap property

Use: Definition with both required properties and min/max variant. Tailor min or max.

```text
A binary heap is a binary tree with two properties.
- Shape property: it is a complete binary tree: all levels are completely filled except possibly the last, which is filled from left to right. Therefore the height of a heap with n elements is \lfloor \log_2 n \rfloor.
- Heap-order property: in a min-heap every node is less than or equal to its children (in a max-heap, greater than or equal). The smallest (largest) element is therefore always at the root.

Note that a heap is not sorted: the two children of a node have no order relative to each other, and the BST property does not hold. Searching for an arbitrary key is O(n).

Operations: find-min or find-max O(1); insert O(log n); remove-min or remove-max O(log n); build-heap from n elements O(n). The complete shape allows the tree to be stored in an array without pointers, so the space is O(n).
```

### Answer: heap extract-min with sift-down (`ans-heap-extract-sift-down`)

Prefixes: `ans-heap-extract-sift-down`, `svar-heap-extract-sift-down`, `txt-heap-extract-sift-down`, `docx-heap-extract-sift-down` ...

Aliases: svar heap fjern minimum, answer heap extract, forklaring heap percolate down, txt heap extract, docx heap extract, delete min, sift down, remove root

Use: Procedure, why the smaller child is chosen, and cost. Tailor min or max heap.

```text
Extract the minimum from a min-heap with n elements stored in an array.

Procedure
- Save the root (index 0) as the result.
- Move the last element (index n - 1) to the root and decrease the size by one. This keeps the tree complete.
- Sift down (percolate down): compare the key with its children, and while it is larger than the smaller child, swap it with that smaller child. Stop when it is less than or equal to both children or has no children.

Why the smaller child: after the swap, the smaller child becomes the parent of the other child, so it must be less than or equal to it. Swapping with the larger child would break the heap order.

Complexity: each step is O(1) and the key moves down at most the height of the tree, \lfloor \log_2 n \rfloor levels. The worst case is O(log n). Reading the minimum without removing it is O(1). Space: O(1) extra.
```

### Answer: heap insert with sift-up (`ans-heap-insert-sift-up`)

Prefixes: `ans-heap-insert-sift-up`, `svar-heap-insert-sift-up`, `txt-heap-insert-sift-up`, `docx-heap-insert-sift-up` ...

Aliases: svar heap indsaet, answer heap insert, forklaring heap percolate up, txt heap insert, docx heap insert, bubble up, sift up

Use: Procedure, correctness and cost. Tailor min or max heap and the inserted key.

```text
Insert into a min-heap stored in an array with n elements.

Procedure
- Place the new key at index n (the first free position). This keeps the tree complete.
- Sift up (percolate up): while the key is smaller than its parent, swap it with the parent. Stop when the parent is smaller or equal, or when the key has reached the root.

Correctness: after the first step only the new node can violate the heap order, and only with respect to its parent. Each swap moves the smaller key above the larger one, so the only possible remaining violation moves one level up; when the loop ends, every parent is at most its children.
For this task: inserting 3 puts it at index 5, and it is swapped with its parent until it is no longer smaller than its parent.

Complexity: each swap is O(1) and the key moves at most up to the root, a path of length \lfloor \log_2 n \rfloor. The worst case is therefore O(log n). The best case is O(1) (no swap). Space: O(1) extra.
```

### Answer: heapsort, correctness and complexity (`ans-heapsort`)

Prefixes: `ans-heapsort`, `svar-heapsort`, `txt-heapsort`, `docx-heapsort` ...

Aliases: svar heapsort, answer heap sort, forklaring heapsortering, txt heapsort, docx heapsort

Use: Algorithm in words, time, space and stability. Tailor to min or max heap.

```text
Heapsort sorts n elements in O(n log n) time in the worst case, using O(1) extra space, and is not stable.

Algorithm
- Build a max-heap from the array in place: O(n).
- Repeat n - 1 times: swap the root (the largest element in the heap part) with the last element of the heap part, shrink the heap by one, and sift the new root down: O(log n) each time. The largest elements accumulate in order at the end of the array.

Complexity:
\[ T(n) = O(n) + (n - 1) \cdot O(\log n) = O(n \log n) \]
This holds for the best, average and worst cases (up to constant factors). The sorting is in place, so the extra space is O(1).

Not stable: the swaps between the root and the last element move equal keys past each other, so their original order is not preserved. Compared with quicksort, heapsort has a guaranteed O(n log n) but usually a worse cache behaviour; compared with merge sort, it needs no extra array.
```

## invariants

### Answer: invariants that show each structure is correct (`ans-structure-invariants`)

Prefixes: `ans-structure-invariants`, `svar-structure-invariants`, `txt-structure-invariants`, `docx-structure-invariants` ...

Aliases: svar invarianter datastruktur, answer data structure invariants, forklaring korrekthed invariant, txt invariants, docx invariants, correctness invariant

Use: One sentence invariant per structure for correctness arguments. Tailor to the structure in the task and add how each operation preserves it.

```text
Correctness of a data structure is argued with an invariant: a property that holds before and after every operation. To show an operation correct, show that it preserves the invariant, and that the invariant implies the required behaviour.

- Dynamic array: 0 \le size \le capacity, and the elements are stored in positions 0, ..., size-1 without gaps.
- Singly linked list: following next from head visits exactly size nodes and ends with null; the last node has next = null. With a tail pointer, tail is the node whose next is null.
- Doubly linked list: for every node x, x.next.prev = x and x.prev.next = x.
- Stack and queue: stack elements leave in reverse insertion order (LIFO); queue elements leave in insertion order (FIFO).
- Circular buffer: 0 \le size \le capacity and the elements are at (head + i) mod capacity for i = 0, ..., size-1.
- Hash table: each key is stored on its own probe sequence, with no EMPTY cell before it (so search finds it); the load factor stays below the threshold.
- BST: keys in the left subtree are smaller and keys in the right subtree larger than the node, for every node.
- AVL tree: BST property plus balance factor in {-1, 0, 1} for every node.
- Heap: the tree is complete and every parent is at most (min-heap) its children.

For this task the invariant is the heap order, and the operation sift up preserves it because each swap moves the smaller key above the larger one.
```

## linked list

### Answer: doubly linked list, definition and costs (`ans-doubly-linked-list-definition`)

Prefixes: `ans-doubly-linked-list-definition`, `svar-doubly-linked-list-definition`, `txt-doubly-linked-list-definition`, `docx-doubly-linked-list-definition` ...

Aliases: svar dobbelthaegtet liste, answer doubly linked list, forklaring dobbelt liste, txt doubly linked, docx doubly linked, dll

Use: Definition and the benefits over a singly list. Tailor whether head and tail pointers both exist.

```text
A doubly linked list is a sequence of nodes where each node stores a value, a pointer next to its successor and a pointer prev to its predecessor. The list keeps a head pointer and usually also a tail pointer (both are assumed here).

Operation costs (n = number of elements)
- Insert or remove at the front or at the back: O(1), because head and tail give direct access to both ends.
- Remove a node we hold a pointer to: O(1), since node.prev and node.next are both known: node.prev.next = node.next and node.next.prev = node.prev (with null checks at the ends).
- Access element i or search by value: O(n); at best the traversal can start from the nearer end, so at most about n/2 steps, still O(n).

Cost: one extra pointer per node, so more memory, and more pointers to keep consistent in every update. Space is O(n).
```

### Answer: why access by index in a linked list is O(n) (`ans-linked-list-index-access-on`)

Prefixes: `ans-linked-list-index-access-on`, `svar-linked-list-index-access-on`, `txt-linked-list-index-access-on`, `docx-linked-list-index-access-on` ...

Aliases: svar liste adgang indeks, answer getNodeAt complexity, forklaring listeadgang, txt list access, docx list access, getnodeat

Use: Matches the 2026 exam helper getNodeAt. Tailor the function name and which index is the worst case.

```text
getNodeAt(index) has worst-case time complexity O(n) in a singly linked list with n elements.

Why: the nodes are not stored contiguously, so there is no address formula. The only way to reach node number index is to start at head and follow next pointers, one step at a time. The loop therefore runs index times (or until current becomes null). Each step is O(1).

Step-by-step: index = 0 needs 0 steps, index = 1 needs 1 step, ..., index = n - 1 needs n - 1 steps. The worst case is the last element or an index beyond the end, which needs about n steps:
\[ n \cdot O(1) = O(n) \]
The best case is index = 0 with O(1). On average about n/2 steps are needed, which is still O(n).

Consequence: any algorithm that calls getNodeAt(index) inside a loop over all indices costs O(n) per call times n calls, that is O(n^2).
```

### Answer: singly linked list, definition and operation costs (`ans-singly-linked-list-definition`)

Prefixes: `ans-singly-linked-list-definition`, `svar-singly-linked-list-definition`, `txt-singly-linked-list-definition`, `docx-singly-linked-list-definition` ...

Aliases: svar enkelthaegtet liste, answer singly linked list, forklaring haegtet liste, txt linked list, docx linked list, sll

Use: Definition plus the standard cost list. State whether a tail pointer exists, it changes the costs.

```text
A singly linked list is a sequence of nodes. Each node stores a value and a pointer next to the following node; the last node has next = null. The list keeps a pointer head to the first node (and optionally a size counter). Nodes are allocated separately, so they are not contiguous in memory.

Operation costs with only a head pointer (n = number of elements)
- Insert or remove at the front: O(1), only head and one next pointer change.
- Access element i, search by value, find the last element: O(n), because the list must be walked from head.
- Insert after a node we already hold a pointer to: O(1).
- Remove a node we hold a pointer to: O(n), since its predecessor is needed and the list has no backward pointer.
- Insert at the back: O(n) without a tail pointer, O(1) with one.

Space: O(n) plus one pointer per node.
```

### Answer: finding the last element, singly list vs doubly list with tail (`ans-singly-vs-doubly-list-last-element`)

Prefixes: `ans-singly-vs-doubly-list-last-element`, `svar-singly-vs-doubly-list-last-element`, `txt-singly-vs-doubly-list-last-element`, `docx-singly-vs-doubly-list-last-element` ...

Aliases: svar sidste element liste, answer last element linked list, forklaring tail pointer, txt last element, docx last element, tail pointer, singly vs doubly

Use: Directly answers the 2026 spring exam Q1 task c. Tailor if the singly list also has a tail.

```text
Finding the last element is O(n) in a singly linked list that only has a head pointer, and O(1) in a doubly linked list that has a head and a tail pointer.

Singly linked list with head only: the last node can only be reached by starting at head and following next until next is null. With n nodes this is n - 1 steps:
\[ T(n) = n - 1 = O(n) \]
This holds in the best, average and worst case, because the list has no other entry point.

Doubly linked list with head and tail: tail points directly to the last node, so reading tail.value is one operation, O(1). The tail pointer is kept up to date in every insert and remove at the back, which is also O(1) because tail.prev gives the new last node.

Structural cause: the difference comes from the tail pointer, not from the prev pointers. A singly list with a tail pointer also finds the last element in O(1) and appends in O(1). But removing the last node still needs its predecessor, which is O(n) in the singly list and O(1) in the doubly list thanks to prev.

Conclusion: for a system that frequently adds and reads at the end, choose the list with a tail pointer; the doubly version is also fast for removing at the end.
```

## priority queue

### Answer: priority queue, ADT and choice of implementation (`ans-priority-queue-implementations`)

Prefixes: `ans-priority-queue-implementations`, `svar-priority-queue-implementations`, `txt-priority-queue-implementations`, `docx-priority-queue-implementations` ...

Aliases: svar prioritetskoe, answer priority queue, forklaring prioritetskoe implementering, txt priority queue, docx priority queue, pq

Use: ADT definition and a cost comparison to justify choosing a heap. Tailor to Dijkstra/Prim use.

```text
A priority queue is an abstract data type that stores elements with priorities and supports insert(x, priority), find-min (or find-max) and remove-min (or remove-max), where the element with the highest priority leaves first, independently of the insertion order. Some versions also support decrease-key.

Implementation options (n elements)
- Unsorted array or list: insert O(1), find-min and remove-min O(n).
- Sorted array: find-min O(1) (remove-min O(1) at the right end), insert O(n) because of shifting.
- Balanced BST such as AVL: insert, find-min and remove-min all O(log n).
- Binary heap: insert O(log n), find-min O(1), remove-min O(log n), build from n elements O(n), with a simple array and O(n) space.

Choice: the binary heap is the standard implementation because it gives O(log n) for the two operations that change the queue, and is simple and fast in practice. It is used in Dijkstra's and Prim's algorithms and in heapsort. A heap cannot search for an arbitrary key efficiently (O(n)).
```

## queue

### Answer: why a plain array queue has O(n) dequeue and how to fix it (`ans-queue-array-dequeue-shift`)

Prefixes: `ans-queue-array-dequeue-shift`, `svar-queue-array-dequeue-shift`, `txt-queue-array-dequeue-shift`, `docx-queue-array-dequeue-shift` ...

Aliases: svar koe array dequeue, answer naive array queue, forklaring koe tabel, txt array queue, docx array queue

Use: Short why-and-fix explanation. Tailor the queue size symbol.

```text
If a queue is stored in an array with the front always at index 0, dequeue is O(n) in the worst case.

Why: after removing A[0], the remaining n - 1 elements must be shifted one place to the left to keep the front at index 0. That is n - 1 assignments:
\[ (n - 1) \cdot O(1) = O(n) \]
Fix: do not move the elements, move the front instead. Keep an index head and advance it on dequeue. To reuse the freed cells at the start, let indices wrap around modulo the capacity (a circular buffer). Then enqueue and dequeue are both O(1).
Alternative fix: use a linked list with head and tail pointers, where dequeue removes the head in O(1).
```

### Answer: queue, definition and implementation (`ans-queue-definition`)

Prefixes: `ans-queue-definition`, `svar-queue-definition`, `txt-queue-definition`, `docx-queue-definition` ...

Aliases: svar koe, answer queue, forklaring koe fifo, txt queue, docx queue, fifo

Use: Definition, operations and an implementation that makes both ends O(1). Tailor the implementation.

```text
A queue is an abstract data type that follows the First-In, First-Out (FIFO) principle: the element that was enqueued first is the first to be dequeued.

Operations
- enqueue(x): add x at the back.
- dequeue(): remove and return the front element (error on an empty queue).
- front() or peek(): read the front element.
- isEmpty() and size().

Implementation: a singly linked list with head and tail pointers, or a circular buffer. With a linked list, enqueue adds at tail and dequeue removes at head, both O(1). With a circular buffer both are O(1) too. A plain array with the front fixed at index 0 would make dequeue O(n), because all elements shift one place.

Space: O(n). Typical uses: breadth-first search, scheduling, buffering.
Invariant: elements leave in the same order as they entered.
```

## recurrence

### Answer: statement of the master theorem (`ans-master-theorem`)

Prefixes: `ans-master-theorem`, `svar-master-theorem`, `txt-master-theorem`, `docx-master-theorem` ...

Aliases: svar master theorem, answer master theorem statement, forklaring mastersaetning, txt master, docx master, master method cases

Use: Paste as the statement before applying it. Follow with ans-master-theorem-apply for the worked check.

```text
Master theorem. Let a \ge 1 and b > 1 be constants, and let T(n) = a\,T(n/b) + f(n), where n = the input size. The recurrence describes a algorithm that splits the problem into a subproblems of size n/b and spends f(n) on splitting and combining. Compare f(n) with n^{\log_b a}, the total work at the leaves of the recursion tree.
- Case 1: if f(n) = O(n^{\log_b a - \epsilon}) for some \epsilon > 0, then T(n) = \Theta(n^{\log_b a}). The leaves dominate.
- Case 2: if f(n) = \Theta(n^{\log_b a}), then T(n) = \Theta(n^{\log_b a} \log n). Every level costs about the same.
- Case 3: if f(n) = \Omega(n^{\log_b a + \epsilon}) for some \epsilon > 0, and a\,f(n/b) \le c\,f(n) for some constant c < 1 and large n, then T(n) = \Theta(f(n)). The root dominates.
The theorem does not cover recurrences of the form T(n-1), and it has gaps when f(n) is between the cases (for example n \log n against n).
```

### Answer: applying the master theorem to a recurrence (`ans-master-theorem-apply`)

Prefixes: `ans-master-theorem-apply`, `svar-master-theorem-apply`, `txt-master-theorem-apply`, `docx-master-theorem-apply` ...

Aliases: svar apply master theorem, answer solve recurrence master, forklaring brug mastersaetning, txt master2, docx master2, solve T(n)=aT(n/b)+f(n)

Use: Fill in a, b, f(n), compute log_b a and choose the case. Example values give case 1: T(n)=8T(n/2)+n^2 is Theta(n^3).

```text
The recurrence is T(n) = 8\,T(n/2) + n^2, so a = 8, b = 2 and f(n) = n^2.
Step-by-step: first compute the critical exponent
\[ \log_b a = \log_{2} 8 = 3 \]
so n^{\log_b a} = n^{3}. Now compare f(n) = n^2 with n^{3}: f(n) grows polynomially slower, since n^2 = O(n^(3-1)), with epsilon = 1. This is case 1 of the master theorem, therefore
\[ T(n) = \Theta(n^3) \]
```

### Answer: T(n) = 2T(n-1) + O(1) is O(2^n) (`ans-recurrence-2t-n-1`)

Prefixes: `ans-recurrence-2t-n-1`, `svar-recurrence-2t-n-1`, `txt-recurrence-2t-n-1`, `docx-recurrence-2t-n-1` ...

Aliases: svar recurrence 2T(n-1), answer exponential recurrence, forklaring rekursionsligning eksponentiel, txt rec4, docx rec4, towers of hanoi recurrence

Use: Use for Towers of Hanoi and naive subset recursion. The master theorem does NOT apply (n-1 is not n/b).

```text
The time complexity is \Theta(2^n), where n = the input size, for example the number of disks. The function hanoi makes two recursive calls on size n-1 and does constant work, so
\[ T(n) = 2T(n-1) + c, \quad T(0) = d \]
Step-by-step (unrolling): after k substitutions
\[ T(n) = 2^k T(n-k) + c(2^k - 1) \]
Setting k = n gives
\[ T(n) = 2^n d + c(2^n - 1) = \Theta(2^n) \]
The master theorem cannot be used here, because the subproblem size is n-1 and not n/b. For Towers of Hanoi the number of moves is exactly 2^n - 1.
Space complexity: O(n) for the recursion stack.
```

### Answer: T(n) = T(n/2) + O(1) is O(log n) (binary search) (`ans-recurrence-binary-search`)

Prefixes: `ans-recurrence-binary-search`, `svar-recurrence-binary-search`, `txt-recurrence-binary-search`, `docx-recurrence-binary-search` ...

Aliases: svar binary search recurrence, answer halving recurrence, forklaring binaer soegning rekursionsligning, txt binsearch, docx binsearch, T(n/2)+1

Use: Use for binary search on a sorted array and BST lookup in a balanced tree.

```text
The time complexity is O(\log n) in the worst case, where n = the number of elements in the sorted array. Binary search compares with the middle element, which costs constant time, and then continues in one half, so
\[ T(n) = T(n/2) + c, \quad T(1) = d \]
Step-by-step (unrolling): after k steps
\[ T(n) = T(n/2^k) + k \cdot c \]
The size reaches 1 when 2^k = n, i.e. k = \log_2 n, giving T(n) = d + c \log_2 n = \Theta(\log n). Master theorem check: a = 1, b = 2, f(n) = c = \Theta(n^{\log_2 1}) = \Theta(1), which is case 2, so T(n) = \Theta(\log n).
The best case is O(1) (the middle element is the key). Space complexity: O(1) for the iterative version and O(\log n) for the recursive version because of the stack.
Precondition: the array must be sorted and allow O(1) indexing.
```

### Answer: T(n) = T(n/2) + O(n) is O(n) (`ans-recurrence-halving-linear`)

Prefixes: `ans-recurrence-halving-linear`, `svar-recurrence-halving-linear`, `txt-recurrence-halving-linear`, `docx-recurrence-halving-linear` ...

Aliases: svar halving linear recurrence, answer geometric series recurrence, forklaring T(n/2)+n, txt rec3, docx rec3, quickselect average recurrence

Use: Use when only one half is processed but the split costs linear time (quickselect on average, some partition schemes).

```text
The time complexity is \Theta(n), where n = the input size. The algorithm partitions the input in linear time and then recurses on one half only, so
\[ T(n) = T(n/2) + cn \]
Step-by-step: unrolling gives a geometric series, since the work halves at each level:
\[ cn + c\frac{n}{2} + c\frac{n}{4} + \dots \le cn \sum_{k=0}^{\infty} \left(\frac{1}{2}\right)^k = 2cn \]
So T(n) = O(n), and T(n) \ge cn gives \Omega(n), hence \Theta(n). Master theorem check: a = 1, b = 2, n^{\log_2 1} = 1, and f(n) = cn = \Omega(n^{0+\epsilon}) with the regularity condition f(n/2) = cn/2 \le \frac{1}{2} f(n) satisfied, which is case 3, so T(n) = \Theta(n).
```

### Answer: T(n) = 2T(n/2) + O(n) is O(n log n) (merge sort) (`ans-recurrence-merge-sort`)

Prefixes: `ans-recurrence-merge-sort`, `svar-recurrence-merge-sort`, `txt-recurrence-merge-sort`, `docx-recurrence-merge-sort` ...

Aliases: svar merge sort recurrence, answer divide and conquer nlogn, forklaring flettesortering rekursionsligning, txt mergesort, docx mergesort, 2T(n/2)+n

Use: Use for merge sort and any algorithm that splits in two halves and combines in linear time. The recursion tree is the full derivation, the master theorem is the quick check.

```text
The time complexity is \Theta(n \log n) in the best, average and worst case, where n = the number of elements. Merge sort splits the input into two halves, sorts each recursively, and combines them in linear time (merging), so
\[ T(n) = 2T(n/2) + cn, \quad T(1) = d \]
Step-by-step with a recursion tree: level k has 2^k subproblems, each of size n/2^k. The work at level k is
\[ 2^k \cdot c \cdot \frac{n}{2^k} = cn \]
so every level costs cn. The sizes reach 1 after \log_2 n halvings, so there are \log_2 n + 1 levels. The total is
\[ cn(\log_2 n + 1) = \Theta(n \log n) \]
Check with the master theorem: a = 2, b = 2, f(n) = cn = \Theta(n^{\log_2 2}) = \Theta(n), which is case 2, so T(n) = \Theta(n \log n).
Space complexity: O(n) extra space for the merge buffer, plus O(\log n) for the recursion stack.
```

### Answer: T(n) = T(n-1) + O(1) is O(n) (`ans-recurrence-t-n-1-const`)

Prefixes: `ans-recurrence-t-n-1-const`, `svar-recurrence-t-n-1-const`, `txt-recurrence-t-n-1-const`, `docx-recurrence-t-n-1-const` ...

Aliases: svar recurrence n minus 1 constant, answer linear recursion, forklaring rekursionsligning lineaer, txt rec1, docx rec1, factorial recurrence

Use: Use for recursive list traversal, factorial, sum of array by recursion. Tailor the function name.

```text
The time complexity is \Theta(n), where n = the input size. The function sum does constant work and then calls itself on an input that is one smaller, so
\[ T(n) = T(n-1) + c, \quad T(0) = d \]
Step-by-step (unrolling): substituting the recurrence into itself repeatedly gives
\[ T(n) = T(n-2) + 2c = T(n-3) + 3c = \dots = T(0) + n \cdot c \]
So T(n) = d + cn = \Theta(n). Intuitively there are n+1 calls, one per value from n down to 0, and each costs a constant.
Space complexity: O(n), because the recursion stack is n calls deep (no tail-call optimisation assumed).
```

### Answer: T(n) = T(n-1) + O(n) is O(n^2) (`ans-recurrence-t-n-1-linear`)

Prefixes: `ans-recurrence-t-n-1-linear`, `svar-recurrence-t-n-1-linear`, `txt-recurrence-t-n-1-linear`, `docx-recurrence-t-n-1-linear` ...

Aliases: svar recurrence n minus 1 linear, answer quadratic recursion, forklaring rekursionsligning kvadratisk, txt rec2, docx rec2, selection sort recurrence

Use: Use for recursive selection sort, worst-case quicksort (unbalanced partition), or a recursion that does a linear scan per call.

```text
The time complexity is \Theta(n^2), where n = the input size. The function selection sort does a linear amount of work (finding the minimum) and then recurses on an input of size n-1, so
\[ T(n) = T(n-1) + cn, \quad T(1) = d \]
Step-by-step (unrolling): the work done at the levels of the recursion is cn, c(n-1), c(n-2), ..., c \cdot 2, plus d at the bottom. Summing,
\[ T(n) = c\,(n + (n-1) + \dots + 2) + d \le c \cdot \frac{n(n+1)}{2} + d \]
which is \Theta(n^2) by the arithmetic series formula.
This is also the worst case of quicksort when the pivot is always the smallest or largest element.
Space complexity: O(n) for the recursion stack.
```

## recursion

### Answer: prove a recursive algorithm correct by induction and argue termination (`ans-recursion-induction`)

Prefixes: `ans-recursion-induction`, `svar-recursion-induction`, `txt-recursion-induction`, `docx-recursion-induction` ...

Aliases: svar rekursion bevis induktion, answer recursion correctness induction, forklaring rekursion terminering, txt induction proof recursion, docx recursion termination, call stack depth

Use: Fill the specification, base case and measure. Includes the call stack depth and space statement.

```text
Specification
The function sum(n) should return the sum of the integers from 1 to n, for every integer \( n \ge 0 \).
Base case
For \( n = 0 \) the function returns 0 directly, without a recursive call, which is correct because the empty sum is 0.
Induction step
Assume (induction hypothesis) that the recursive call on the smaller input \( n-1 \) returns the correct result the sum of 1 to n-1. The function combines this result by adding n, which gives
\[ \frac{(n-1)n}{2} + n = \frac{n(n+1)}{2} \]
which is the required result for n. By induction on n, the function is correct for all inputs in its domain.
Termination
Every recursive call is made on an argument that is strictly smaller (the measure n decreases by at least 1 each call) and the measure cannot go below the base case. So the recursion reaches a base case after finitely many calls.
Cost
Number of calls: \( n+1 \), each doing \( O(1) \) work outside the recursion, so the time is \( O(n) \).
Call stack: the maximum recursion depth is \( n+1 \) active calls, each using \( O(1) \) memory, so the extra space is \( O(n) \). Without recursion elimination, a depth that is proportional to n can cause a stack overflow for large n.
```

## sorting

### Answer: counting sort and radix sort with their conditions (`ans-sort-counting-radix`)

Prefixes: `ans-sort-counting-radix`, `svar-sort-counting-radix`, `txt-sort-counting-radix`, `docx-sort-counting-radix` ...

Aliases: svar taellesortering radixsortering, answer counting sort radix sort, forklaring linear sortering, txt counting sort O(n+k), docx radix sort, linear time sorting

Use: These beat the n log n bound only because they do not compare elements. State the condition on the keys.

```text
Counting sort
Counting sort sorts n integer keys in the range 0 to k. It counts how many times each key occurs, turns the counts into starting positions by prefix sums, and places each element in the output array at its position, going through the input from the back to keep it stable.
- Time: \( \Theta(n + k) \), one pass over the input and one over the counts. This is linear when \( k = O(n) \).
- Space: \( \Theta(n + k) \). Stable. Not in place.
- Condition: the keys are integers in a small known range. If k is much larger than n, for example \( k = n^2 \), it is not efficient.
Radix sort
Radix sort sorts numbers with d digits in base b by sorting on one digit at a time, starting with the least significant digit, using a stable sort (such as counting sort) for each pass.
- Time: \( \Theta(d \, (n + b)) \). For n integers below \( n^c \), choose base \( b = n \), giving \( d = c \) digits and \( \Theta(n) \) time.
- Space: \( \Theta(n + b) \).
- Condition: the digit sort must be stable, otherwise the order from earlier passes is lost.
Why this does not contradict the lower bound
The \( \Omega(n \log n) \) lower bound applies only to comparison sorts. Counting and radix sort use the values of the keys as array indices instead of comparing keys.
```

### Answer: heap sort running time and properties (`ans-sort-heap`)

Prefixes: `ans-sort-heap`, `svar-sort-heap`, `txt-sort-heap`, `docx-sort-heap` ...

Aliases: svar heapsort, answer heap sort, forklaring heap sort, txt heapsort O(n log n), docx heapsort, heapsort

Use: Covers build-heap O(n) and the n extractions. Not stable, in place.

```text
Idea
Heap sort first arranges the array as a max-heap, a complete binary tree in the array where every parent is at least as large as its children. Then it repeatedly swaps the root (the maximum) with the last element of the heap, shrinks the heap by one, and restores the heap property by sifting the new root down.
Running time
- Building the heap bottom-up takes \( O(n) \) time. Sifting down from a node of height h costs \( O(h) \), and there are at most \( \lceil n / 2^{h+1} \rceil \) nodes of height h, so
\[ \sum_{h=0}^{\lfloor \log_2 n \rfloor} \frac{n}{2^{h+1}} \cdot O(h) = O(n) \]
because \( \sum_{h \ge 0} \frac{h}{2^h} = 2 \).
- Then there are \( n-1 \) rounds, each with a sift-down of cost \( O(\log n) \), so \( O(n \log n) \).
The total is \( \Theta(n \log n) \) in the best, average and worst case.
Properties
- In place: \( O(1) \) extra space.
- Not stable, since swaps move elements over long distances.
- Its worst case is better than quicksort and it needs no extra memory, but it is usually slower in practice because of poor cache behaviour.
```

### Answer: insertion sort correctness and running time (`ans-sort-insertion`)

Prefixes: `ans-sort-insertion`, `svar-sort-insertion`, `txt-sort-insertion`, `docx-sort-insertion` ...

Aliases: svar indsaettelsessortering, answer insertion sort, forklaring insertion sort, txt insertion sort O(n^2), docx insertion sort, insertion sort

Use: Best/worst/average stated. Stable and in place.

```text
Idea
Insertion sort keeps the first i elements sorted. In each step it takes the next element and moves it left past all larger elements until it is in its place in the sorted prefix.
Correctness (loop invariant)
Before iteration i, the elements in positions 0 to \( i-1 \) are the original first i elements in sorted order. Iteration i inserts the element at position i into its place, so the invariant holds for \( i+1 \). When \( i = n \) the whole array is sorted.
Running time
Inserting element i takes between 0 and i comparisons and shifts.
- Worst case (reverse sorted input): element i is moved all the way, so the total is
\[ \sum_{i=1}^{n-1} i = \frac{n(n-1)}{2} = \Theta(n^2) \]
- Best case (already sorted input): one comparison per element, \( \Theta(n) \).
- Average case (random order): about half the worst-case work, still \( \Theta(n^2) \).
The running time is \( \Theta(n + I) \), where I is the number of inversions, so it is fast on nearly sorted data.
Properties
Space \( O(1) \) extra, so it is in place. It is stable if an element is moved only past strictly larger elements. It is a good choice for small or nearly sorted arrays.
```

### Answer: comparison sort lower bound Omega(n log n) with decision tree (`ans-sort-lower-bound`)

Prefixes: `ans-sort-lower-bound`, `svar-sort-lower-bound`, `txt-sort-lower-bound`, `docx-sort-lower-bound` ...

Aliases: svar nedre graense sortering, answer comparison sort lower bound, forklaring beslutningstrae, txt decision tree n log n, docx sorting lower bound, n factorial leaves

Use: Full argument including log2(n!) = Theta(n log n). Applies to comparison-based sorting only.

```text
Claim
Every comparison-based sorting algorithm needs \( \Omega(n \log n) \) comparisons in the worst case.
Proof
Model the algorithm as a binary decision tree. Each internal node is a comparison between two elements, and its two children correspond to the two outcomes. Each leaf is the output, a permutation of the input.
- To be correct on all inputs, the tree needs a distinct leaf for each of the \( n! \) possible orderings of n distinct elements. So the number of leaves is at least \( n! \).
- A binary tree of height h has at most \( 2^h \) leaves, so \( 2^h \ge n! \), that is
\[ h \ge \log_2 (n!) \]
- The height h is the number of comparisons on the longest path, which is the worst case.
Bounding the factorial
Upper bound: \( n! \le n^n \), so \( \log_2 (n!) \le n \log_2 n \). Lower bound: at least \( n/2 \) of the factors in \( n! \) are at least \( n/2 \), so \( n! \ge (n/2)^{n/2} \) and
\[ \log_2 (n!) \ge \frac{n}{2} \log_2 \frac{n}{2} = \Omega(n \log n) \]
So \( \log_2 (n!) = \Theta(n \log n) \).
Conclusion
Every comparison sort has worst-case running time \( \Omega(n \log n) \). Merge sort and heap sort, with \( O(n \log n) \), are therefore asymptotically optimal among comparison sorts.
```

### Answer: merge sort running time, space and stability (`ans-sort-merge`)

Prefixes: `ans-sort-merge`, `svar-sort-merge`, `txt-sort-merge`, `docx-sort-merge` ...

Aliases: svar fletningssortering, answer merge sort, forklaring merge sort, txt merge sort O(n log n), docx merge sort, mergesort

Use: Recurrence plus recursion-tree argument. Stability requires taking from the left half on ties.

```text
Idea
Merge sort splits the array into two halves, sorts each half recursively, and merges the two sorted halves into one sorted array. The base case is an array of at most one element.
Merging
Merging two sorted halves of total size n uses two pointers and always copies the smaller front element, so it takes \( \Theta(n) \) time and \( \Theta(n) \) extra space.
Running time
The recurrence is
\[ T(n) = 2 \, T(n/2) + \Theta(n) \]
The recursion tree has \( \log_2 n \) levels, and the merges on each level handle n elements in total, costing \( \Theta(n) \) per level. Hence
\[ T(n) = \Theta(n \log n) \]
in the best, average and worst case (the same follows from case 2 of the master theorem with \( a = 2 \), \( b = 2 \) and \( f(n) = \Theta(n) \)).
Properties
- Space: \( \Theta(n) \) for the merge buffer plus \( O(\log n) \) for the recursion stack.
- Stable: when two elements are equal, the merge takes the one from the left half first.
- Not in place with the usual array implementation.
- Its running time does not depend on the input order, which makes it a safe choice, and it works well on linked lists and external data.
```

### Answer: quicksort average case O(n log n) with random pivot (`ans-sort-quick-average`)

Prefixes: `ans-sort-quick-average`, `svar-sort-quick-average`, `txt-sort-quick-average`, `docx-sort-quick-average` ...

Aliases: svar quicksort gennemsnit, answer quicksort average case, forklaring quicksort forventet tid, txt quicksort expected time, docx quicksort average, expected comparisons

Use: Pair-comparison argument. Rank elements in sorted order z_1 < ... < z_n.

```text
Claim
With a uniformly random pivot (or on a random input permutation with distinct keys), quicksort makes \( O(n \log n) \) comparisons in expectation.
Derivation
Name the elements \( z_1 < z_2 < \dots < z_n \) in sorted order. Two elements are compared at most once, because after being compared one of them is the pivot and is then excluded from later calls. The elements \( z_i \) and \( z_j \) with \( i < j \) are compared only if one of them is the first pivot chosen among the \( j - i + 1 \) elements \( z_i, \dots, z_j \). If another element between them is chosen first, they are separated and never compared. All of these elements are equally likely to be picked first, so
\[ P(z_i \text{ and } z_j \text{ compared}) = \frac{2}{j-i+1} \]
The expected number of comparisons is the sum over all pairs:
\[ \sum_{i=1}^{n-1} \sum_{j=i+1}^{n} \frac{2}{j-i+1} \le 2 n \sum_{k=2}^{n} \frac{1}{k} \le 2 n \ln n = O(n \log n) \]
using that the harmonic sum \( \sum_{k=1}^{n} \frac{1}{k} \) is at most \( 1 + \ln n \).
Conclusion
The expected running time is \( \Theta(n \log n) \). The worst case is still \( \Theta(n^2) \), but it has very small probability with random pivots. Quicksort is usually fast in practice because partitioning is cache-friendly and in place, using \( O(\log n) \) expected stack space.
```

### Answer: quicksort worst and best case with the recurrence (`ans-sort-quick-worst`)

Prefixes: `ans-sort-quick-worst`, `svar-sort-quick-worst`, `txt-sort-quick-worst`, `docx-sort-quick-worst` ...

Aliases: svar quicksort vaerste tilfaelde, answer quicksort worst case, forklaring quicksort n^2, txt quicksort recurrence, docx quicksort worst, quick sort

Use: Say which pivot rule is used. Worst case needs bad pivots on every level, e.g. sorted input with first-element pivot.

```text
Idea
Quicksort chooses a pivot, partitions the array so that smaller elements come before the pivot and larger after it, and sorts the two parts recursively. Partitioning n elements costs \( \Theta(n) \).
Worst case
If the pivot is always the smallest or the largest element, one part has \( n-1 \) elements and the other is empty. With the pivot rule first element, this happens when the input is already sorted. Then
\[ T(n) = T(n-1) + \Theta(n) \]
Unrolling gives
\[ T(n) = n + (n-1) + \dots + 1 = \frac{n(n+1)}{2} = \Theta(n^2) \]
The recursion depth is n, so the stack can use \( \Theta(n) \) space.
Best case
If the pivot is always the median, the parts have equal size:
\[ T(n) = 2 \, T(n/2) + \Theta(n) = \Theta(n \log n) \]
The depth is \( \log_2 n \).
Conclusion
The worst case is \( \Theta(n^2) \) and the best case is \( \Theta(n \log n) \). Choosing the pivot randomly or as the median of three makes the worst case unlikely. Recursing on the smaller part first and looping on the larger part keeps the stack depth at \( O(\log n) \).
```

### Answer: selection sort and bubble sort running time and properties (`ans-sort-selection-bubble`)

Prefixes: `ans-sort-selection-bubble`, `svar-sort-selection-bubble`, `txt-sort-selection-bubble`, `docx-sort-selection-bubble` ...

Aliases: svar udvalgssortering boblesortering, answer selection sort bubble sort, forklaring selection bubble, txt selection sort, docx bubble sort, simple sorts

Use: Delete the algorithm that is not asked about. Both are Theta(n^2) in the worst case.

```text
Selection sort
In round i, selection sort finds the smallest element among positions i to \( n-1 \) and swaps it into position i. Finding the minimum of \( n - i \) elements takes \( n - i - 1 \) comparisons, regardless of the input order, so the total number of comparisons is
\[ \sum_{i=0}^{n-2} (n-1-i) = \frac{n(n-1)}{2} = \Theta(n^2) \]
in the best, average and worst case. It makes at most \( n-1 \) swaps. It is in place, \( O(1) \) extra space, and not stable, because the long-distance swap can move an element past an equal element.
Bubble sort
Bubble sort repeatedly passes through the array and swaps adjacent elements that are in the wrong order. After pass i, the i largest elements are in their final positions at the end.
- Worst case (reverse sorted): pass i makes \( n - i \) comparisons, in total \( \frac{n(n-1)}{2} = \Theta(n^2) \).
- Best case (already sorted): with an early exit when a pass makes no swap, one pass is enough, so \( \Theta(n) \). Without the early exit it is always \( \Theta(n^2) \).
- Average case: \( \Theta(n^2) \).
It is in place and stable (adjacent swaps only happen for strictly out-of-order pairs).
Conclusion
Both are \( \Theta(n^2) \) and only suitable for small inputs.
```

### Answer: definitions of stable sort and in-place algorithm (`ans-stable-inplace`)

Prefixes: `ans-stable-inplace`, `svar-stable-inplace`, `txt-stable-inplace`, `docx-stable-inplace` ...

Aliases: svar stabil in place, answer stable sorting in-place definition, forklaring stabil sortering, txt stable in place, docx stable sort, stability

Use: Definitions plus a prose overview of which standard sorts have the properties.

```text
Definitions
A sorting algorithm is stable if elements with equal keys keep their relative order from the input in the output. For example, if records are sorted by grade and two students have the same grade, the one who came first in the input still comes first. Stability matters when we sort by several keys in turn (as radix sort does).
An algorithm is in place if it uses only \( O(1) \) extra memory in addition to the input array (some authors also allow \( O(\log n) \) for the recursion stack).
Overview
- Insertion sort: stable, in place, worst case \( \Theta(n^2) \).
- Bubble sort: stable, in place, worst case \( \Theta(n^2) \).
- Selection sort: not stable, in place, always \( \Theta(n^2) \).
- Merge sort: stable, not in place (\( \Theta(n) \) extra), \( \Theta(n \log n) \) always.
- Quicksort: not stable (usual array version), in place apart from the \( O(\log n) \) stack, worst case \( \Theta(n^2) \), average \( \Theta(n \log n) \).
- Heap sort: not stable, in place, \( \Theta(n \log n) \) always.
- Counting sort: stable, not in place, \( \Theta(n + k) \).
Example showing instability
Selection sort on the keys 2a, 2b, 1 swaps 2a with 1 in the first round and gives 1, 2b, 2a, which reverses the order of the two equal keys.
```

## stack

### Answer: stack, definition and implementation (`ans-stack-definition`)

Prefixes: `ans-stack-definition`, `svar-stack-definition`, `txt-stack-definition`, `docx-stack-definition` ...

Aliases: svar stak, answer stack, forklaring stak lifo, txt stack, docx stack, lifo

Use: Definition, operations, invariants. Tailor the implementation (array or linked list).

```text
A stack is an abstract data type that follows the Last-In, First-Out (LIFO) principle: the element that was pushed last is the first to be popped.

Operations
- push(x): add x on top.
- pop(): remove and return the top element (error or exception on an empty stack).
- top() or peek(): return the top element without removing it.
- isEmpty() and size().

Implementation: a dynamic array where the top is the last element, or a singly linked list where the top is the head. With the array the top is at index n - 1, so push and pop touch only the back. With the linked list push and pop work on head. Then every operation is O(1) (push is amortized O(1) with a dynamic array). Space is O(n).

Typical uses: function call stack and recursion, undo, matching parentheses, depth-first search.
Invariant: the elements are removed in the reverse of the order they were inserted.
```

## strings

### Answer: KMP string search idea and running time (`ans-kmp`)

Prefixes: `ans-kmp`, `svar-kmp`, `txt-kmp`, `docx-kmp` ...

Aliases: svar kmp, answer knuth morris pratt, forklaring kmp stringsoegning, txt kmp failure function, docx kmp, prefix function

Use: Course covers KMP. Text of length n, pattern of length m.

```text
Problem
Find all occurrences of a pattern P of length m in a text T of length n. The naive method compares the pattern at every position of the text and takes \( O(nm) \) in the worst case, because after a mismatch it starts over and re-reads text characters.
Idea
The Knuth-Morris-Pratt algorithm never moves backwards in the text. It precomputes a failure table (prefix function) \( \pi \), where \( \pi[j] \) is the length of the longest proper prefix of P[0..j] that is also a suffix of P[0..j]. When a mismatch occurs after matching j characters, the pattern is shifted so that the next comparison continues with the first \( \pi[j-1] \) characters already known to match, and the text pointer stays where it is.
Step-by-step
- Build \( \pi \) for P (the pattern is matched against itself).
- Scan the text from left to right. On a match, advance both pointers. On a mismatch with \( j > 0 \), set \( j = \pi[j-1] \) and compare again. On a mismatch with \( j = 0 \), advance the text pointer. When \( j = m \), report an occurrence and set \( j = \pi[m-1] \).
Running time
The text pointer only moves forward. Each mismatch step lowers j, and j rises by at most one per text character, so the total number of lowering steps is at most n. The scan costs \( O(n) \), and building \( \pi \) with the same argument costs \( O(m) \). The total is \( O(n + m) \), and the space is \( O(m) \).
Example: for P = ABABC, the failure table is 0, 0, 1, 2, 0.
```

## trees

### Answer: AVL tree, definition and balance factor (`ans-avl-definition-balance-factor`)

Prefixes: `ans-avl-definition-balance-factor`, `svar-avl-definition-balance-factor`, `txt-avl-definition-balance-factor`, `docx-avl-definition-balance-factor` ...

Aliases: svar avl trae, answer avl definition, forklaring avl balancefaktor, txt avl definition, docx avl definition, balance factor, self balancing

Use: Definition with height convention and balance factor. State your sign convention.

```text
An AVL tree is a self-balancing binary search tree. It satisfies the BST property and, in addition, the AVL property: for every node, the heights of its left and right subtrees differ by at most 1.

Balance factor of a node (convention used here: height of the left subtree minus height of the right subtree, with the empty tree having height -1):
\[ bf(x) = h(x.left) - h(x.right) \]
In a valid AVL tree bf(x) \in \{-1, 0, 1\} for every node. If an insertion or deletion makes bf(x) equal to +2 or -2, the node x is unbalanced and is repaired with a rotation. Each node stores its height (or balance factor), which is updated on the way back up from the modification.

Purpose: the AVL property keeps the height at O(log n), so search, insert and delete are O(log n) in the worst case, not only on average. Space is O(n), with one extra integer per node.
```

### Answer: why AVL height is O(log n) (minimum nodes recurrence) (`ans-avl-height-log-n`)

Prefixes: `ans-avl-height-log-n`, `svar-avl-height-log-n`, `txt-avl-height-log-n`, `docx-avl-height-log-n` ...

Aliases: svar avl hoejde log n, answer avl height proof, forklaring avl fibonacci, txt avl height, docx avl height, fibonacci tree, minimum nodes avl

Use: Full proof with the recurrence N(h). Tailor the level of detail; the short version is the last paragraph.

```text
Claim: an AVL tree with n nodes has height h = O(log n), more precisely h < 1.45 \log_2 (n + 2).

Proof. Let N(h) be the smallest number of nodes in an AVL tree of height h. A tree with the fewest nodes has a root, one subtree of height h - 1 (itself minimal) and, since the heights may differ by at most 1, a second subtree of height h - 2 (also minimal). Hence
\[ N(h) = N(h-1) + N(h-2) + 1, \quad N(0) = 1, \; N(1) = 2 \]
This gives 1, 2, 4, 7, 12, 20, ... Adding 1 to both sides shows that N(h) + 1 follows the Fibonacci recurrence, so N(h) + 1 = F_{h+3}, which grows like \varphi^h with \varphi \approx 1.618.

A simple bound: N(h) > 2 N(h-2), so N(h) \ge 2^{\lfloor h/2 \rfloor}. A tree of height h with n nodes needs n \ge N(h), so
\[ n \ge 2^{\lfloor h/2 \rfloor} \;\Rightarrow\; h \le 2 \log_2 n + 1 \]
The number of nodes grows exponentially with the height, so the height is logarithmic in n: h = O(log n). As search, insert and delete follow one path of length at most h, they are O(log n) in the worst case.
```

### Answer: AVL insertion needs at most one rotation, deletion up to O(log n) (`ans-avl-insert-one-rotation-delete-log`)

Prefixes: `ans-avl-insert-one-rotation-delete-log`, `svar-avl-insert-one-rotation-delete-log`, `txt-avl-insert-one-rotation-delete-log`, `docx-avl-insert-one-rotation-delete-log` ...

Aliases: svar avl indsaettelse sletning rotation, answer avl insert delete rotations, forklaring avl en rotation, txt avl insert delete, docx avl insert delete

Use: Contrast of insertion vs deletion with justification. Tailor the exact claim asked about.

```text
Insertion: after one insertion into an AVL tree at most one rebalancing step is needed, that is one single rotation or one double rotation.

Why: the new leaf increases the height of the subtrees along the path from the root by at most 1. Let z be the lowest node that becomes unbalanced. The rotation at z restores that subtree to the height it had before the insertion. Therefore no node above z sees a height change and all ancestors stay balanced. Total cost: O(log n) to find the position and update heights along the path, plus O(1) for the rotation.

Deletion: a deletion may need up to one rotation on every level of the path from the deleted position to the root, that is O(log n) rotations. A rotation after a deletion can leave the subtree one level shorter than before, so the imbalance moves up to the parent. Each rotation costs O(1) and the path has length O(log n), so the total cost of a deletion is still O(log n).

Summary: insert needs at most 1 rotation (O(1)), delete up to O(log n) rotations, and both operations cost O(log n) in total in the worst case.
```

### Answer: the four AVL rotation cases (LL, RR, LR, RL) (`ans-avl-rotations-four-cases`)

Prefixes: `ans-avl-rotations-four-cases`, `svar-avl-rotations-four-cases`, `txt-avl-rotations-four-cases`, `docx-avl-rotations-four-cases` ...

Aliases: svar avl rotationer, answer avl rotations, forklaring avl rotation ll rr lr rl, txt avl rotation, docx avl rotation, single double rotation

Use: Describes each case in prose. Tailor by naming the unbalanced node z, its child y and the case that occurs.

```text
Let z be the lowest unbalanced node (balance factor +2 or -2 after the insertion) and y its taller child. The case is named by the path from z towards the newly inserted key.

LL case (left-left): the key was inserted into the left subtree of the left child. Fix: one single right rotation around z. The child y becomes the new subtree root, z becomes the right child of y, and the old right subtree of y becomes the left subtree of z.

RR case (right-right): the key was inserted into the right subtree of the right child. Fix: one single left rotation around z. The child y becomes the new root, z becomes the left child of y, and the old left subtree of y becomes the right subtree of z.

LR case (left-right): the key was inserted into the right subtree of the left child. A single rotation does not help. Fix: a double rotation: first a left rotation around y (which turns it into an LL case), then a right rotation around z. The grandchild becomes the new subtree root.

RL case (right-left): the key was inserted into the left subtree of the right child. Fix: first a right rotation around y, then a left rotation around z. The grandchild becomes the new subtree root.

For this task: inserting 25 makes node 30 unbalanced; this is a LR case, so we rotate left around 20 and then right around 30. A rotation changes O(1) pointers and keeps the in-order sequence, so the BST property is preserved.
```

### Answer: AVL tree vs plain BST (`ans-avl-vs-bst`)

Prefixes: `ans-avl-vs-bst`, `svar-avl-vs-bst`, `txt-avl-vs-bst`, `docx-avl-vs-bst` ...

Aliases: svar avl eller bst, answer avl versus bst, forklaring avl fordel, txt avl vs bst, docx avl vs bst, why balance

Use: Short comparison, worst-case statements. Tailor with the scenario (sorted input, many searches).

```text
A plain BST has height between log n and n - 1, depending on the insertion order, so search, insert and delete are O(h) = O(n) in the worst case (for example when the keys arrive sorted). An AVL tree keeps the height at most about 1.44 log_2 n by rebalancing with rotations, so the same operations are O(log n) in the worst case.

Costs of AVL: each node stores its height or balance factor (extra space), insert and delete are somewhat more complex and have a larger constant factor because of height updates and rotations.

Recommendation: in this scenario the keys may arrive in sorted order, or there are many more searches than updates, so an AVL tree is preferable and gives a guaranteed O(log n). A plain BST is acceptable when the insertion order is random and simplicity matters, because the expected height is then O(log n). Both use O(n) space, and an in-order traversal of either gives the sorted keys in O(n).
```

### Answer: binary search tree, definition and BST property (`ans-bst-definition-property`)

Prefixes: `ans-bst-definition-property`, `svar-bst-definition-property`, `txt-bst-definition-property`, `docx-bst-definition-property` ...

Aliases: svar binaert soegetrae, answer bst definition, forklaring bst egenskab, txt bst definition, docx bst definition, bst property, search tree

Use: Opening definition for BST questions, including height convention. Tailor duplicates handling.

```text
A binary search tree (BST) is a binary tree in which every node stores a key and has at most two children (left and right), and which satisfies the BST property: for every node x, all keys in the left subtree of x are smaller than the key of x, and all keys in the right subtree are larger. Keys are assumed unique.

Height: the height of a tree is the number of edges on the longest path from the root to a leaf. A single node has height 0, and the empty tree has height -1. All main operations (search, insert, delete, minimum, maximum, successor) follow one root-to-leaf path, so they cost O(h), where h is the height.

Because a plain BST is not self-balancing, h depends on the insertion order: O(log n) at best (balanced) and O(n) at worst (a chain). Space is O(n).
```

### Answer: BST delete, three cases with in-order successor (`ans-bst-delete-cases`)

Prefixes: `ans-bst-delete-cases`, `svar-bst-delete-cases`, `txt-bst-delete-cases`, `docx-bst-delete-cases` ...

Aliases: svar bst slet, answer bst delete, forklaring bst sletning, txt bst delete, docx bst delete, remove node two children, successor

Use: Standard answer for 'explain the procedure for deleting a node with two children'. Tailor the node and the choice successor/predecessor.

```text
First search for the node z with the key 15. There are three cases.

Case 1: z is a leaf. Remove it by setting the pointer in its parent to null.

Case 2: z has exactly one child. Replace z by its child: the parent of z now points to the child of z. The BST property is kept because the whole child subtree already lay on the correct side of the parent.

Case 3: z has two children. Find the in-order successor s, which is the smallest key in the right subtree of z (go once right, then left as far as possible). Copy the key of s into z, and then delete s from the right subtree. The node s has no left child (otherwise it would not be the minimum), so deleting s is case 1 or case 2. The BST property holds: s is larger than every key in the left subtree of z and not larger than any key in the right subtree. Symmetrically, the in-order predecessor (the largest key in the left subtree) can be used.
For this task: the successor of 15 is 20, so 20 replaces 15.

Complexity: searching O(h), finding the successor O(h), the removal itself O(1), so O(h) in total: O(log n) balanced, O(n) worst case.
```

### Answer: BST height in the best and worst case (`ans-bst-height-best-worst`)

Prefixes: `ans-bst-height-best-worst`, `svar-bst-height-best-worst`, `txt-bst-height-best-worst`, `docx-bst-height-best-worst` ...

Aliases: svar bst hoejde, answer tree height, forklaring traehoejde, txt bst height, docx bst height, height of tree

Use: Height bounds with derivation. Convention: edges on the longest path. Tailor n and the concrete tree height.

```text
Definition: the height of a tree is the number of edges on the longest path from the root to a leaf; a single node has height 0.

For a binary tree with n nodes and height h the following bounds hold.
Worst case: each level has just one node, so the tree is a chain and
\[ h = n - 1 = O(n) \]
Best case: a binary tree of height h has at most 2^{h+1} - 1 nodes (level d has at most 2^d nodes). So n \le 2^{h+1} - 1, and taking logarithms
\[ h \ge \log_2 (n + 1) - 1 \]
The smallest possible height is therefore \lceil \log_2 (n+1) \rceil - 1 = \lfloor \log_2 n \rfloor, reached by a (nearly) complete tree, which is O(log n).

For this task: n = 7 nodes, so the best height is 2 and the worst height is 6. The tree drawn has height 3, so it lies between.
Consequence: search, insert and delete cost O(h), that is between O(log n) and O(n) depending on the insertion order.
```

### Answer: in-order traversal of a BST gives sorted order (`ans-bst-inorder-sorted`)

Prefixes: `ans-bst-inorder-sorted`, `svar-bst-inorder-sorted`, `txt-bst-inorder-sorted`, `docx-bst-inorder-sorted` ...

Aliases: svar inorder sorteret, answer inorder traversal bst, forklaring inorder gennemgang, txt inorder, docx inorder, traversal order

Use: Claim plus proof by induction and the cost. Tailor with the concrete traversal output.

```text
Claim: an in-order traversal (left subtree, then the node, then right subtree) of a binary search tree visits the keys in increasing order.

Proof by induction on the number of nodes. The empty tree is trivially sorted. For a tree with root r, the BST property says that all keys in the left subtree are smaller than r and all keys in the right subtree are larger. By the induction hypothesis the in-order traversal of the left subtree outputs its keys sorted, and likewise for the right subtree. The traversal outputs the sorted left keys (all smaller than r), then r, then the sorted right keys (all larger than r). The concatenation is sorted.

Complexity: every node is visited once and does O(1) work, so the traversal takes Theta(n) time. The recursion uses O(h) stack space.
For this task the output is 8, 15, 20, 25, 30, 42, 68. Pre-order (node, left, right) and post-order (left, right, node) do not give sorted output; in-order is a quick correctness check for a drawn BST.
```

### Answer: how insertion order decides the BST shape (forced structure) (`ans-bst-insertion-order-shape`)

Prefixes: `ans-bst-insertion-order-shape`, `svar-bst-insertion-order-shape`, `txt-bst-insertion-order-shape`, `docx-bst-insertion-order-shape` ...

Aliases: svar bst indsaettelsesraekkefoelge, answer bst insertion order, forklaring traeform raekkefoelge, txt bst shape, docx bst shape, force specific tree

Use: Modelled on the 2026 exam Q2 task c (left side only left children, right side only right children). Tailor root, sequences and keys.

```text
The first key inserted becomes the root. Every later key is compared with the root and goes to the left subtree if it is smaller and to the right subtree if it is larger. Inside a subtree its first inserted key becomes the subtree root, and so on. Therefore the shape of the tree is fully decided by the order of insertion, and the relative order of keys within each subtree matters.

To make all internal nodes left of the root have only a left child, the keys smaller than the root must be inserted in decreasing order: each new key is then smaller than all earlier keys in that part and becomes the left child of the previous one. To make all internal nodes right of the root have only a right child, the larger keys must be inserted in increasing order.

Sequence for this task: 42, 30, 25, 20, 15, 8, 68. The root is 42. The keys 30, 25, 20, 15, 8 are smaller and arrive in decreasing order, so they form a left-going chain. The key 68 is larger, so it becomes the right child. The two subtrees can be interleaved in time without changing the shape, as long as each side keeps its own order.
```

### Answer: BST search and insert (`ans-bst-search-insert`)

Prefixes: `ans-bst-search-insert`, `svar-bst-search-insert`, `txt-bst-search-insert`, `docx-bst-search-insert` ...

Aliases: svar bst soeg indsaet, answer bst search insert, forklaring bst soegning, txt bst search, docx bst insert

Use: Procedure and complexity in prose. Tailor the key being inserted and the path taken.

```text
Search for key k: start at the root. If the node is empty, k is not in the tree. If k equals the node key, it is found. If k is smaller, continue in the left subtree; if larger, continue in the right subtree. Each step discards one whole subtree because of the BST property.

Insert key k: perform the same search. The search ends at an empty position (a null child); a new leaf with key k is attached there. If k is already present, nothing is inserted (unique keys).
For this task: inserting 25 follows the path 42 -> 15 -> 30 -> 20 and becomes the right child of 20.

Complexity: both operations visit at most one node per level, so they cost O(h). With n nodes this is O(log n) in a balanced tree and O(n) in the worst case (a degenerate tree). Insertion allocates one node, O(1) extra. Recursion uses O(h) stack space; an iterative version uses O(1).
```

### Answer: why sorted insertion makes a BST degenerate (O(n)) (`ans-bst-sorted-insertion-degenerate`)

Prefixes: `ans-bst-sorted-insertion-degenerate`, `svar-bst-sorted-insertion-degenerate`, `txt-bst-sorted-insertion-degenerate`, `docx-bst-sorted-insertion-degenerate` ...

Aliases: svar bst sorteret indsaettelse, answer degenerate bst, forklaring skaevt trae, txt degenerate tree, docx degenerate tree, worst case bst, linked list tree

Use: Explains the worst case with the exact sum. Tailor keys and n.

```text
If the keys 1, 2, 3, ..., n are inserted into an empty BST in sorted (increasing) order, the BST becomes a chain of height n - 1, and search, insert and delete cost O(n) in the worst case.

Why: the first key becomes the root. Every following key is larger than all keys already in the tree, so the BST property sends it to the right at every node, and it becomes the right child of the previously inserted node. No node ever gets a left child, so the tree is effectively a linked list. Decreasing order gives a chain to the left.

Step-by-step cost: inserting the i-th key walks i - 1 edges, so building the tree costs
\[ 0 + 1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2} = \Theta(n^2) \]
Searching for the last key costs n steps, which is O(n), no better than a linked list.

Fix: insert in a random or balanced order, or use a self-balancing tree such as an AVL tree, which keeps the height O(log n) with rotations.
```

