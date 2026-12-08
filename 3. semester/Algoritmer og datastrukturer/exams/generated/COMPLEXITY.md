# Complexity (generated, do not edit)

| Topic | Snippet | Complexity |
|---|---|---|
| basics | Maximum of array (`array-max`) | O(n) time, O(1) extra space |
| basics | Minimum of array (`array-min`) | O(n) time, O(1) extra space |
| basics | Binary search (iterative) (`binary-search-iterative`) | O(log n) time, O(1) extra space |
| basics | Linear search (`linear-search`) | best O(1), avg O(n), worst O(n); extra space O(1) |
| basics | Swap two elements (`swap`) | O(1) time, O(1) extra space |
| linear | ADT operation costs: array vs linked list (note) (`adt-cost-table`) | see table; n = number of elements |
| linear | Deque (doubly linked list): push/pop at both ends (`deque-dll`) | pushFront, pushBack, popFront, popBack all O(1); space O(n) |
| linear | Doubly linked list: delete a given node (`dll-delete-node`) | O(1) given the node (a SLL needs O(n) to find the predecessor) |
| linear | Doubly linked list: insert after node (head and tail) (`dll-insert-after`) | O(1) given the node |
| linear | Amortised analysis of doubling (note) (`dynarray-amortised-analysis`) | n push_backs cost O(n) total => O(1) amortised per push |
| linear | Dynamic array: erase at index (`dynarray-erase-at`) | O(n) worst/avg (shift left), O(1) for the last element |
| linear | Dynamic array: insert at index (`dynarray-insert-at`) | O(n) worst/avg (shift n-index elements), O(1) at the end (amortised); best case insert at end |
| linear | Dynamic array: push_back with doubling (`dynarray-push-back`) | push_back amortised O(1), worst single call O(n) (resize); access by index O(1); space O(n) |
| linear | Queue (circular array): enqueue, dequeue (`queue-circular-array`) | enqueue O(1), dequeue O(1), peek O(1) (fixed capacity; O(1) amortised if it doubles); space O(capacity) |
| linear | Queue (linked list with tail): enqueue, dequeue (`queue-linked`) | enqueue O(1), dequeue O(1), peek O(1); space O(n) |
| linear | Singly linked list: deleteNodeAt(index) (`sll-delete-at-index`) | O(index) = O(n) worst (finding the predecessor), unlink itself O(1); index 0 is O(1) |
| linear | Singly linked list: delete first node with value (`sll-delete-by-value`) | O(n) worst/avg, O(1) best (value at head) |
| linear | Singly linked list: find value (linear search) (`sll-find`) | O(n) worst/avg, O(1) best (first node) |
| linear | Singly linked list: getNodeAt(index) (`sll-get-node-at`) | O(index) = O(n) worst, O(1) best (index 0) |
| linear | Singly linked list: insert after a given node (`sll-insert-after`) | O(1) given the node; O(n) if you first have to find it via index |
| linear | Singly linked list: node and list skeleton (`sll-node-struct`) | push_front O(1), push_back O(n) without tail / O(1) with tail, find O(n), getNodeAt O(n), insert after node O(1), delete after node O(1) |
| linear | Singly linked list: push_back without tail pointer (`sll-push-back`) | O(n) (walk to the last node) |
| linear | Singly linked list: push_back with tail pointer (`sll-push-back-tail`) | O(1) |
| linear | Singly linked list: push_front (insert at head) (`sll-push-front`) | O(1) |
| linear | Singly linked list: removeAll(target) in one pass (`sll-remove-all`) | O(n) time, O(1) extra space. Index-based version (getNodeAt + deleteNodeAt in a loop) is O(n^2). |
| linear | Singly linked list: reverse in place (`sll-reverse`) | O(n) time, O(1) extra space |
| linear | Singly linked list: count nodes by traversal (`sll-size-count`) | O(n); O(1) if size is stored as a member |
| linear | Stack (array): push, pop, peek (`stack-array`) | push O(1) amortised (O(1) if fixed capacity), pop O(1), peek O(1), isEmpty O(1); space O(n) |
| linear | Stack (linked list): push, pop, peek (`stack-linked`) | push O(1), pop O(1), peek O(1) worst case (no resize); space O(n) plus a pointer per element |
| linear | C++ STL: vector, list, stack, queue, deque usage (`std-linear-containers`) | vector: back push O(1) amort., insert/erase middle O(n); list: O(1) splice; deque: O(1) both ends; stack/queue: O(1) |
| hashing | Hash table, separate chaining: erase (`hash-chaining-erase`) | avg O(1 + n/m), worst O(n) |
| hashing | Hash table, separate chaining: find (`hash-chaining-find`) | avg O(1 + n/m), worst O(n) |
| hashing | Hash table, separate chaining: insert (`hash-chaining-insert`) | avg O(1 + n/m) = O(1) with load factor bounded; worst O(n) (all keys in one bucket) |
| hashing | Collision handling: chaining vs probing (note) (`hash-collision-comparison`) | see notes; load a = n/m |
| hashing | Hash function: division method (integers) (`hash-division`) | O(1) |
| hashing | Double hashing: probe sequence (`hash-double-hashing`) | expected O(1/(1-a)) probes; worst O(m); closest to uniform probing |
| hashing | Open addressing: erase with tombstones (DELETED) (`hash-linear-probing-erase`) | same as find: expected O(1/(1-a)), worst O(m) |
| hashing | Open addressing, linear probing: find (`hash-linear-probing-find`) | expected O(1/(1-a)) unsuccessful, O((1/a) ln(1/(1-a))) successful (uniform probing); worst O(m) |
| hashing | Open addressing, linear probing: insert (`hash-linear-probing-insert`) | expected O(1/(1-a)) probes for load a = n/m < 1; worst O(m); needs n < m |
| hashing | Quadratic probing: probe sequence (`hash-quadratic-probing`) | same as open addressing: expected O(1) at load < 0.5; worst O(m) |
| hashing | Load factor and rehash (resize hash table) (`hash-rehash-load-factor`) | rehash O(n + m) once, amortised O(1) per insert when m doubles |
| hashing | Hash function: string polynomial (Horner) (`hash-string-horner`) | O(length of string) |
| hashing | Set / Dictionary (Map) ADT: operations and costs (note) (`set-map-adt`) | hash table avg O(1) (worst O(n)); balanced BST O(log n); sorted array find O(log n) insert O(n); unsorted list O(n) |
| hashing | C++ STL: unordered_map, unordered_set, map, set usage (`std-unordered-map-set`) | unordered_*: avg O(1), worst O(n); map/set: O(log n) |
| recursion | Binary search (recursive) (`binary-search-recursive`) | O(log n) time, O(log n) stack space |
| recursion | Factorial (recursive) (`factorial`) | time O(n), space O(n) (stack); T(n) = T(n-1) + O(1) |
| recursion | Fibonacci (memoised) and iterative (`fibonacci-memo`) | time O(n), space O(n) memo (iterative: O(1) space) |
| recursion | Fibonacci (naive recursion) (`fibonacci-naive`) | time O(2^n) (really Theta(phi^n), phi ~ 1.618), space O(n) stack; T(n) = T(n-1) + T(n-2) + O(1) |
| recursion | GCD (Euclid's algorithm) (`gcd-euclid`) | O(log min(a, b)) steps; space O(log) recursive / O(1) iterative |
| recursion | Master theorem (note) (`master-theorem`) | T(n) = a*T(n/b) + Theta(n^d) |
| recursion | Generate all permutations (swap backtracking) (`permutations-backtracking`) | O(n * n!) time (n! leaves, copying/printing n each), O(n) stack |
| recursion | Power by repeated squaring (`power-fast`) | O(log n) multiplications; T(n) = T(n/2) + O(1); naive x*x*... is O(n) |
| recursion | Common recurrences and their solutions (note) (`recurrence-solving-notes`) | see table |
| recursion | Recursion template (base case + recursive case) (`recursion-template`) | time = (number of calls) * (work per call); stack space = recursion depth |
| recursion | Generate all subsets (include/exclude) (`subsets-backtracking`) | O(n * 2^n) time, O(n) stack |
| recursion | Sum of array (recursive: linear and divide and conquer) (`sum-array-recursive`) | linear version: time O(n), stack O(n); halving version: time O(n), stack O(log n); T(n) = 2T(n/2) + O(1) |
| recursion | Tail recursion vs iteration (`tail-recursion-vs-iteration`) | same time; recursive O(n) stack, loop O(1) (C++ may, not must, optimise tail calls) |
| recursion | Towers of Hanoi (`tower-of-hanoi`) | 2^n - 1 moves => O(2^n) time, O(n) stack; T(n) = 2T(n-1) + 1 |
| sorting | Bubble sort (with early exit) (`bubble-sort`) | best O(n) (already sorted, with swapped flag), avg O(n^2), worst O(n^2); space O(1); stable |
| sorting | Bucket sort (brief) (`bucket-sort`) | avg O(n + k) for uniformly distributed input, worst O(n^2) (all in one bucket, insertion sort inside); space O(n + k); stable if buckets are |
| sorting | Counting sort (stable) (`counting-sort`) | O(n + k) time, O(n + k) space for keys in 0..k; stable; beats n log n when k = O(n) |
| sorting | Heapsort (`heapsort`) | best/avg/worst O(n log n) (build O(n) + n extractions O(log n)); space O(1); not stable |
| sorting | Insertion sort (`insertion-sort`) | best O(n) (sorted), avg O(n^2), worst O(n^2) (reverse sorted); space O(1); stable; O(n + inversions) |
| sorting | Merge sort (`merge-sort`) | best/avg/worst O(n log n); extra space O(n); stable; T(n) = 2T(n/2) + O(n) |
| sorting | Merge (two sorted halves of an array) (`merge-two-sorted`) | O(n) time (n = hi - lo + 1), O(n) extra space |
| sorting | Partition (Lomuto, pivot = last element) (`partition-lomuto`) | O(n) time (n = hi - lo + 1), O(1) space |
| sorting | Pivot choice: median of three (and random) (`pivot-choices-median-of-three`) | O(1) extra per partition; makes sorted/reverse input O(n log n); worst case still O(n^2) in theory |
| sorting | Quickselect (k-th smallest) (`quickselect`) | avg O(n), worst O(n^2); space O(1) iterative; T(n) = T(n/2) + O(n) on average |
| sorting | Quicksort (`quicksort`) | best O(n log n), avg O(n log n), worst O(n^2) (sorted input with first/last pivot); extra space O(log n) average stack (O(n) worst); not stable |
| sorting | Quicksort with Hoare partition (`quicksort-hoare`) | same as quicksort: avg O(n log n), worst O(n^2); about 3x fewer swaps than Lomuto; not stable |
| sorting | Radix sort (LSD, base 10) (`radix-sort`) | O(d * (n + b)) for d digits in base b (b = 10); space O(n + b); stable; O(n) for fixed d |
| sorting | Selection sort (`selection-sort`) | best/avg/worst O(n^2) comparisons, exactly n-1 swaps O(n); space O(1); not stable |
| sorting | Shell sort (`shell-sort`) | gap n/2, n/4, ..., 1: worst O(n^2); better gap sequences (Knuth 3k+1) O(n^1.5), Sedgewick O(n^(4/3)); space O(1); not stable |
| sorting | Sorting algorithms: complexity, stability, in-place (note) (`sorting-comparison-table`) | see table |
| sorting | Comparison sort lower bound Omega(n log n) (note) (`sorting-lower-bound-note`) | any comparison sort needs Omega(n log n) comparisons worst case |
| sorting | C++ std::sort, stable_sort and comparators (`std-sort-comparator`) | std::sort O(n log n) (introsort, not stable); stable_sort O(n log n) with O(n) buffer; nth_element O(n) avg |
| heap | d-ary heap (note) (`d-ary-heap-note`) | height log_d n; insert/siftUp O(log_d n); extractMin/siftDown O(d * log_d n) |
| heap | Heap: build-heap (bottom-up heapify), O(n) (`heap-build-heap`) | O(n) (not O(n log n)); inserting n elements one by one is O(n log n) |
| heap | Why build-heap is O(n) (proof sketch, note) (`heap-build-proof`) | O(n) total |
| heap | Min-heap class (complete, C++) (`heap-class-min`) | push O(log n), top O(1), pop O(log n), build from vector O(n), size/empty O(1); space O(n) |
| heap | Heap: decrease-key / change-key (note) (`heap-decrease-key`) | O(log n) given the index (sift-up for decrease in a min-heap, sift-down for increase); finding the item by value is O(n) unless you keep a position map |
| heap | Heap: extract-min (pop), extract-max for max-heap (`heap-extract-min`) | O(log n) worst, avg also ~O(log n) (the last element is usually large and sinks to the bottom) |
| heap | Binary heap in an array: index formulas (`heap-index-formulas`) | height floor(log2 n); parent/left/right O(1) |
| heap | Heap: insert (push) (`heap-insert`) | O(log n) worst, O(1) average for random input; amortised with dynamic array |
| heap | Heap: peek (find-min / find-max) (`heap-peek`) | O(1) |
| heap | Heap: sift-down (heapify), min-heap (`heap-sift-down`) | O(log n) worst (O(height of node)), O(1) best; iterative O(1) space |
| heap | Heap: sift-up (bubble up), min-heap (`heap-sift-up`) | O(log n) worst, O(1) best (already in place) |
| heap | k largest elements using a heap (`heap-top-k`) | O(n log k) time, O(k) space; vs sorting O(n log n) |
| heap | Heap vs sorted array vs unsorted array (note) (`heap-vs-array-costs`) | see table |
| heap | Priority queue ADT (operations and costs, note) (`priority-queue-adt`) | binary heap: insert O(log n), min O(1), extractMin O(log n), decreaseKey O(log n), build O(n) |
| heap | C++ std::priority_queue (max-heap, min-heap, comparator) (`std-priority-queue`) | push O(log n), top O(1), pop O(log n), construct from range O(n) |
| trees | AVL tree: height, balance factor, when to rotate (`avl-balance-factor`) | height always O(log n) (<= 1.44 log2 n); find/insert/delete O(log n) |
| trees | AVL delete (notes + code) (`avl-delete`) | O(log n); may need up to O(log n) rotations (one per level) |
| trees | AVL insert with rebalancing (`avl-insert`) | O(log n) worst case; at most one single/double rotation per insert |
| trees | AVL rotations: single (LL, RR) and double (LR, RL) (`avl-rotations`) | each rotation O(1) |
| trees | Build a BST from a sequence (worked example, order decides shape) (`bst-build-order`) | balanced: height ~ log2 n; sorted input: height n - 1, ops O(n); n inserts: avg O(n log n), worst O(n^2) |
| trees | BST delete (leaf, one child, two children) (`bst-delete`) | avg O(log n), worst O(n) (findMin + recursive delete: still one root-to-leaf path); space O(h) recursion |
| trees | BST search / contains (`bst-find`) | avg O(log n), worst O(h) = O(n) for degenerate tree; best O(1); space O(1) iterative |
| trees | Tree height (edges) and depth (`bst-height`) | time O(n) (visits every node); space O(h) |
| trees | BST insert (`bst-insert`) | avg O(log n) (random order), worst O(n) (sorted input -> degenerate); best O(1) into empty tree |
| trees | Check whether a binary tree is a BST (`bst-is-valid`) | time O(n); space O(h) |
| trees | BST findMin / findMax (`bst-min-max`) | O(h): avg O(log n), worst O(n); space O(1) |
| trees | BST inorder successor / predecessor (no parent pointers) (`bst-successor`) | O(h): avg O(log n), worst O(n); space O(1) |
| trees | Left-child right-sibling representation (n-ary tree as binary tree) (`left-child-right-sibling`) | space O(n); visit all children of v: O(deg(v)); traversal O(n) |
| trees | Count nodes / leaves / sum in a tree (`tree-count-nodes`) | time O(n); space O(h) |
| trees | Rebuild a binary tree from preorder + inorder (`tree-from-preorder-inorder`) | O(n) with a hash map key->inorder index (O(n^2) with linear search); space O(n) |
| trees | Level-order traversal (BFS on a tree) (`tree-level-order`) | time O(n); extra space O(w), w = max width (up to O(n)) |
| trees | Binary tree node struct (`tree-node-struct`) | space O(n) for n nodes |
| trees | Tree terminology (height, depth, full/complete/perfect/balanced) (`tree-terminology`) | perfect tree: n = 2^(h+1) - 1 nodes; min height of n nodes = floor(log2 n); max height = n - 1 |
| trees | Inorder and preorder traversal with explicit stack (`tree-traversals-iterative`) | time O(n); extra space O(h) |
| trees | Tree traversals: preorder, inorder, postorder (recursive) (`tree-traversals-recursive`) | time O(n); extra space O(h) call stack (O(n) worst case for degenerate tree) |
| graphs | A* search (open/closed set, f = g + h) (`astar`) | worst O(E log V) like Dijkstra (exponential in depth with a bad heuristic: O(b^d)); with a good heuristic far fewer vertices expanded; space O(V) |
| graphs | A* on a grid: neighbours (4/8) and heuristics (Manhattan, Euclid, Chebyshev) (`astar-grid-heuristics`) | heuristic O(1); grid with R x C cells: V = RC, E <= 8V |
| graphs | Bellman-Ford (negative weights, negative cycle detection) (`bellman-ford`) | O(V * E); space O(V) |
| graphs | Breadth-first search (distance + parent) (`bfs`) | O(V + E) with adjacency list (O(V^2) with matrix); space O(V) |
| graphs | Bidirectional BFS (re-exam 2026, level by level) (`bidirectional-bfs`) | O(b^(d/2)) vertices discovered vs O(b^d) for plain BFS; worst case still O(V + E) |
| graphs | Connected components (undirected graph) (`connected-components`) | O(V + E) |
| graphs | Cycle detection in a directed graph (recursion stack / colours) (`cycle-directed`) | O(V + E) with adjacency list (O(V^2) with matrix as in exam 2024) |
| graphs | Cycle detection in an undirected graph (`cycle-undirected`) | O(V + E) (a graph with >= V edges in one component must have a cycle) |
| graphs | Depth-first search (iterative, explicit stack) (`dfs-iterative`) | O(V + E); space O(V + E) worst case (vertices can be pushed several times) |
| graphs | Depth-first search (recursive) (`dfs-recursive`) | O(V + E) with adjacency list; space O(V) (recursion depth up to V) |
| graphs | Dijkstra's algorithm (priority queue) (`dijkstra`) | O((V + E) log V) with binary heap; O(V^2) with array; O(E + V log V) with Fibonacci heap; space O(V) |
| graphs | Dijkstra O(V^2) (no heap, adjacency matrix) (`dijkstra-array`) | O(V^2); space O(V) |
| graphs | Floyd-Warshall (all-pairs shortest paths) (`floyd-warshall`) | time O(V^3); space O(V^2) |
| graphs | Which graph algorithm? BFS vs Dijkstra vs A* (and graph modelling checklist) (`graph-algorithm-choice`) | BFS O(V+E); Dijkstra O((V+E) log V); A* <= Dijkstra; Bellman-Ford O(VE); Floyd-Warshall O(V^3) |
| graphs | Graph representations: adjacency list vs matrix vs edge list (`graph-representations`) | list: space O(V+E), edge test O(deg), iterate neighbours O(deg). matrix: space O(V^2), edge test O(1), iterate neighbours O(V). edge list: space O(E), edge test O(E) |
| graphs | Shortest path on a grid with BFS (`grid-bfs`) | O(R * C) time and space |
| graphs | Visit several goals: nearest-goal greedy with Dijkstra (exam 2026 Q4d) (`multi-goal-dijkstra`) | g Dijkstra runs: O(g (V + E) log V); result not optimal (NP-hard problem, nearest neighbour is a heuristic) |
| graphs | Reconstruct path from prev[] array (`path-reconstruction`) | O(length of path) <= O(V) |
| graphs | Topological sort (DFS, reverse postorder) (`topological-sort-dfs`) | O(V + E) |
| graphs | Topological sort (Kahn, in-degree queue) (`topological-sort-kahn`) | O(V + E) |
| mst | Kruskal's algorithm (sort edges + union-find) (`kruskal`) | O(E log E) = O(E log V) (sorting dominates); union-find ~O(E alpha(V)); space O(V + E) |
| mst | MST properties: cut, cycle, uniqueness, counting (`mst-properties`) | spanning tree has exactly V - 1 edges; adding any edge to a tree creates exactly one cycle |
| mst | How to run Prim / Kruskal by hand (exam procedure) (`mst-worked-prim`) | n/a (hand simulation) |
| mst | Prim's algorithm O(V^2) (key[] array, adjacency matrix) (`prim-array`) | O(V^2); space O(V) (+ matrix O(V^2)); best for dense graphs |
| mst | Degree-constrained Prim (max degree k) - exam 2026 Q3b (`prim-degree-constrained`) | O(E log V) like Prim; heuristic, not optimal (the exact problem is NP-hard for k >= 2, k = 2 is Hamiltonian path) |
| mst | Prim's algorithm (priority queue) (`prim-pq`) | O(E log V) with binary heap (lazy: O(E log E) = O(E log V)); space O(V + E) |
| mst | Union-find / disjoint sets (path compression + union by rank) (`union-find`) | find/union amortised O(alpha(n)) ~ O(1) with both optimisations (inverse Ackermann); only compression or only rank: O(log n); naive: O(n); space O(n) |
| design | Activity selection / interval scheduling (greedy) (`activity-selection`) | O(n log n) for the sort + O(n) scan; space O(n) |
| design | Approximation / heuristic: nearest-neighbour TSP (`approx-tsp-nearest-neighbour`) | O(n^2) time; tour up to O(log n) times optimal (no constant bound); MST-doubling gives 2-approximation for METRIC TSP; exact TSP is NP-hard (O(n!) or O(2^n n^2) DP) |
| design | Backtracking template (choose, explore, un-choose) (`backtracking-template`) | worst case exponential in the number of decisions (e.g. O(2^n) subsets, O(n!) permutations); pruning cuts it in practice |
| design | Branch and bound (notes) (`branch-and-bound`) | worst case still exponential; quality depends on the bound |
| design | Brute force: enumerate all subsets / permutations (`brute-force-subsets`) | subsets: O(2^n * n); permutations: O(n! * n) |
| design | Coin change: minimum number of coins (dynamic programming) (`coin-change-dp`) | O(amount * k) time, O(amount) space (k = number of denominations) |
| design | Coin change: greedy and its pitfall (`coin-change-greedy`) | O(k) after coins sorted descending (k = number of denominations); O(amount / smallest coin) steps |
| design | Count inversions (merge sort) + closest pair idea (`count-inversions`) | inversions O(n log n) time, O(n) space (brute force O(n^2)); closest pair O(n log n) |
| design | Algorithm design techniques: when to use which (`design-techniques-overview`) | see individual techniques |
| design | Divide and conquer template (`divide-and-conquer-template`) | T(n) = a T(n/b) + f(n): see master theorem. merge sort: O(n log n); binary search: O(log n) |
| design | Dynamic programming: top-down (memoisation) template (`dp-memoization-template`) | time = (#distinct states) x (work per state); space = #states (+ recursion depth) |
| design | Dynamic programming: bottom-up (tabulation) template + Fibonacci (`dp-tabulation-template`) | Fibonacci: naive recursion O(2^n), memo/table O(n) time, O(n) space, rolling variables O(1) space |
| design | Edit distance (Levenshtein) (`edit-distance`) | O(m * n) time and space (O(n) space with two rows) |
| design | Fractional knapsack (greedy by value/weight) (`fractional-knapsack`) | O(n log n) time (sort), O(n) space |
| design | Greedy algorithm template (and when it is correct) (`greedy-template`) | usually dominated by the sort: O(n log n) |
| design | Huffman coding (greedy, priority queue) (`huffman`) | O(n log n) for n distinct symbols; space O(n) |
| design | 0/1 knapsack (dynamic programming) (`knapsack-01`) | O(n * W) time, O(W) space (1-D) - pseudo-polynomial; the problem is NP-hard |
| design | Longest common subsequence (LCS) (`lcs`) | O(m * n) time and space (O(min(m,n)) space if only the length is needed) |
| design | Longest increasing subsequence (LIS) (`lis`) | DP: O(n^2) time, O(n) space; binary-search (tails) version: O(n log n) |
| design | Maximum subarray (divide and conquer, plus Kadane) (`max-subarray-dc`) | divide and conquer: T(n) = 2T(n/2) + O(n) = O(n log n); Kadane O(n) time, O(1) space; brute force O(n^2) |
| design | N-queens (backtracking) (`n-queens`) | worst case O(n!) (far fewer nodes in practice thanks to pruning); space O(n) |
| design | P, NP, NP-complete, NP-hard in a few lines (`p-np-notes`) | P: polynomial time; NP: verifiable in polynomial time; NP-hard: at least as hard as everything in NP |
| design | Subset sum (backtracking, non-negative numbers) (`subset-sum-backtracking`) | O(2^n) time, O(n) recursion depth; DP alternative O(n * target) pseudo-polynomial; NP-complete |
| strings | KMP prefix function (failure function, pi array, exam style with -1) (`kmp-prefix`) | O(m) time, O(m) space (m = pattern length); amortised: k only decreases as often as it increased |
| strings | KMP string search (`kmp-search`) | O(n + m) time (preprocessing O(m) + scan O(n)), O(m) extra space; naive worst O(n * m) |
| strings | Naive (brute force) string search (`naive-string-search`) | worst O((n - m + 1) * m) = O(n m) (e.g. T = aaaa...a, P = aaab); best O(n) / O(m) if first char mismatches or match at front; space O(1) |
| strings | Rabin-Karp (rolling hash string search) (`rabin-karp`) | expected O(n + m); worst O(n * m) (many hash collisions / spurious hits); space O(1) |
| complexity | Amortised analysis (dynamic array push_back) (`amortised-analysis`) | push_back: worst O(n) (one resize), amortised O(1); n pushes total O(n) |
| complexity | Big-O cheat sheet (massive table: growth ranking, code shapes, data structures, sorting, graphs, trees, DP) (`big-o-cheat-sheet`) | - |
| complexity | Big-O, Omega, Theta definitions (`big-o-definitions`) | n/a |
| complexity | Common growth rates, ordered (`growth-rates`) | 1 < log n < sqrt n < n < n log n < n^2 < n^3 < 2^n < n! < n^n |
| complexity | How to write a complexity answer (`how-to-answer-complexity`) | n/a |
| complexity | Loop analysis patterns (how to count iterations) (`loop-analysis-patterns`) | see patterns |
| complexity | Recurrence cheat sheet and Master theorem (`recurrence-master-theorem`) | T(n) = a T(n/b) + Theta(n^d): d < log_b a -> n^(log_b a); d = log_b a -> n^d log n; d > log_b a -> n^d |
| complexity | Space complexity notes (`space-complexity-notes`) | see notes |
| complexity | Worked analysis: funcA / funcB / funcC (exam 2025) and cocktail sort (exam 2024) (`worked-analysis-2025-funcs`) | funcA O(n); funcB Theta(n^2); funcC O(n^2) worst (all even), O(n) best (all odd); cocktail sort O(n^2) worst, O(n) best |
| complexity | Worked analysis: removeAll on linked list (exam 2026 Q1) and re-exam duplicates (`worked-analysis-2026-removeall`) | removeAll_A O(n^2); removeAll_B O(n); last element singly (head only) O(n) vs doubly with tail O(1); containsDuplicates_V1 O(n^3), V2 O(n^2) |
| checklist | Checklist: A* search (`check-a-star`) | - |
| checklist | Checklist: ADT: list, set, map (`check-adt-list-set-map`) | - |
| checklist | Checklist: ADT vs implementation (`check-adt-vs-implementation`) | - |
| checklist | Checklist: Modify / optimise an algorithm (`check-algorithm-modification`) | - |
| checklist | Checklist: Amortised analysis (`check-amortised`) | - |
| checklist | Checklist: Array and dynamic array (`check-array-dynamic-array`) | - |
| checklist | Checklist: AVL tree (`check-avl-tree`) | - |
| checklist | Checklist: Backtracking (`check-backtracking`) | - |
| checklist | Checklist: Bellman-Ford and Floyd-Warshall (`check-bellman-ford-floyd`) | - |
| checklist | Checklist: Breadth-first search (BFS) (`check-bfs`) | - |
| checklist | Checklist: Big-O / asymptotic notation (`check-big-o`) | - |
| checklist | Checklist: Binary search tree (`check-binary-search-tree`) | - |
| checklist | Checklist: Brute force, approximation, heuristics (`check-brute-force-and-heuristics`) | - |
| checklist | Checklist: BST delete (`check-bst-delete`) | - |
| checklist | Checklist: Compare data structures (`check-compare-structures`) | - |
| checklist | Checklist: Complexity answer (`check-complexity-answer`) | - |
| checklist | Checklist: Correctness argument (`check-correctness-argument`) | - |
| checklist | Checklist: Cycle detection in a graph (`check-cycle-detection`) | - |
| checklist | Checklist: Depth-first search (DFS) (`check-dfs`) | - |
| checklist | Checklist: Dijkstra's algorithm (`check-dijkstra`) | - |
| checklist | Checklist: Divide and conquer (`check-divide-and-conquer`) | - |
| checklist | Checklist: Drawing and presenting a graph answer (`check-draw-graph-answer`) | - |
| checklist | Checklist: Draw a tree step by step (`check-draw-tree-step-by-step`) | - |
| checklist | Checklist: Drawing answer (`check-drawing-answer`) | - |
| checklist | Checklist: Dynamic programming (`check-dynamic-programming`) | - |
| checklist | Checklist: Exam strategy (1 hour) (`check-exam-strategy`) | - |
| checklist | Checklist: Explain an algorithm (`check-explain-algorithm`) | - |
| checklist | Checklist: Which graph algorithm? (decide and justify) (`check-graph-algorithm-choice`) | - |
| checklist | Checklist: Graph basics and definitions (`check-graph-general`) | - |
| checklist | Checklist: Modelling a problem as a graph (`check-graph-modelling`) | - |
| checklist | Checklist: Graph representation (`check-graph-representation`) | - |
| checklist | Checklist: Traversal applications (components, cycles, topological sort, bipartite) (`check-graph-traversal-applications`) | - |
| checklist | Checklist: Greedy algorithms (`check-greedy`) | - |
| checklist | Checklist: Hash collisions (`check-hash-collisions`) | - |
| checklist | Checklist: Hash table (`check-hash-table`) | - |
| checklist | Checklist: Binary heap (`check-heap`) | - |
| checklist | Checklist: Heapsort (`check-heapsort`) | - |
| checklist | Checklist: Kruskal's algorithm (`check-kruskal`) | - |
| checklist | Checklist: Counting, radix and bucket sort (`check-linear-time-sorts`) | - |
| checklist | Checklist: Linked list (`check-linked-list`) | - |
| checklist | Checklist: Mergesort (`check-mergesort`) | - |
| checklist | Checklist: Minimum spanning tree (MST) basics (`check-mst-general`) | - |
| checklist | Checklist: NP and hardness (brief) (`check-np-and-hardness`) | - |
| checklist | Checklist: Pathfinding on a grid / map (robots) (`check-pathfinding-grid`) | - |
| checklist | Checklist: Prim's algorithm (`check-prim`) | - |
| checklist | Checklist: Priority queue (`check-priority-queue`) | - |
| checklist | Checklist: Pseudocode answer (`check-pseudocode-answer`) | - |
| checklist | Checklist: Quicksort (`check-quicksort`) | - |
| checklist | Checklist: Recurrences / master theorem (`check-recurrences`) | - |
| checklist | Checklist: Recursion (`check-recursion`) | - |
| checklist | Checklist: Set and dictionary (`check-set-dictionary`) | - |
| checklist | Checklist: Shortest paths (problem and algorithm choice) (`check-shortest-path-general`) | - |
| checklist | Checklist: Simple sorts (`check-simple-sorts`) | - |
| checklist | Checklist: Sorting in general (`check-sorting-general`) | - |
| checklist | Checklist: Stack, queue and deque (`check-stack-queue-deque`) | - |
| checklist | Checklist: String searching (`check-string-search`) | - |
| checklist | Checklist: Topological sort (`check-topological-sort`) | - |
| checklist | Checklist: Tree terminology (`check-tree-terminology`) | - |
| checklist | Checklist: Tree traversals (`check-tree-traversals`) | - |
| checklist | Checklist: Union-find (disjoint set) (`check-union-find`) | - |
