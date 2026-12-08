# Cheat sheet (generated, do not edit)

## basics

### Swap two elements (`swap`)

Aliases: swap, exchange, byt, ombyt, bytte, swap elements, swap array elements

Complexity: O(1) time, O(1) extra space

Notes: Needs a temporary variable. Used by sorting and heap code.

```text
function swap(A, i, j):
    tmp = A[i]
    A[i] = A[j]
    A[j] = tmp
```

### Linear search (`linear-search`)

Aliases: sequential search, linear find, lineaer soegning, lineær søgning, sekventiel søgning, find element

Complexity: best O(1), avg O(n), worst O(n); extra space O(1)

Notes: Works on unsorted data. Returns index or -1 when not found.

```text
function linearSearch(A, n, x):
    for i = 0 to n - 1:
        if A[i] == x:
            return i
    return -1
```

### Binary search (iterative) (`binary-search-iterative`)

Aliases: binary search, binær søgning, binaer soegning, halveringssøgning, bisection, binary search loop, binær søgning iterativ

Complexity: O(log n) time, O(1) extra space

Notes: Array must be sorted. Use lo + (hi - lo) / 2 to avoid overflow. Returns index or -1.

```text
function binarySearch(A, n, x):
    lo = 0
    hi = n - 1
    while lo <= hi:
        mid = lo + (hi - lo) / 2
        if A[mid] == x:
            return mid
        else if A[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

### Minimum of array (`array-min`)

Aliases: min of array, find min, smallest element, minimum, mindste element, find mindste, findmin

Complexity: O(n) time, O(1) extra space

Notes: Array must be non-empty. Returns the index of the smallest element.

```text
function findMin(A, n):
    m = 0
    for i = 1 to n - 1:
        if A[i] < A[m]:
            m = i
    return m
```

### Maximum of array (`array-max`)

Aliases: max of array, find max, largest element, maximum, største element, find største, findmax

Complexity: O(n) time, O(1) extra space

Notes: Array must be non-empty. Returns the index of the largest element.

```text
function findMax(A, n):
    m = 0
    for i = 1 to n - 1:
        if A[i] > A[m]:
            m = i
    return m
```

## linear

### Dynamic array: push_back with doubling (`dynarray-push-back`)

Aliases: dynamic array, dynamisk array, array list, arraylist, vector push_back, resizable array, append, grow array, fordobling

Complexity: push_back amortised O(1), worst single call O(n) (resize); access by index O(1); space O(n)

Notes: Double capacity when size == capacity (start at 1 if 0). Doubling gives total n pushes = O(n) work, so O(1) amortised. Growing by a constant +k would be O(n) amortised.

```text
function push_back(x):
    if size == capacity:
        newCap = 2 * capacity       # use 1 if capacity == 0
        B = new array of size newCap
        for i = 0 to size - 1:
            B[i] = data[i]
        data = B
        capacity = newCap
    data[size] = x
    size = size + 1
```

### Dynamic array: insert at index (`dynarray-insert-at`)

Aliases: array insert, insert at position, indsaet i array, indsaet paa indeks, shift right, vector insert

Complexity: O(n) worst/avg (shift n-index elements), O(1) at the end (amortised); best case insert at end

Notes: Valid index is 0..size (size = append). Shift from the back to avoid overwriting. Grow first if full (needs: dynarray-push-back resize).

```text
function insertAt(index, x):
    if index < 0 or index > size:
        error "index out of range"
    if size == capacity:
        grow()                       # double capacity
    for i = size down to index + 1:
        data[i] = data[i - 1]
    data[index] = x
    size = size + 1
```

### Dynamic array: erase at index (`dynarray-erase-at`)

Aliases: array delete, remove at index, slet fra array, fjern element, shift left, vector erase

Complexity: O(n) worst/avg (shift left), O(1) for the last element

Notes: Valid index 0..size-1. Shift from the front. Optionally shrink when size < capacity/4 (not capacity/2, avoids thrashing).

```text
function eraseAt(index):
    if index < 0 or index >= size:
        error "index out of range"
    for i = index to size - 2:
        data[i] = data[i + 1]
    size = size - 1
```

### Amortised analysis of doubling (note) (`dynarray-amortised-analysis`)

Aliases: amortized, amortiseret, amortiseret analyse, doubling argument, aggregate method, resize cost, geometric sum

Complexity: n push_backs cost O(n) total => O(1) amortised per push

Notes: Aggregate: resizes copy 1+2+4+...+n/2 < n elements, plus n plain writes => < 3n. Banker: charge 3 per push (1 write, 2 saved for copying itself and one older element).

```text
# n pushes, capacity doubles at sizes 1, 2, 4, ..., 2^k (2^k < n)
# copy cost  = 1 + 2 + 4 + ... + 2^k < 2n
# write cost = n
# total      < 3n  =>  amortised O(1) per push_back
# growing by constant c instead: copies c + 2c + ... ~ n^2/(2c)  =>  O(n) amortised (bad)
```

### Singly linked list: node and list skeleton (`sll-node-struct`)

Aliases: linked list, hægtet liste, enkelthaegtet liste, singly linked list, node struct, list node, head pointer, SLL

Complexity: push_front O(1), push_back O(n) without tail / O(1) with tail, find O(n), getNodeAt O(n), insert after node O(1), delete after node O(1)

Notes: size is kept as a member so size() is O(1). head == nullptr means empty. The following snippets assume these members.

```text
class Node:
    value
    next = null

class LinkedList:
    head = null
    tail = null        # optional
    size = 0
```

### Singly linked list: push_front (insert at head) (`sll-push-front`)

Aliases: insert at head, prepend, add first, indsaet forrest, tilfoej foerst, addFirst, insert front

Complexity: O(1)

Notes: Works for empty list. With a tail pointer: if the list was empty, tail = new node too.

```text
function push_front(x):
    n = new Node(x)
    n.next = head
    head = n
    if tail == null:
        tail = n
    size = size + 1
```

### Singly linked list: push_back without tail pointer (`sll-push-back`)

Aliases: append, insert at end, add last, addLast, tilfoej bagerst, indsaet bagerst, insert back no tail

Complexity: O(n) (walk to the last node)

Notes: Special case: empty list. Stop at cur.next == null, not cur == null, otherwise you lose the last node.

```text
function push_back(x):
    n = new Node(x)
    if head == null:
        head = n
    else:
        cur = head
        while cur.next != null:
            cur = cur.next
        cur.next = n
    size = size + 1
```

### Singly linked list: push_back with tail pointer (`sll-push-back-tail`)

Aliases: append with tail, enqueue linked, add last O(1), tail insert, tilfoej bagerst med hale, tail pointer

Complexity: O(1)

Notes: Empty list: head and tail both become the new node. Deleting the last node needs tail updated (SLL cannot step back, O(n)).

```text
function push_back(x):
    n = new Node(x)
    if tail == null:
        head = n
        tail = n
    else:
        tail.next = n
        tail = n
    size = size + 1
```

### Singly linked list: getNodeAt(index) (`sll-get-node-at`)

Aliases: get node at index, get i-th node, access by index linked list, indeksadgang, nth node, get(index), traverse to index

Complexity: O(index) = O(n) worst, O(1) best (index 0)

Notes: Returns null if index >= size (or negative). This is the exam helper; indexing a linked list is why index-based loops become O(n^2).

```text
function getNodeAt(index):
    current = head
    count = 0
    while current != null and count < index:
        current = current.next
        count = count + 1
    return current
```

### Singly linked list: count nodes by traversal (`sll-size-count`)

Aliases: length, size, laengde, antal elementer, count nodes, list length

Complexity: O(n); O(1) if size is stored as a member

Notes: Use only if there is no size member. Also the template for any full traversal (sum, max, print).

```text
function countNodes():
    count = 0
    cur = head
    while cur != null:
        count = count + 1
        cur = cur.next
    return count
```

### Singly linked list: find value (linear search) (`sll-find`)

Aliases: search, contains, lookup, soeg, find element, linear search linked list, indeholder

Complexity: O(n) worst/avg, O(1) best (first node)

Notes: Returns the node (or null). Return index instead by counting alongside.

```text
function find(x):
    cur = head
    while cur != null:
        if cur.value == x:
            return cur
        cur = cur.next
    return null
```

### Singly linked list: insert after a given node (`sll-insert-after`)

Aliases: insert after node, insertAfter, indsaet efter knude, splice in, insert in middle, insert at position

Complexity: O(1) given the node; O(n) if you first have to find it via index

Notes: Order matters: set n.next BEFORE p.next = n. Insert at index i: p = getNodeAt(i-1) (i == 0 is push_front). If p was tail, update tail.

```text
function insertAfter(p, x):
    n = new Node(x)
    n.next = p.next
    p.next = n
    if tail == p:
        tail = n
    size = size + 1
```

### Singly linked list: deleteNodeAt(index) (`sll-delete-at-index`)

Aliases: delete at index, remove at index, slet knude, fjern paa indeks, deleteNodeAt, erase index, delete node

Complexity: O(index) = O(n) worst (finding the predecessor), unlink itself O(1); index 0 is O(1)

Notes: Exam style: index 0 is special (head). Guard previous != null and previous.next != null. Only decrement size if a node was really removed (the exam version does not guard).

```text
function deleteNodeAt(index):
    if index == 0:
        if head != null:
            head = head.next
            size = size - 1
    else:
        previous = getNodeAt(index - 1)
        if previous != null and previous.next != null:
            previous.next = previous.next.next
            size = size - 1
```

### Singly linked list: delete first node with value (`sll-delete-by-value`)

Aliases: remove value, delete by value, remove first occurrence, slet vaerdi, fjern foerste forekomst, erase value, remove element

Complexity: O(n) worst/avg, O(1) best (value at head)

Notes: Keep a pointer to the node BEFORE the candidate (look at cur.next). Head is a special case. Update tail if the last node is removed.

```text
function deleteValue(x):
    if head == null:
        return false
    if head.value == x:
        head = head.next
        if head == null:
            tail = null
        size = size - 1
        return true
    cur = head
    while cur.next != null and cur.next.value != x:
        cur = cur.next
    if cur.next == null:
        return false
    if cur.next == tail:
        tail = cur
    cur.next = cur.next.next
    size = size - 1
    return true
```

### Singly linked list: removeAll(target) in one pass (`sll-remove-all`)

Aliases: remove all, delete all occurrences, fjern alle, slet alle forekomster, removeAll, pointer based approach, filter list

Complexity: O(n) time, O(1) extra space. Index-based version (getNodeAt + deleteNodeAt in a loop) is O(n^2).

Notes: Exam 2026 spring Q1. First strip matching heads, then look one node ahead (cur.next) so cur only advances when nothing was deleted (consecutive matches!). Update tail if last removed.

```text
function removeAll(target):
    while head != null and head.value == target:
        head = head.next
        size = size - 1
    if head == null:
        tail = null
        return
    cur = head
    while cur.next != null:
        if cur.next.value == target:
            cur.next = cur.next.next
            size = size - 1
        else:
            cur = cur.next
    tail = cur
```

### Singly linked list: reverse in place (`sll-reverse`)

Aliases: reverse list, reverse linked list, vend liste, omvendt liste, invert list, reverse pointers

Complexity: O(n) time, O(1) extra space

Notes: Save next BEFORE overwriting cur.next. Afterwards head = prev (old tail); new tail is the old head. Empty/single list works unchanged.

```text
function reverse():
    prev = null
    cur = head
    tail = head
    while cur != null:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    head = prev
```

### Doubly linked list: insert after node (head and tail) (`dll-insert-after`)

Aliases: doubly linked list, dobbelthaegtet liste, DLL, insert doubly, prev next pointers, indsaet efter, double linked list

Complexity: O(1) given the node

Notes: Four pointers change: n.prev, n.next, p.next.prev (or tail), p.next. Node has prev and next. p == null means insert at front (handle separately).

```text
function insertAfter(p, x):
    n = new Node(x)
    n.prev = p
    n.next = p.next
    if p.next != null:
        p.next.prev = n
    else:
        tail = n
    p.next = n
    size = size + 1
```

### Doubly linked list: delete a given node (`dll-delete-node`)

Aliases: delete doubly, unlink node, remove node dll, slet knude dobbelthaegtet, erase node, unlink

Complexity: O(1) given the node (a SLL needs O(n) to find the predecessor)

Notes: Handle the node being head and/or tail. This is the main advantage of DLL.

```text
function deleteNode(p):
    if p.prev != null:
        p.prev.next = p.next
    else:
        head = p.next
    if p.next != null:
        p.next.prev = p.prev
    else:
        tail = p.prev
    delete p
    size = size - 1
```

### Stack (array): push, pop, peek (`stack-array`)

Aliases: stak, stack, LIFO, last in first out, array stack, push pop top, stack array

Complexity: push O(1) amortised (O(1) if fixed capacity), pop O(1), peek O(1), isEmpty O(1); space O(n)

Notes: Top is at index size-1. pop on empty = error/underflow. Grow like a dynamic array if there is no fixed capacity.

```text
function push(x):
    if size == capacity:
        grow()
    A[size] = x
    size = size + 1

function pop():
    if size == 0:
        error "stack empty"
    size = size - 1
    return A[size]

function peek():
    if size == 0:
        error "stack empty"
    return A[size - 1]
```

### Stack (linked list): push, pop, peek (`stack-linked`)

Aliases: stak hægtet, linked stack, stack linked list, LIFO linked, push front pop front

Complexity: push O(1), pop O(1), peek O(1) worst case (no resize); space O(n) plus a pointer per element

Notes: Top = head: push is push_front, pop removes head. No amortisation needed, unlike the array version.

```text
function push(x):
    n = new Node(x)
    n.next = head
    head = n
    size = size + 1

function pop():
    if head == null:
        error "stack empty"
    x = head.value
    head = head.next
    size = size - 1
    return x

function peek():
    if head == null:
        error "stack empty"
    return head.value
```

### Queue (circular array): enqueue, dequeue (`queue-circular-array`)

Aliases: kø, queue, FIFO, first in first out, ring buffer, circular buffer, cirkulaer kø, array queue

Complexity: enqueue O(1), dequeue O(1), peek O(1) (fixed capacity; O(1) amortised if it doubles); space O(capacity)

Notes: Keep front index and size (distinguishes full from empty). Back slot = (front + size) % cap. Growing a circular array must copy in logical order starting at front.

```text
function enqueue(x):
    if size == capacity:
        error "queue full"          # or grow, copying A[(front+i) % cap]
    A[(front + size) % capacity] = x
    size = size + 1

function dequeue():
    if size == 0:
        error "queue empty"
    x = A[front]
    front = (front + 1) % capacity
    size = size - 1
    return x
```

### Queue (linked list with tail): enqueue, dequeue (`queue-linked`)

Aliases: kø hægtet, linked queue, queue linked list, FIFO linked, enqueue dequeue

Complexity: enqueue O(1), dequeue O(1), peek O(1); space O(n)

Notes: Enqueue at tail, dequeue at head (the opposite is O(n) in a SLL). When the last node is dequeued set tail = null too.

```text
function enqueue(x):
    n = new Node(x)
    if tail == null:
        head = n
    else:
        tail.next = n
    tail = n
    size = size + 1

function dequeue():
    if head == null:
        error "queue empty"
    x = head.value
    head = head.next
    if head == null:
        tail = null
    size = size - 1
    return x
```

### Deque (doubly linked list): push/pop at both ends (`deque-dll`)

Aliases: deque, double ended queue, dobbeltendet kø, dequeue both ends, push_front pop_back, addFirst addLast removeFirst removeLast

Complexity: pushFront, pushBack, popFront, popBack all O(1); space O(n)

Notes: Needs a DLL with head AND tail (SLL cannot pop_back in O(1)). Circular array also works, all four ops O(1) amortised. Empty-after-pop: both pointers null.

```text
function pushFront(x):
    n = new Node(x)
    n.next = head
    if head != null:
        head.prev = n
    else:
        tail = n
    head = n

function pushBack(x):
    n = new Node(x)
    n.prev = tail
    if tail != null:
        tail.next = n
    else:
        head = n
    tail = n

function popFront():
    if head == null: error "empty"
    x = head.value
    head = head.next
    if head != null: head.prev = null
    else: tail = null
    return x

function popBack():
    if tail == null: error "empty"
    x = tail.value
    tail = tail.prev
    if tail != null: tail.next = null
    else: head = null
    return x
```

### ADT operation costs: array vs linked list (note) (`adt-cost-table`)

Aliases: adt, abstract data type, abstrakt datatype, list stack queue deque set map, operation cost table, array vs linked list, omkostninger, sammenligning

Complexity: see table; n = number of elements

Notes: Know WHY: array = contiguous, O(1) index, shifting costs; linked = O(1) pointer splice but O(n) to reach a position. Worst case unless marked.

```text
# Operation                 Dyn.array       SLL(head)   SLL(head+tail)  DLL(head+tail)
# access by index           O(1)            O(n)        O(n)            O(n)
# find value                O(n)            O(n)        O(n)            O(n)
# insert/remove at front    O(n)            O(1)        O(1)            O(1)
# insert at back            O(1) amortised  O(n)        O(1)            O(1)
# remove at back            O(1)            O(n)        O(n)            O(1)
# insert/remove after node  O(n) (shift)    O(1)        O(1)            O(1)
# remove given node         O(n)            O(n)        O(n)            O(1)
#
# ADT          array impl                 linked impl
# List         see above                  see above
# Stack        push/pop/peek O(1)*        O(1)        (* amortised)
# Queue        circular: enq/deq O(1)*    head+tail: O(1)
# Deque        circular: all ends O(1)*   DLL head+tail: O(1)
# Set/Map      unsorted array/list: insert O(1)/O(n), find O(n)
#              sorted array: find O(log n), insert O(n)
#              hash table: avg O(1), worst O(n); balanced BST: O(log n)
```

### C++ STL: vector, list, stack, queue, deque usage (`std-linear-containers`)

Aliases: std::vector, std::list, std::stack, std::queue, std::deque, stl containers, standard library, vector list stack queue

Complexity: vector: back push O(1) amort., insert/erase middle O(n); list: O(1) splice; deque: O(1) both ends; stack/queue: O(1)

Notes: std::stack::pop and std::queue::pop return void: read top()/front() first. front()/back()/top() on an empty container is undefined behaviour.

```cpp
#include <vector>
#include <list>
#include <stack>
#include <queue>
#include <deque>

std::vector<int> v = {3, 1, 2};
v.push_back(4);  v.pop_back();
v.insert(v.begin() + 1, 9);        // O(n)
v.erase(v.begin());                // O(n)
int n = v.size();

std::list<int> l;                  // doubly linked
l.push_front(1);  l.push_back(2);
l.remove(2);                       // removes all with value 2
l.reverse();

std::stack<int> s;                 // s.push(x); s.top(); s.pop();
std::queue<int> q;                 // q.push(x); q.front(); q.pop();
std::deque<int> d;                 // push_front/back, pop_front/back, d[i]
```

## hashing

### Hash function: division method (integers) (`hash-division`)

Aliases: hash function, hashfunktion, modulo hash, division method, h(k) = k mod m, key mod m, integer hash

Complexity: O(1)

Notes: m should be prime, not close to a power of 2. Negative keys: make the result non-negative ((k % m) + m) % m. Multiplication method: floor(m * frac(k*A)), A ~ 0.618.

```text
function hash(k, m):
    return ((k mod m) + m) mod m
```

### Hash function: string polynomial (Horner) (`hash-string-horner`)

Aliases: string hash, polynomial hash, horner, horner's rule, hash string, streng hash, djb2, rolling hash base

Complexity: O(length of string)

Notes: h = s0*B^(L-1) + ... + s(L-1) via Horner, mod m at every step to avoid overflow. B = 31 or 33, m prime. Summing characters alone is a bad hash (anagrams collide).

```text
function hashString(s, m):
    h = 0
    for i = 0 to length(s) - 1:
        h = (h * 31 + s[i]) mod m
    return h
```

### Hash table, separate chaining: insert (`hash-chaining-insert`)

Aliases: chaining, separate chaining, kædning, kaedning, hash table insert, hashtabel indsaet, buckets, put

Complexity: avg O(1 + n/m) = O(1) with load factor bounded; worst O(n) (all keys in one bucket)

Notes: T = array of m lists. Search the bucket first to avoid duplicates (update value). Insert at the front of the bucket list = O(1). Rehash when n/m > ~1.

```text
function insert(key, value):
    i = hash(key) mod m
    for node in T[i]:
        if node.key == key:
            node.value = value
            return
    T[i].push_front((key, value))
    n = n + 1
```

### Hash table, separate chaining: find (`hash-chaining-find`)

Aliases: hash lookup, hash search, get, contains hash, hashtabel soeg, hashtabel find, lookup chaining

Complexity: avg O(1 + n/m), worst O(n)

Notes: Returns pointer/null here. Cost of unsuccessful search ~ load factor, successful ~ 1 + load/2.

```text
function find(key):
    i = hash(key) mod m
    for node in T[i]:
        if node.key == key:
            return node.value
    return null
```

### Hash table, separate chaining: erase (`hash-chaining-erase`)

Aliases: hash delete, hash remove, hashtabel slet, remove key, delete key chaining

Complexity: avg O(1 + n/m), worst O(n)

Notes: No tombstones needed with chaining: just unlink from the bucket list.

```text
function erase(key):
    i = hash(key) mod m
    for node in T[i]:
        if node.key == key:
            remove node from T[i]
            n = n - 1
            return true
    return false
```

### Open addressing, linear probing: insert (`hash-linear-probing-insert`)

Aliases: open addressing, linear probing, lineaer probing, aaben adressering, probe sequence, hash insert probing, closed hashing

Complexity: expected O(1/(1-a)) probes for load a = n/m < 1; worst O(m); needs n < m

Notes: Probe i, i+1, i+2 ... mod m. States EMPTY / USED / DELETED. Remember the first DELETED slot but keep searching until EMPTY to rule out a duplicate. Primary clustering. Keep load < 0.5-0.7.

```text
function insert(key):
    i = hash(key) mod m
    slot = -1                            # first reusable slot
    for step = 0 to m - 1:
        j = (i + step) mod m
        if state[j] == EMPTY:
            if slot == -1:
                slot = j
            break
        if state[j] == DELETED:
            if slot == -1:
                slot = j
        else if K[j] == key:
            return                       # already present
    if slot == -1:
        error "table full"
    K[slot] = key
    state[slot] = USED
    n = n + 1
```

### Open addressing, linear probing: find (`hash-linear-probing-find`)

Aliases: probing search, probing lookup, open addressing find, hash find probing, soeg probing, contains open addressing

Complexity: expected O(1/(1-a)) unsuccessful, O((1/a) ln(1/(1-a))) successful (uniform probing); worst O(m)

Notes: Stop at EMPTY (not at DELETED!). Loop at most m steps, otherwise a table without EMPTY slots loops forever. Returns index or -1.

```text
function find(key):
    i = hash(key) mod m
    for step = 0 to m - 1:
        j = (i + step) mod m
        if state[j] == EMPTY:
            return -1
        if state[j] == USED and K[j] == key:
            return j
    return -1
```

### Open addressing: erase with tombstones (DELETED) (`hash-linear-probing-erase`)

Aliases: tombstone, tombstones, lazy deletion, markeret som slettet, delete open addressing, hash remove probing, deleted marker

Complexity: same as find: expected O(1/(1-a)), worst O(m)

Notes: NEVER set the slot back to EMPTY: it would cut the probe chain and later finds would miss keys. Tombstones count towards the load when deciding to rehash. needs: hash-linear-probing-find

```text
function erase(key):
    j = find(key)
    if j == -1:
        return false
    state[j] = DELETED
    n = n - 1
    return true
```

### Quadratic probing: probe sequence (`hash-quadratic-probing`)

Aliases: quadratic probing, kvadratisk probing, probe i^2, secondary clustering, quadratic probe sequence

Complexity: same as open addressing: expected O(1) at load < 0.5; worst O(m)

Notes: j = (h + c1*s + c2*s^2) mod m, typically h + s^2. Guaranteed to find a free slot only if m is prime and load < 0.5 (or m = 2^k with c1 = c2 = 1/2). Removes primary clustering, has secondary clustering.

```text
# probe s = 0, 1, 2, ...
function probe(key, s):
    return (hash(key) + s * s) mod m
# e.g. h = 5, m = 11: 5, 6, 9, 3, 10, 8, ...
```

### Double hashing: probe sequence (`hash-double-hashing`)

Aliases: double hashing, dobbelt hashing, second hash function, h2, double hash probe, rehashing probe

Complexity: expected O(1/(1-a)) probes; worst O(m); closest to uniform probing

Notes: Step size h2(k) must never be 0 and must be coprime with m: use m prime and h2(k) = 1 + (k mod (m - 1)). No primary or secondary clustering.

```text
function h2(key):
    return 1 + (key mod (m - 1))

function probe(key, s):
    return (hash(key) + s * h2(key)) mod m
```

### Load factor and rehash (resize hash table) (`hash-rehash-load-factor`)

Aliases: load factor, belastningsfaktor, rehash, resize hash table, grow table, udvid hashtabel, alpha, lambda

Complexity: rehash O(n + m) once, amortised O(1) per insert when m doubles

Notes: load a = n/m. Rehash at a > 0.5-0.7 (open addressing, a < 1 required) or a > 1 (chaining). New m = next prime >= 2m. Must REinsert every key (hash depends on m). Rehash also clears tombstones.

```text
function rehash():
    old = T
    m = nextPrime(2 * m)
    T = new empty table of size m
    n = 0
    for each entry e in old:              # skip EMPTY and DELETED
        insert(e.key, e.value)

# in insert, before adding:
#   if (n + 1) / m > maxLoad: rehash()
```

### Set / Dictionary (Map) ADT: operations and costs (note) (`set-map-adt`)

Aliases: set, map, dictionary, ordbog, mængde, maengde, associative array, symbol table, key value, hash set, hash map, tabel

Complexity: hash table avg O(1) (worst O(n)); balanced BST O(log n); sorted array find O(log n) insert O(n); unsorted list O(n)

Notes: Set: insert, contains, erase (no duplicates). Map: put(key,value), get(key), erase(key), keys unique. Hash = no order; BST (std::map/set) = ordered iteration, min/max, range queries.

```text
# ADT Map<K,V>:   put(k,v)   get(k)   remove(k)   contains(k)   size()
# ADT Set<K>:     insert(k)  contains(k)  remove(k)  size()
#
# Implementation      put/insert   get/contains   remove    ordered?
# unsorted array/list O(1)*/O(n)   O(n)           O(n)      no      (*after find: O(n) to check dup)
# sorted array        O(n)         O(log n)       O(n)      yes
# hash table (avg)    O(1)         O(1)           O(1)      no
# hash table (worst)  O(n)         O(n)           O(n)      no
# balanced BST        O(log n)     O(log n)       O(log n)  yes
```

### Collision handling: chaining vs probing (note) (`hash-collision-comparison`)

Aliases: collision, kollision, collision resolution, chaining vs open addressing, clustering, sammenligning hashing, linear vs quadratic vs double

Complexity: see notes; load a = n/m

Notes: Chaining: simple, a may exceed 1, deletion easy, extra pointers/cache misses. Open addressing: no pointers, cache friendly, a < 1, deletion needs tombstones.

```text
# Scheme              clustering            needs         deletion   a limit
# chaining            none                  list/bucket   easy       any (keep ~1)
# linear probing      primary (long runs)   -             tombstone  < ~0.7
# quadratic probing   secondary             m prime,      tombstone  < 0.5
#                                           a < 0.5
# double hashing      almost none           m prime, h2   tombstone  < ~0.8
#                                           != 0
# Expected probes at load a (uniform): unsuccessful 1/(1-a), successful (1/a) ln(1/(1-a))
# Linear probing:                     unsuccessful ~ (1 + 1/(1-a)^2)/2
# Perfect hashing / cuckoo: worst-case O(1) lookup (not usually exam)
```

### C++ STL: unordered_map, unordered_set, map, set usage (`std-unordered-map-set`)

Aliases: std::unordered_map, std::unordered_set, std::map, std::set, hash map c++, dictionary c++, ordbog c++, count frequency

Complexity: unordered_*: avg O(1), worst O(n); map/set: O(log n)

Notes: operator[] inserts a default value if the key is missing; use find/count/contains (C++20) to only test. map/set iterate in sorted order.

```cpp
#include <unordered_map>
#include <unordered_set>
#include <map>
#include <set>

std::unordered_map<std::string, int> freq;
for (const std::string& w : words) freq[w]++;      // inserts 0 first
auto it = freq.find("abc");
if (it != freq.end()) std::cout << it->second;
freq.erase("abc");
for (const auto& [k, v] : freq) { /* unordered */ }

std::unordered_set<int> seen;
if (!seen.count(x)) seen.insert(x);                // or seen.insert(x).second
bool has = seen.find(x) != seen.end();

std::map<int, int> ordered;                        // red-black tree, sorted keys
auto lo = ordered.lower_bound(5);                  // first key >= 5
```

## recursion

### Binary search (recursive) (`binary-search-recursive`)

Aliases: binær søgning rekursiv, binaer soegning rekursiv, recursive binary search, rekursiv binær søgning

Complexity: O(log n) time, O(log n) stack space

Notes: Array must be sorted. Call binarySearch(A, 0, n - 1, x). Returns index or -1.

```text
function binarySearch(A, lo, hi, x):
    if lo > hi:
        return -1
    mid = lo + (hi - lo) / 2
    if A[mid] == x:
        return mid
    else if A[mid] < x:
        return binarySearch(A, mid + 1, hi, x)
    else:
        return binarySearch(A, lo, mid - 1, x)
```

### Recursion template (base case + recursive case) (`recursion-template`)

Aliases: recursion, rekursion, base case, basistilfaelde, recursive case, rekursivt kald, recursive function, divide and conquer template

Complexity: time = (number of calls) * (work per call); stack space = recursion depth

Notes: 1) base case(s) that stop, 2) recursive call on a strictly smaller input, 3) combine. Missing/unreachable base case = stack overflow. Check n = 0, empty and single element.

```text
function solve(input):
    if input is small enough:         # base case
        return directAnswer
    parts = split(input)              # strictly smaller
    results = [solve(p) for p in parts]
    return combine(results)
```

### Factorial (recursive) (`factorial`)

Aliases: fakultet, n!, factorial recursive, rekursiv fakultet

Complexity: time O(n), space O(n) (stack); T(n) = T(n-1) + O(1)

Notes: 0! = 1. Overflows long long for n > 20. Not tail recursive as written (multiplication after the call).

```text
function factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

### Fibonacci (naive recursion) (`fibonacci-naive`)

Aliases: fib, fibonacci, fibonaccitallene, exponential recursion, naive fibonacci, overlapping subproblems

Complexity: time O(2^n) (really Theta(phi^n), phi ~ 1.618), space O(n) stack; T(n) = T(n-1) + T(n-2) + O(1)

Notes: fib(0) = 0, fib(1) = 1. Recomputes the same subproblems; fix with memoisation (O(n)) or iteration.

```text
function fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

### Fibonacci (memoised) and iterative (`fibonacci-memo`)

Aliases: fib memo, memoization, memoisering, top-down dynamic programming, dynamic programming fibonacci, fib iterative, cache

Complexity: time O(n), space O(n) memo (iterative: O(1) space)

Notes: Memo array initialised to -1 (= not computed). Each n computed once, so 2n calls total. Iterative version is bottom-up.

```text
function fib(n, memo):
    if n <= 1:
        return n
    if memo[n] != -1:
        return memo[n]
    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]

function fibIter(n):
    a = 0
    b = 1
    for i = 2 to n:
        c = a + b
        a = b
        b = c
    return (n == 0) ? 0 : b
```

### Power by repeated squaring (`power-fast`)

Aliases: exponentiation, x^n, potens, fast power, fast exponentiation, square and multiply, pow, hurtig potens

Complexity: O(log n) multiplications; T(n) = T(n/2) + O(1); naive x*x*... is O(n)

Notes: Compute the half power ONCE (two calls would make it O(n)). n >= 0 only; for negative n use 1/power(x, -n). Use modulo inside for modular power.

```text
function power(x, n):
    if n == 0:
        return 1
    half = power(x, n div 2)
    if n mod 2 == 0:
        return half * half
    else:
        return half * half * x
```

### GCD (Euclid's algorithm) (`gcd-euclid`)

Aliases: greatest common divisor, stoerste fælles divisor, stoerste faelles divisor, euclid, euklid, gcd, sfd, hcf

Complexity: O(log min(a, b)) steps; space O(log) recursive / O(1) iterative

Notes: gcd(a, 0) = a. Order of a, b does not matter (first step swaps). lcm(a, b) = a / gcd(a, b) * b. Tail recursive.

```text
function gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a mod b)
```

### Sum of array (recursive: linear and divide and conquer) (`sum-array-recursive`)

Aliases: recursive sum, rekursiv sum, sum array, recursive array processing, max of array recursive, divide and conquer sum

Complexity: linear version: time O(n), stack O(n); halving version: time O(n), stack O(log n); T(n) = 2T(n/2) + O(1)

Notes: Same pattern for max/min/count: change base value and combine. Halving keeps the stack shallow (fewer stack overflows).

```text
function sum(A, i):
    if i == length(A):
        return 0
    return A[i] + sum(A, i + 1)

function sumRange(A, lo, hi):          # inclusive
    if lo > hi:
        return 0
    if lo == hi:
        return A[lo]
    mid = (lo + hi) div 2
    return sumRange(A, lo, mid) + sumRange(A, mid + 1, hi)
```

### Common recurrences and their solutions (note) (`recurrence-solving-notes`)

Aliases: recurrence, rekursionsligning, recurrence relation, recursion tree, rekursionstrae, substitution method, unrolling, T(n), solve recurrence

Complexity: see table

Notes: Unroll: write T(n) = T(n-1) + c = T(n-2) + 2c = ... = T(0) + n*c. Tree: cost per level * number of levels. Always state base case and cost per call.

```text
# Recurrence                    Solution          Example
# T(n) = T(n-1) + O(1)          O(n)              factorial, linear sum, list traversal
# T(n) = T(n-1) + O(n)          O(n^2)            selection sort, quicksort worst case
# T(n) = T(n/2) + O(1)          O(log n)          binary search, fast power
# T(n) = T(n/2) + O(n)          O(n)              quickselect avg  (n + n/2 + n/4 + ...)
# T(n) = 2T(n/2) + O(1)         O(n)              tree traversal (balanced), D&C sum
# T(n) = 2T(n/2) + O(n)         O(n log n)        merge sort, quicksort best/avg
# T(n) = 2T(n-1) + O(1)         O(2^n)            towers of Hanoi, subsets
# T(n) = T(n-1) + T(n-2) + O(1) O(phi^n) ~ 1.62^n naive fibonacci
# T(n) = n * T(n-1)             O(n!)             permutations
# Recursion tree: level k has a^k calls, cost f(n/b^k) each; sum over log_b(n) levels.
```

### Master theorem (note) (`master-theorem`)

Aliases: master theorem, master method, mastersaetningen, T(n) = aT(n/b) + f(n), divide and conquer recurrence, master

Complexity: T(n) = a*T(n/b) + Theta(n^d)

Notes: Compare a (number of subproblems) with b^d (shrinkage of work). Needs equal-sized subproblems and a >= 1, b > 1. Does not apply to T(n-1) types or unequal splits.

```text
# T(n) = a * T(n/b) + Theta(n^d),   a >= 1, b > 1, d >= 0
#
# case 1: d > log_b(a)   (a < b^d)  -> T(n) = Theta(n^d)            work dominated by the root
# case 2: d = log_b(a)   (a = b^d)  -> T(n) = Theta(n^d * log n)    every level same cost
# case 3: d < log_b(a)   (a > b^d)  -> T(n) = Theta(n^(log_b a))    dominated by the leaves
#
# examples
# binary search      a=1 b=2 d=0   a = b^d  -> Theta(log n)
# merge sort         a=2 b=2 d=1   a = b^d  -> Theta(n log n)
# D&C sum            a=2 b=2 d=0   a > b^d  -> Theta(n)
# quickselect avg    a=1 b=2 d=1   a < b^d  -> Theta(n)
# Karatsuba          a=3 b=2 d=1   a > b^d  -> Theta(n^1.585)
# Strassen           a=7 b=2 d=2   a > b^d  -> Theta(n^2.807)
```

### Towers of Hanoi (`tower-of-hanoi`)

Aliases: hanoi, tower of hanoi, hanoi tårnene, hanois taarne, move disks, tårnet i hanoi, towers of hanoi

Complexity: 2^n - 1 moves => O(2^n) time, O(n) stack; T(n) = 2T(n-1) + 1

Notes: Move n-1 discs out of the way, move the biggest, move n-1 back on top. Minimum number of moves is exactly 2^n - 1.

```text
function hanoi(n, from, to, via):
    if n == 0:
        return
    hanoi(n - 1, from, via, to)
    print "move disc", n, "from", from, "to", to
    hanoi(n - 1, via, to, from)
```

### Generate all permutations (swap backtracking) (`permutations-backtracking`)

Aliases: permutations, permutationer, backtracking, all orderings, n!, generate permutations, next permutation

Complexity: O(n * n!) time (n! leaves, copying/printing n each), O(n) stack

Notes: Fix position k, try every remaining element there (swap in), recurse, swap back (undo = backtrack). Duplicate values give duplicate permutations (use a set or sort + skip equal).

```text
function permute(A, k):
    if k == length(A):
        output A
        return
    for i = k to length(A) - 1:
        swap(A[k], A[i])
        permute(A, k + 1)
        swap(A[k], A[i])
```

### Generate all subsets (include/exclude) (`subsets-backtracking`)

Aliases: subsets, delmaengder, power set, potensmængde, potensmaengde, include exclude, combinations, backtracking subsets, 2^n

Complexity: O(n * 2^n) time, O(n) stack

Notes: For each element two choices: skip or take. Also the skeleton for subset-sum / knapsack by brute force (prune when the partial sum is too large).

```text
function subsets(A, i, current):
    if i == length(A):
        output current
        return
    subsets(A, i + 1, current)           # exclude A[i]
    current.append(A[i])                 # include A[i]
    subsets(A, i + 1, current)
    current.removeLast()                 # undo
```

### Tail recursion vs iteration (`tail-recursion-vs-iteration`)

Aliases: tail recursion, halerekursion, tail call, recursion to loop, convert recursion to iteration, accumulator, stack overflow

Complexity: same time; recursive O(n) stack, loop O(1) (C++ may, not must, optimise tail calls)

Notes: Tail call = the recursive call is the LAST thing done. Add an accumulator parameter, then turn the call into: update parameters, jump to top (loop). Non-tail recursion (tree traversal) needs an explicit stack to convert.

```text
# not tail recursive: multiplication happens after the call
function fact(n):
    if n <= 1: return 1
    return n * fact(n - 1)

# tail recursive with accumulator
function factTail(n, acc):
    if n <= 1: return acc
    return factTail(n - 1, acc * n)

# iterative equivalent
function factIter(n):
    acc = 1
    while n > 1:
        acc = acc * n
        n = n - 1
    return acc
```

## sorting

### Bubble sort (with early exit) (`bubble-sort`)

Aliases: boblesortering, bubble sort, bubblesort, sinking sort, swap adjacent

Complexity: best O(n) (already sorted, with swapped flag), avg O(n^2), worst O(n^2); space O(1); stable

Notes: After pass i the i largest are in place, so inner loop shrinks. Without the swapped flag best case is also O(n^2). Up to O(n^2) swaps.

```text
function bubbleSort(A):
    n = length(A)
    for i = 0 to n - 2:
        swapped = false
        for j = 0 to n - 2 - i:
            if A[j] > A[j + 1]:
                swap(A[j], A[j + 1])
                swapped = true
        if not swapped:
            break
```

### Selection sort (`selection-sort`)

Aliases: udvalgssortering, selection sort, selectionsort, find minimum swap

Complexity: best/avg/worst O(n^2) comparisons, exactly n-1 swaps O(n); space O(1); not stable

Notes: Always n(n-1)/2 comparisons, no early exit. Few writes: good when writes are expensive. Swap over distance breaks stability.

```text
function selectionSort(A):
    n = length(A)
    for i = 0 to n - 2:
        m = i
        for j = i + 1 to n - 1:
            if A[j] < A[m]:
                m = j
        swap(A[i], A[m])
```

### Insertion sort (`insertion-sort`)

Aliases: indsaetningssortering, insertion sort, insertionsort, card sort, shift and insert

Complexity: best O(n) (sorted), avg O(n^2), worst O(n^2) (reverse sorted); space O(1); stable; O(n + inversions)

Notes: Best for small or nearly sorted arrays (used inside hybrid sorts, e.g. cutoff ~16). Use > (not >=) to keep it stable. j must be signed (can reach -1).

```text
function insertionSort(A):
    for i = 1 to length(A) - 1:
        key = A[i]
        j = i - 1
        while j >= 0 and A[j] > key:
            A[j + 1] = A[j]
            j = j - 1
        A[j + 1] = key
```

### Shell sort (`shell-sort`)

Aliases: shellsort, shell sort, diminishing increment, gap insertion sort, shell

Complexity: gap n/2, n/4, ..., 1: worst O(n^2); better gap sequences (Knuth 3k+1) O(n^1.5), Sedgewick O(n^(4/3)); space O(1); not stable

Notes: Gapped insertion sort; the last pass (gap 1) is plain insertion sort on an almost-sorted array.

```text
function shellSort(A):
    n = length(A)
    gap = n div 2
    while gap > 0:
        for i = gap to n - 1:
            tmp = A[i]
            j = i
            while j >= gap and A[j - gap] > tmp:
                A[j] = A[j - gap]
                j = j - gap
            A[j] = tmp
        gap = gap div 2
```

### Merge sort (`merge-sort`)

Aliases: fletningssortering, flettesortering, mergesort, merge sort, divide and conquer sort, top-down merge sort

Complexity: best/avg/worst O(n log n); extra space O(n); stable; T(n) = 2T(n/2) + O(n)

Notes: needs: merge. Range [lo, hi] inclusive. Always splits in the middle so depth log n. Good for linked lists and external sorting.

```text
function mergeSort(A, lo, hi):
    if lo >= hi:
        return
    mid = (lo + hi) div 2
    mergeSort(A, lo, mid)
    mergeSort(A, mid + 1, hi)
    merge(A, lo, mid, hi)
```

### Merge (two sorted halves of an array) (`merge-two-sorted`)

Aliases: merge, flet, merge step, merge sorted arrays, combine sorted halves, merge procedure, two-way merge

Complexity: O(n) time (n = hi - lo + 1), O(n) extra space

Notes: Takes A[lo..mid] and A[mid+1..hi], both sorted. Use <= when comparing so equal keys keep left-first order (stability). Copy leftovers afterwards.

```text
function merge(A, lo, mid, hi):
    L = copy of A[lo .. mid]
    R = copy of A[mid + 1 .. hi]
    i = 0
    j = 0
    k = lo
    while i < length(L) and j < length(R):
        if L[i] <= R[j]:
            A[k] = L[i]
            i = i + 1
        else:
            A[k] = R[j]
            j = j + 1
        k = k + 1
    while i < length(L):
        A[k] = L[i]
        i = i + 1
        k = k + 1
    while j < length(R):
        A[k] = R[j]
        j = j + 1
        k = k + 1
```

### Quicksort (`quicksort`)

Aliases: hurtigsortering, quick sort, quicksort, qsort, partition sort, partition exchange sort

Complexity: best O(n log n), avg O(n log n), worst O(n^2) (sorted input with first/last pivot); extra space O(log n) average stack (O(n) worst); not stable

Notes: needs: partition-lomuto. Recurse on the smaller side first (or loop on the larger) to bound stack at O(log n). Many duplicates: Lomuto degrades, use 3-way partition.

```text
function quicksort(A, lo, hi):
    if lo < hi:
        p = partition(A, lo, hi)
        quicksort(A, lo, p - 1)
        quicksort(A, p + 1, hi)
```

### Partition (Lomuto, pivot = last element) (`partition-lomuto`)

Aliases: partition, lomuto, lomuto partition, partitionering, pivot partition, partition last element

Complexity: O(n) time (n = hi - lo + 1), O(1) space

Notes: Invariant: A[lo..i] <= pivot, A[i+1..j-1] > pivot. Pivot ends at its final sorted position p; returns p. Choose another pivot by swapping it to A[hi] first.

```text
function partition(A, lo, hi):
    pivot = A[hi]
    i = lo - 1
    for j = lo to hi - 1:
        if A[j] <= pivot:
            i = i + 1
            swap(A[i], A[j])
    swap(A[i + 1], A[hi])
    return i + 1
```

### Quicksort with Hoare partition (`quicksort-hoare`)

Aliases: hoare partition, hoare, two pointer partition, hoare quicksort, partition from both ends, partition hoare

Complexity: same as quicksort: avg O(n log n), worst O(n^2); about 3x fewer swaps than Lomuto; not stable

Notes: Pivot = A[lo]. Returned j is NOT the pivot's final place: recurse on [lo, j] and [j+1, hi] (not j-1/j+1). Using A[hi] as pivot with this code can loop forever.

```text
function partitionHoare(A, lo, hi):
    pivot = A[lo]
    i = lo - 1
    j = hi + 1
    while true:
        i = i + 1
        while A[i] < pivot:
            i = i + 1
        j = j - 1
        while A[j] > pivot:
            j = j - 1
        if i >= j:
            return j
        swap(A[i], A[j])

function quicksortHoare(A, lo, hi):
    if lo < hi:
        p = partitionHoare(A, lo, hi)
        quicksortHoare(A, lo, p)
        quicksortHoare(A, p + 1, hi)
```

### Pivot choice: median of three (and random) (`pivot-choices-median-of-three`)

Aliases: pivot, pivotvalg, median of three, median-of-three, random pivot, choose pivot, median af tre, quicksort pivot

Complexity: O(1) extra per partition; makes sorted/reverse input O(n log n); worst case still O(n^2) in theory

Notes: First/last pivot: O(n^2) on sorted input. Random pivot: expected O(n log n) for every input. Call before partition-lomuto: it leaves the median in A[hi].

```text
function medianOfThreeToEnd(A, lo, hi):
    mid = (lo + hi) div 2
    if A[mid] < A[lo]: swap(A[mid], A[lo])
    if A[hi] < A[lo]:  swap(A[hi], A[lo])
    if A[hi] < A[mid]: swap(A[hi], A[mid])
    # now A[lo] <= A[mid] <= A[hi]
    swap(A[mid], A[hi])               # median becomes the Lomuto pivot

function randomPivotToEnd(A, lo, hi):
    r = random integer in [lo, hi]
    swap(A[r], A[hi])
```

### Quickselect (k-th smallest) (`quickselect`)

Aliases: selection problem, kth smallest, k-te mindste, median finding, order statistic, nth_element, quickselect, select k

Complexity: avg O(n), worst O(n^2); space O(1) iterative; T(n) = T(n/2) + O(n) on average

Notes: k is 0-based (k = 0 is the minimum). Only recurses into the side containing index k. needs: partition-lomuto. Median = k = n/2.

```text
function quickselect(A, k):
    lo = 0
    hi = length(A) - 1
    while lo <= hi:
        p = partition(A, lo, hi)
        if p == k:
            return A[p]
        else if k < p:
            hi = p - 1
        else:
            lo = p + 1
    error "k out of range"
```

### Heapsort (`heapsort`)

Aliases: heap sort, heapsort, hobsortering, sort with heap, heap-sortering

Complexity: best/avg/worst O(n log n) (build O(n) + n extractions O(log n)); space O(1); not stable

Notes: Uses a MAX-heap to sort ascending in place: swap root with last of heap, shrink heap, sift down. See heap-sift-down / heap-build-heap (0-based). Poor cache behaviour, so slower than quicksort in practice.

```text
function heapSort(A):
    n = length(A)
    for i = n div 2 - 1 down to 0:            # build max-heap
        siftDown(A, i, n)
    for end = n - 1 down to 1:
        swap(A[0], A[end])
        siftDown(A, 0, end)                   # heap = A[0 .. end-1]

function siftDown(A, i, n):                   # max-heap version
    while true:
        l = 2 * i + 1
        r = 2 * i + 2
        largest = i
        if l < n and A[l] > A[largest]: largest = l
        if r < n and A[r] > A[largest]: largest = r
        if largest == i: break
        swap(A[i], A[largest])
        i = largest
```

### Counting sort (stable) (`counting-sort`)

Aliases: taellesortering, tællesortering, counting sort, countingsort, non-comparison sort, integer sort, key indexed counting

Complexity: O(n + k) time, O(n + k) space for keys in 0..k; stable; beats n log n when k = O(n)

Notes: Prefix sums give the end position of each key; fill output from the RIGHT to be stable (needed by radix sort). Negative keys: subtract min first. For records use key(A[i]).

```text
function countingSort(A, k):                   # keys in 0..k
    n = length(A)
    count = array of k + 1 zeros
    for i = 0 to n - 1:
        count[A[i]] = count[A[i]] + 1
    for v = 1 to k:
        count[v] = count[v] + count[v - 1]     # count[v] = number of keys <= v
    B = new array of size n
    for i = n - 1 down to 0:
        count[A[i]] = count[A[i]] - 1
        B[count[A[i]]] = A[i]
    return B
```

### Radix sort (LSD, base 10) (`radix-sort`)

Aliases: radixsort, radix sort, cifersortering, digit sort, LSD radix, least significant digit

Complexity: O(d * (n + b)) for d digits in base b (b = 10); space O(n + b); stable; O(n) for fixed d

Notes: Sort by least significant digit first with a STABLE sort (counting sort) per digit. Non-negative ints. d = number of digits of the maximum.

```text
function radixSort(A):
    maxVal = max(A)
    exp = 1
    while maxVal div exp > 0:
        countingSortByDigit(A, exp)
        exp = exp * 10

function countingSortByDigit(A, exp):
    count = array of 10 zeros
    for x in A:
        count[(x div exp) mod 10] += 1
    for d = 1 to 9:
        count[d] = count[d] + count[d - 1]
    B = new array of size length(A)
    for i = length(A) - 1 down to 0:
        d = (A[i] div exp) mod 10
        count[d] = count[d] - 1
        B[count[d]] = A[i]
    A = B
```

### Bucket sort (brief) (`bucket-sort`)

Aliases: bucketsort, bucket sort, spandsortering, distribution sort, uniform distribution sort

Complexity: avg O(n + k) for uniformly distributed input, worst O(n^2) (all in one bucket, insertion sort inside); space O(n + k); stable if buckets are

Notes: Values in [0, 1): bucket index floor(n * x). Sort each bucket (insertion sort), concatenate in order. For other ranges scale: (x - min) / (max - min + 1).

```text
function bucketSort(A):                       # 0 <= A[i] < 1
    n = length(A)
    B = array of n empty lists
    for x in A:
        B[floor(n * x)].append(x)
    for i = 0 to n - 1:
        insertionSort(B[i])
    return concatenation of B[0], B[1], ..., B[n - 1]
```

### Comparison sort lower bound Omega(n log n) (note) (`sorting-lower-bound-note`)

Aliases: lower bound, nedre graense, decision tree, beslutningstrae, n log n lower bound, comparison sorting bound, log(n!)

Complexity: any comparison sort needs Omega(n log n) comparisons worst case

Notes: Counting/radix/bucket sort beat it because they do NOT compare keys (they use key values as indices).

```text
# Decision tree argument:
#   every comparison sort = binary tree; each leaf = one output permutation
#   n! permutations must be reachable  =>  leaves >= n!
#   binary tree with L leaves has height >= log2(L)
#   height >= log2(n!) >= log2((n/2)^(n/2)) = (n/2) log2(n/2) = Omega(n log n)
#   (Stirling: log2(n!) = n log2 n - 1.44 n + O(log n))
# => worst-case comparisons >= ceil(log2(n!))
```

### Sorting algorithms: complexity, stability, in-place (note) (`sorting-comparison-table`)

Aliases: sorting table, sorteringsalgoritmer oversigt, stable sort, stabil sortering, in-place, sorting comparison, which sort, algorithm comparison

Complexity: see table

Notes: Stable = equal keys keep their original relative order. In-place = O(1) (or O(log n) stack) extra space. Merge sort for stability / linked lists; quicksort for speed; insertion for tiny/near-sorted input.

```text
# Algorithm     best        average     worst       space      stable  in-place
# bubble        O(n)        O(n^2)      O(n^2)      O(1)       yes     yes
# selection     O(n^2)      O(n^2)      O(n^2)      O(1)       no      yes
# insertion     O(n)        O(n^2)      O(n^2)      O(1)       yes     yes
# shell         O(n log n)  depends     O(n^2)      O(1)       no      yes
# merge         O(n log n)  O(n log n)  O(n log n)  O(n)       yes     no
# quicksort     O(n log n)  O(n log n)  O(n^2)      O(log n)   no      yes
# heapsort      O(n log n)  O(n log n)  O(n log n)  O(1)       no      yes
# counting      O(n + k)    O(n + k)    O(n + k)    O(n + k)   yes     no
# radix (LSD)   O(d(n+b))   O(d(n+b))   O(d(n+b))   O(n + b)   yes     no
# bucket        O(n + k)    O(n + k)    O(n^2)      O(n + k)   yes     no
```

### C++ std::sort, stable_sort and comparators (`std-sort-comparator`)

Aliases: std::sort, std::stable_sort, comparator, sammenligningsfunktion, lambda sort, sort descending, sort by field, sort struct, custom comparator, partial_sort, nth_element

Complexity: std::sort O(n log n) (introsort, not stable); stable_sort O(n log n) with O(n) buffer; nth_element O(n) avg

Notes: The comparator must be a strict weak ordering: use < not <= (<= can crash). Pass by const reference. Sorting a std::list: use list.sort().

```cpp
#include <algorithm>
#include <functional>

std::vector<int> v = {5, 2, 9, 1};
std::sort(v.begin(), v.end());                          // ascending
std::sort(v.begin(), v.end(), std::greater<int>());     // descending
std::stable_sort(v.begin(), v.end());

struct Person { std::string name; int age; };
std::vector<Person> p;
std::sort(p.begin(), p.end(), [](const Person& a, const Person& b) {
    if (a.age != b.age) return a.age < b.age;           // primary key
    return a.name < b.name;                             // tie-break
});

std::nth_element(v.begin(), v.begin() + k, v.end());    // v[k] is k-th smallest
std::partial_sort(v.begin(), v.begin() + k, v.end());   // k smallest, sorted
bool ok = std::is_sorted(v.begin(), v.end());
```

## heap

### Binary heap in an array: index formulas (`heap-index-formulas`)

Aliases: heap, hob, binary heap, binaer hob, parent left right, heap array representation, heap indices, complete binary tree array, heap property

Complexity: height floor(log2 n); parent/left/right O(1)

Notes: Complete binary tree stored level by level. Min-heap: A[parent] <= A[child]; max-heap: >=. Leaves are indices n/2 .. n-1 (0-based). Only the root is the guaranteed min/max; siblings are unordered.

```text
# 0-based (C++ vectors)
parent(i) = (i - 1) div 2
left(i)   = 2 * i + 1
right(i)  = 2 * i + 2

# 1-based (CLRS, textbook figures)
parent(i) = i div 2
left(i)   = 2 * i
right(i)  = 2 * i + 1

# node i has a left child iff 2i+1 < n ; internal nodes are 0 .. n/2 - 1
# level k holds up to 2^k nodes; height = floor(log2 n)
```

### Heap: sift-up (bubble up), min-heap (`heap-sift-up`)

Aliases: sift up, bubble up, percolate up, swim, heapify up, op i hoben, siftUp, upheap

Complexity: O(log n) worst, O(1) best (already in place)

Notes: Swap with the parent while the parent is larger. For a max-heap flip the comparison. Used by insert and decrease-key.

```text
function siftUp(A, i):
    while i > 0 and A[(i - 1) div 2] > A[i]:
        swap(A[i], A[(i - 1) div 2])
        i = (i - 1) div 2
```

### Heap: sift-down (heapify), min-heap (`heap-sift-down`)

Aliases: sift down, bubble down, percolate down, sink, heapify, min-heapify, max-heapify, ned i hoben, siftDown, downheap, trickle down

Complexity: O(log n) worst (O(height of node)), O(1) best; iterative O(1) space

Notes: Swap with the SMALLER child (min-heap) until both children are >= it. n = current heap size (not vector size). For a max-heap pick the larger child (see heapsort).

```text
function siftDown(A, i, n):
    while true:
        l = 2 * i + 1
        r = 2 * i + 2
        smallest = i
        if l < n and A[l] < A[smallest]: smallest = l
        if r < n and A[r] < A[smallest]: smallest = r
        if smallest == i:
            break
        swap(A[i], A[smallest])
        i = smallest
```

### Heap: insert (push) (`heap-insert`)

Aliases: heap push, insert into heap, indsaet i hob, add to priority queue, enqueue pq, heap add, offer

Complexity: O(log n) worst, O(1) average for random input; amortised with dynamic array

Notes: Append at the end (keeps the tree complete), then sift-up. needs: heap-sift-up

```text
function insert(x):
    A[n] = x
    n = n + 1
    siftUp(A, n - 1)
```

### Heap: peek (find-min / find-max) (`heap-peek`)

Aliases: peek, top, find min, find max, get min, minimum, front of priority queue, findMin

Complexity: O(1)

Notes: The root A[0] is the min (min-heap) or max (max-heap). Empty heap: error.

```text
function peek():
    if n == 0:
        error "heap empty"
    return A[0]
```

### Heap: extract-min (pop), extract-max for max-heap (`heap-extract-min`)

Aliases: extract min, extract max, delete min, deleteMin, pop heap, remove root, dequeue pq, udtag minimum, poll, remove min

Complexity: O(log n) worst, avg also ~O(log n) (the last element is usually large and sinks to the bottom)

Notes: Take the root, move the LAST element to the root, shrink, sift-down. Handle size 1 (no sift) and empty. needs: heap-sift-down

```text
function extractMin():
    if n == 0:
        error "heap empty"
    min = A[0]
    n = n - 1
    A[0] = A[n]
    if n > 0:
        siftDown(A, 0, n)
    return min
```

### Heap: build-heap (bottom-up heapify), O(n) (`heap-build-heap`)

Aliases: build heap, buildHeap, make heap, heapify array, floyd, byg hob, bottom-up heap construction, build max heap, make_heap

Complexity: O(n) (not O(n log n)); inserting n elements one by one is O(n log n)

Notes: Sift down every internal node from the last one (n/2 - 1) up to the root. Leaves are already heaps. Order matters: go from the bottom up. See heap-build-proof for why O(n).

```text
function buildHeap(A, n):
    for i = n div 2 - 1 down to 0:
        siftDown(A, i, n)
```

### Why build-heap is O(n) (proof sketch, note) (`heap-build-proof`)

Aliases: build heap proof, build heap O(n), heap construction analysis, bevis build heap, sum h / 2^h, heap analysis

Complexity: O(n) total

Notes: Few nodes are high; most are near the bottom where sifting is cheap. Contrast with n insertions: each up to O(log n) => O(n log n) bound (tight for sorted input).

```text
# A node of height h costs at most h swaps in siftDown.
# A heap with n nodes has at most ceil(n / 2^(h+1)) nodes of height h.
#
# total <= sum_{h=0}^{floor(log n)} ceil(n / 2^(h+1)) * O(h)
#        = O( n * sum_{h>=0} h / 2^h )
#        = O( n * 2 )          because sum_{h>=0} h / 2^h = 2
#        = O(n)
#
# n/2 leaves cost 0, n/4 nodes cost 1, n/8 nodes cost 2, ...
# insert-based build: depth-based, n/2 nodes cost log n each => Theta(n log n)
```

### Min-heap class (complete, C++) (`heap-class-min`)

Aliases: heap class, min heap implementation, priority queue implementation, heap struct, MinHeap, implement priority queue, hob klasse

Complexity: push O(log n), top O(1), pop O(log n), build from vector O(n), size/empty O(1); space O(n)

Notes: Self-contained: copy this when asked to implement a priority queue/heap. Store pairs or a struct with operator< for (priority, item).

```cpp
class MinHeap {
    std::vector<int> a;
    void siftUp(int i) {
        while (i > 0 && a[(i - 1) / 2] > a[i]) {
            std::swap(a[i], a[(i - 1) / 2]);
            i = (i - 1) / 2;
        }
    }
    void siftDown(int i) {
        int n = a.size();
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, s = i;
            if (l < n && a[l] < a[s]) s = l;
            if (r < n && a[r] < a[s]) s = r;
            if (s == i) break;
            std::swap(a[i], a[s]);
            i = s;
        }
    }
public:
    bool empty() const { return a.empty(); }
    int size() const { return a.size(); }
    int top() const { return a.at(0); }
    void push(int x) { a.push_back(x); siftUp(a.size() - 1); }
    int pop() {
        int mn = a.at(0);
        a[0] = a.back();
        a.pop_back();
        if (!a.empty()) siftDown(0);
        return mn;
    }
};
```

### Priority queue ADT (operations and costs, note) (`priority-queue-adt`)

Aliases: priority queue, prioritetskø, prioritetsko, PQ, pq adt, min priority queue, max priority queue, abstract priority queue

Complexity: binary heap: insert O(log n), min O(1), extractMin O(log n), decreaseKey O(log n), build O(n)

Notes: ADT: insert(x, priority), peek/min(), extractMin(), isEmpty(), size(); optional decreaseKey(item, newPriority), remove(item), merge. Used in Dijkstra, Prim, Huffman, event simulation, heapsort.

```text
# ADT PriorityQueue
#   insert(item, priority)
#   peek()           -> item with smallest priority (no removal)
#   extractMin()     -> remove and return it
#   isEmpty(), size()
#   decreaseKey(item, newPriority)     # optional, needs handle/index to the item
#
# implementation        insert     peek    extractMin   build from n   decreaseKey
# unsorted array/list   O(1)       O(n)    O(n)         O(n)           O(1) given handle
# sorted array          O(n)       O(1)    O(1)*        O(n log n)     O(n)           (* sorted descending, pop_back)
# sorted linked list    O(n)       O(1)    O(1)         O(n log n)     O(n)
# binary heap           O(log n)   O(1)    O(log n)     O(n)           O(log n)
# balanced BST          O(log n)   O(log n)  O(log n)   O(n log n)     O(log n)
# Fibonacci heap        O(1)       O(1)    O(log n) am. O(n)           O(1) amortised
```

### C++ std::priority_queue (max-heap, min-heap, comparator) (`std-priority-queue`)

Aliases: std::priority_queue, priority_queue, min heap c++, greater<int>, pq c++, prioritetskø c++, stl heap, make_heap push_heap pop_heap, dijkstra priority queue

Complexity: push O(log n), top O(1), pop O(log n), construct from range O(n)

Notes: Default is a MAX-heap. Min-heap: third template arg std::greater. Custom comparator: comp(a, b) true means a has LOWER priority (sinks below b). No decrease-key: push again, skip stale entries when popped.

```cpp
#include <queue>
#include <functional>

std::priority_queue<int> maxPQ;                                     // largest on top
std::priority_queue<int, std::vector<int>, std::greater<int>> minPQ;
minPQ.push(5); minPQ.push(1);
int smallest = minPQ.top();   minPQ.pop();                          // pop returns void
while (!minPQ.empty()) { /* ... */ }

// (distance, node) pairs: smallest distance first (Dijkstra / Prim)
using P = std::pair<int, int>;
std::priority_queue<P, std::vector<P>, std::greater<P>> pq;
pq.push({0, source});
auto [d, u] = pq.top();  pq.pop();
if (d > dist[u]) continue;                                          // stale entry

// custom comparator: lowest cost first
struct Task { int cost; std::string name; };
auto cmp = [](const Task& a, const Task& b) { return a.cost > b.cost; };
std::priority_queue<Task, std::vector<Task>, decltype(cmp)> tq(cmp);
```

### Heap: decrease-key / change-key (note) (`heap-decrease-key`)

Aliases: decrease key, decreaseKey, change priority, update priority, mindsk noegle, lazy deletion pq, increase key, heap update

Complexity: O(log n) given the index (sift-up for decrease in a min-heap, sift-down for increase); finding the item by value is O(n) unless you keep a position map

Notes: std::priority_queue has no decrease-key: push a new (smaller) entry and ignore stale ones when popped (lazy deletion), heap size grows up to O(E).

```text
function decreaseKey(A, i, newValue):      # min-heap, newValue <= A[i]
    if newValue > A[i]:
        error "new key is larger"
    A[i] = newValue
    siftUp(A, i)

function changeKey(A, i, newValue, n):     # either direction
    old = A[i]
    A[i] = newValue
    if newValue < old: siftUp(A, i)
    else: siftDown(A, i, n)

# keep pos[item] = index in A, update it on every swap, to find items in O(1)
```

### d-ary heap (note) (`d-ary-heap-note`)

Aliases: d-ary heap, d-aer hob, ternary heap, 4-ary heap, d-heap, wider heap, d-ary

Complexity: height log_d n; insert/siftUp O(log_d n); extractMin/siftDown O(d * log_d n)

Notes: Wide heaps favour many insert/decrease-key operations (Prim/Dijkstra on dense graphs: choose d ~ m/n) and are more cache-friendly. d = 2 is the binary heap.

```text
# 0-based d-ary heap
parent(i)   = (i - 1) div d
child(i, c) = d * i + c + 1          # c = 0 .. d-1
# siftDown: compare the node with all d children (d comparisons per level)
# siftUp:   one comparison per level
# Dijkstra with d-ary heap: O(E log_d V + V * d * log_d V), best at d = max(2, E/V)
```

### Heap vs sorted array vs unsorted array (note) (`heap-vs-array-costs`)

Aliases: heap vs array, heap versus sorted array, which priority queue implementation, pq comparison, heap sammenligning, sorted vs unsorted, choose data structure for min

Complexity: see table

Notes: Heap = balanced compromise: both insert and extractMin O(log n). Use unsorted for many inserts + few extracts, sorted for the reverse. A heap does NOT support efficient search or ordered iteration (O(n)).

```text
#                 insert     findMin   extractMin   search(x)   build n items
# unsorted array  O(1)       O(n)      O(n)         O(n)        O(n)
# sorted array    O(n)       O(1)      O(1) or O(n) O(log n)    O(n log n)
#                                      (O(1) if min is at the end, else shift)
# binary heap     O(log n)   O(1)      O(log n)     O(n)        O(n)
#
# n inserts + n extractMin:
#   unsorted O(n^2)   sorted O(n^2)   heap O(n log n)  (= heapsort)
```

### k largest elements using a heap (`heap-top-k`)

Aliases: top k, k largest, k stoerste, k største, kth largest, k smallest elements, keep k best, streaming top k

Complexity: O(n log k) time, O(k) space; vs sorting O(n log n)

Notes: Keep a MIN-heap of size k: the root is the smallest of the current top k, replace it if a new element is bigger. For k smallest use a max-heap. For n < k just returns everything.

```text
function kLargest(A, k):
    H = empty min-heap
    for x in A:
        if size(H) < k:
            H.insert(x)
        else if x > H.peek():
            H.extractMin()
            H.insert(x)
    return H            # contains the k largest, unordered
```

## trees

### Tree terminology (height, depth, full/complete/perfect/balanced) (`tree-terminology`)

Aliases: tree definitions, tree vocabulary, træ begreber, træterminologi, height of tree, højde af træ, depth, dybde, level, niveau, full binary tree, complete binary tree, perfect binary tree, balanced tree, balanceret træ, leaf, blad, root, rod, interior node, indre knude

Complexity: perfect tree: n = 2^(h+1) - 1 nodes; min height of n nodes = floor(log2 n); max height = n - 1

Notes: Exam definition: height = number of EDGES on the longest path root->leaf (single node = 0, empty tree = -1). Always state which convention you use.

```text
root          : node without parent
leaf          : node without children
interior node : node with >= 1 child
depth(v)      : edges from root to v (root = 0)
level(d)      : all nodes with depth d
height(v)     : edges on longest path v -> leaf (leaf = 0)
height(tree)  : height(root);  empty tree = -1
degree(v)     : number of children
binary tree   : every node has <= 2 children (left, right)
full          : every node has 0 or 2 children
perfect       : full AND all leaves on the same level, n = 2^(h+1) - 1
complete      : all levels full except maybe last, last filled left to right (heap shape)
balanced      : height O(log n); AVL: |h(left) - h(right)| <= 1 at EVERY node
degenerate    : every node has <= 1 child (a linked list), h = n - 1
```

### Binary tree node struct (`tree-node-struct`)

Aliases: binary node, treenode, binary tree node, binær knude, knude struktur, BinaryNode, node struct

Complexity: space O(n) for n nodes

Notes: Initialise children to null/nullptr. Add height field for AVL, parent pointer only if needed (successor without searching from root).

```text
Node:
    key
    left   = null
    right  = null
```

### Tree traversals: preorder, inorder, postorder (recursive) (`tree-traversals-recursive`)

Aliases: preorder, inorder, postorder, in-order, pre-order, post-order, traversal, gennemløb, træ gennemløb, dybde først træ, depth first tree traversal, visit order

Complexity: time O(n); extra space O(h) call stack (O(n) worst case for degenerate tree)

Notes: Preorder = node, L, R. Inorder = L, node, R (sorted order in a BST). Postorder = L, R, node (children before parent: delete tree, height, evaluate expression).

```text
function preorder(t):
    if t == null: return
    visit(t)
    preorder(t.left)
    preorder(t.right)

function inorder(t):
    if t == null: return
    inorder(t.left)
    visit(t)
    inorder(t.right)

function postorder(t):
    if t == null: return
    postorder(t.left)
    postorder(t.right)
    visit(t)
```

### Inorder and preorder traversal with explicit stack (`tree-traversals-iterative`)

Aliases: iterative inorder, iterative traversal, stack traversal, non-recursive traversal, iterativt gennemløb, iterativ inorder, stak

Complexity: time O(n); extra space O(h)

Notes: Inorder: go left as far as possible, pop, visit, go right. Preorder: pop, visit, push right THEN left. Avoids stack overflow on deep trees.

```text
function inorderIter(root):
    S = empty stack
    cur = root
    while cur != null or S is not empty:
        while cur != null:
            S.push(cur)
            cur = cur.left
        cur = S.pop()
        visit(cur)
        cur = cur.right

function preorderIter(root):
    if root == null: return
    S = stack containing root
    while S is not empty:
        t = S.pop()
        visit(t)
        if t.right != null: S.push(t.right)
        if t.left != null:  S.push(t.left)
```

### Level-order traversal (BFS on a tree) (`tree-level-order`)

Aliases: level order, breadth first tree, bredde først træ, niveau gennemløb, BFS tree, queue traversal, kø

Complexity: time O(n); extra space O(w), w = max width (up to O(n))

Notes: Uses a queue. To process level by level, take size = Q.size() at the start of each round.

```text
function levelOrder(root):
    if root == null: return
    Q = queue containing root
    while Q is not empty:
        t = Q.dequeue()
        visit(t)
        if t.left != null:  Q.enqueue(t.left)
        if t.right != null: Q.enqueue(t.right)
```

### BST insert (`bst-insert`)

Aliases: binary search tree insert, binært søgetræ indsæt, BST insertion, indsættelse, add to bst, tree insert

Complexity: avg O(log n) (random order), worst O(n) (sorted input -> degenerate); best O(1) into empty tree

Notes: Parameter by reference (Node*&) so the new node is linked in. Duplicates ignored here. The insertion ORDER decides the shape; first key is the root.

```text
function insert(t, x):            # returns new subtree root
    if t == null:
        return new Node(x)
    if x < t.key:
        t.left = insert(t.left, x)
    else if x > t.key:
        t.right = insert(t.right, x)
    return t
```

### BST search / contains (`bst-find`)

Aliases: binary search tree find, bst search, binært søgetræ søg, lookup, contains, opslag, find in tree

Complexity: avg O(log n), worst O(h) = O(n) for degenerate tree; best O(1); space O(1) iterative

Notes: Cost is the height h, not n. Iterative version needs no stack.

```text
function find(t, x):
    while t != null:
        if x < t.key:
            t = t.left
        else if x > t.key:
            t = t.right
        else:
            return t
    return null
```

### BST findMin / findMax (`bst-min-max`)

Aliases: minimum in bst, maximum in bst, smallest, largest, mindste, største, leftmost, rightmost, findMin, findMax

Complexity: O(h): avg O(log n), worst O(n); space O(1)

Notes: Min = follow left until null; max = follow right. Needed by bst-delete (inorder successor = findMin of right subtree).

```text
function findMin(t):
    if t == null: return null
    while t.left != null:
        t = t.left
    return t

function findMax(t):
    if t == null: return null
    while t.right != null:
        t = t.right
    return t
```

### BST inorder successor / predecessor (no parent pointers) (`bst-successor`)

Aliases: successor, predecessor, efterfølger, forgænger, inorder successor, next larger key, næste større

Complexity: O(h): avg O(log n), worst O(n); space O(1)

Notes: Successor = smallest key strictly greater than x. If node has right subtree it is findMin(right); else the lowest ancestor where we went left. Predecessor is the mirror image.

```text
function successor(root, x):
    s = null
    t = root
    while t != null:
        if x < t.key:
            s = t
            t = t.left
        else:
            t = t.right
    return s

function predecessor(root, x):
    p = null
    t = root
    while t != null:
        if x > t.key:
            p = t
            t = t.right
        else:
            t = t.left
    return p
```

### BST delete (leaf, one child, two children) (`bst-delete`)

Aliases: binary search tree remove, bst remove, slet fra træ, slet knude, fjern knude, delete node, remove node bst, two children, to børn, inorder successor replacement

Complexity: avg O(log n), worst O(n) (findMin + recursive delete: still one root-to-leaf path); space O(h) recursion

Notes: Leaf: remove. One child: replace node by its child. Two children: copy key of inorder successor (findMin(right)) - or predecessor (findMax(left)) - into node, then delete that key from the subtree (it has <= 1 child). needs: bst-min-max. Matches the lecture remove() cases 1-5.

```text
function remove(t, x):            # returns new subtree root
    if t == null: return null                     # case 1: not found
    if x < t.key:
        t.left = remove(t.left, x)                # case 2
    else if x > t.key:
        t.right = remove(t.right, x)              # case 3
    else if t.left != null and t.right != null:   # case 4: two children
        t.key = findMin(t.right).key
        t.right = remove(t.right, t.key)
    else:                                         # case 5: 0 or 1 child
        if t.left != null: return t.left
        return t.right                            # may be null (leaf)
    return t
```

### Tree height (edges) and depth (`bst-height`)

Aliases: height of tree, højde, depth of node, dybde, tree height recursion, compute height, max depth

Complexity: time O(n) (visits every node); space O(h)

Notes: Convention from the exams: height counts EDGES, so empty tree = -1, single node = 0. With node-counting convention return 0 for null instead.

```text
function height(t):
    if t == null: return -1
    return 1 + max(height(t.left), height(t.right))
```

### Count nodes / leaves / sum in a tree (`tree-count-nodes`)

Aliases: size of tree, number of nodes, antal knuder, count leaves, antal blade, tree size, recursive count

Complexity: time O(n); space O(h)

Notes: Typical postorder recursion: answer = combine(answer(left), answer(right)) + own contribution. Same shape for sum, max, contains.

```text
function countNodes(t):
    if t == null: return 0
    return 1 + countNodes(t.left) + countNodes(t.right)

function countLeaves(t):
    if t == null: return 0
    if t.left == null and t.right == null: return 1
    return countLeaves(t.left) + countLeaves(t.right)
```

### Check whether a binary tree is a BST (`bst-is-valid`)

Aliases: validate bst, is bst, isBST, er søgetræ, bst property check, verify binary search tree, valid bst

Complexity: time O(n); space O(h)

Notes: Common mistake: only comparing a node with its direct children. Pass (lo, hi) bounds down. Alternative: inorder traversal must be strictly increasing. Unique keys assumed (use <= / >= if duplicates allowed on one side).

```text
function isBST(t, lo, hi):        # call isBST(root, -inf, +inf)
    if t == null: return true
    if t.key <= lo or t.key >= hi: return false
    return isBST(t.left, lo, t.key) and isBST(t.right, t.key, hi)
```

### Build a BST from a sequence (worked example, order decides shape) (`bst-build-order`)

Aliases: construct bst, draw bst, insert sequence, degenerate tree, skewed tree, worst case bst, opbyg søgetræ, tegn træ, indsættelsesrækkefølge, insertion order, forcing tree shape

Complexity: balanced: height ~ log2 n; sorted input: height n - 1, ops O(n); n inserts: avg O(n log n), worst O(n^2)

Notes: Insert left to right; first element is the root; each key goes left if smaller, right if larger. Sorted (or reverse sorted) input gives a degenerate tree. To force a shape: root first, then each chain in the direction wanted (descending for left chain, ascending for right chain).

```text
Exam 2026: insert [42, 15, 68, 8, 30, 20, 25]
            42
          /    \
        15      68
       /  \
      8    30
          /
        20
          \
           25
height = 4 (path 42-15-30-20-25).   Absolute worst case: height = n - 1 (degenerate, = linked list).

Force "left of root only left children, right of root only right children":
    42, 68, 30, 25, 20, 15, 8     (left chain 42>30>25>20>15>8 descending; 68 is the only right key)
Strictly right-leaning tree (re-exam, no left children): any ascending order, e.g. 15, 25, 35, 50, 65, 75, 85.
Perfect/min-height tree from sorted keys: insert middle first, then middles of the halves (50 25 75 15 35 65 85).

Delete 15 (two children: 8 and 30) in the first tree:
    successor = findMin(right subtree) = 20 (it has right child 25)
    copy 20 into node; remove old 20 -> 30.left = 25
    result: 42 -> (20 -> (8, 30 -> (25, -)), 68)
    predecessor variant: 8 replaces 15, leaf 8 removed.
```

### AVL tree: height, balance factor, when to rotate (`avl-balance-factor`)

Aliases: AVL, AVL tree, avl træ, balance factor, balancefaktor, self-balancing tree, selvbalancerende, height balanced, update height, rebalance

Complexity: height always O(log n) (<= 1.44 log2 n); find/insert/delete O(log n)

Notes: Invariant: at every node |h(left) - h(right)| <= 1, h(null) = -1. After insert/delete go back up and fix the FIRST unbalanced node. Insert: at most ONE rotation (single or double) restores balance. Delete: may need a rotation at every level up to the root (O(log n)).

```text
function height(n):  return -1 if n == null else n.height
function update(n):  n.height = 1 + max(height(n.left), height(n.right))
function balance(n): return height(n.left) - height(n.right)

Case table (n = lowest unbalanced node):
    balance(n) > 1  and balance(n.left)  >= 0 :  LL  -> rotateRight(n)
    balance(n) > 1  and balance(n.left)  <  0 :  LR  -> rotateLeft(n.left), rotateRight(n)
    balance(n) < -1 and balance(n.right) <= 0 :  RR  -> rotateLeft(n)
    balance(n) < -1 and balance(n.right) >  0 :  RL  -> rotateRight(n.right), rotateLeft(n)
```

### AVL rotations: single (LL, RR) and double (LR, RL) (`avl-rotations`)

Aliases: rotate left, rotate right, single rotation, double rotation, enkelt rotation, dobbelt rotation, LL rotation, RR rotation, LR rotation, RL rotation, left-right, right-left, tree rotation

Complexity: each rotation O(1)

Notes: LL (left-left heavy) = rotateRight(n). RR = rotateLeft(n). LR = rotateLeft(n.left) then rotateRight(n). RL = rotateRight(n.right) then rotateLeft(n). Rotations preserve the BST inorder order. Update heights bottom-up (old root first). needs: avl-balance-factor.

```text
function rotateRight(y):          # LL case, y = unbalanced node
    x = y.left
    y.left = x.right
    x.right = y
    update(y)
    update(x)
    return x                      # new subtree root

function rotateLeft(x):           # RR case
    y = x.right
    x.right = y.left
    y.left = x
    update(x)
    update(y)
    return y

function rotateLeftRight(n):      # LR case
    n.left = rotateLeft(n.left)
    return rotateRight(n)

function rotateRightLeft(n):      # RL case
    n.right = rotateRight(n.right)
    return rotateLeft(n)
```

### AVL insert with rebalancing (`avl-insert`)

Aliases: avl insertion, avl tilføj, insert into avl, avl indsæt, balance tree after insert, rebalance

Complexity: O(log n) worst case; at most one single/double rotation per insert

Notes: Insert like a BST, then on the way back up call rebalance(). needs: avl-rotations, avl-balance-factor. Exam 2025: max ONE rotation (single or double) after an insert.

```text
function rebalance(n):
    update(n)
    if balance(n) > 1:
        if balance(n.left) < 0: n.left = rotateLeft(n.left)     # LR -> LL
        return rotateRight(n)
    if balance(n) < -1:
        if balance(n.right) > 0: n.right = rotateRight(n.right) # RL -> RR
        return rotateLeft(n)
    return n

function insert(n, x):
    if n == null: return new Node(x)      # height 0
    if x < n.key:   n.left  = insert(n.left, x)
    else if x > n.key: n.right = insert(n.right, x)
    else: return n                         # duplicate
    return rebalance(n)
```

### AVL delete (notes + code) (`avl-delete`)

Aliases: avl remove, avl slet, delete from avl, avl deletion, rebalance after delete

Complexity: O(log n); may need up to O(log n) rotations (one per level)

Notes: Delete as in a BST (two children: copy inorder successor, delete it from right subtree), then rebalance at EVERY node on the way back up. Tie (balance of heavy child == 0) -> single rotation. needs: avl-insert (rebalance), bst-min-max.

```text
function remove(n, x):
    if n == null: return null
    if x < n.key:   n.left  = remove(n.left, x)
    else if x > n.key: n.right = remove(n.right, x)
    else:
        if n.left == null:  return n.right
        if n.right == null: return n.left
        n.key = findMin(n.right).key
        n.right = remove(n.right, n.key)
    return rebalance(n)
```

### Left-child right-sibling representation (n-ary tree as binary tree) (`left-child-right-sibling`)

Aliases: LCRS, first child next sibling, n-ary tree, general tree, generelt træ, venstre barn højre søskende, multiway tree, tree with many children

Complexity: space O(n); visit all children of v: O(deg(v)); traversal O(n)

Notes: Every node gets exactly 2 pointers regardless of its number of children. Preorder of the LCRS binary tree = preorder of the original tree; the right pointer is NOT a child edge but a sibling edge.

```text
Node:
    value
    firstChild  = null      # = left
    nextSibling = null      # = right

function addChild(parent, c):
    c.nextSibling = parent.firstChild
    parent.firstChild = c

function countNodes(t):             # works on the whole sibling chain
    if t == null: return 0
    return 1 + countNodes(t.firstChild) + countNodes(t.nextSibling)

function forEachChild(v):
    c = v.firstChild
    while c != null:
        visit(c)
        c = c.nextSibling
```

### Rebuild a binary tree from preorder + inorder (`tree-from-preorder-inorder`)

Aliases: reconstruct tree, construct tree from traversals, genopbyg træ, preorder and inorder, tree from traversal, build tree from traversals

Complexity: O(n) with a hash map key->inorder index (O(n^2) with linear search); space O(n)

Notes: Preorder's first element is the root; its position in inorder splits left/right subtree (left size = k). Needs distinct keys. Preorder alone (or inorder alone) does NOT determine the tree; preorder+postorder does not either unless the tree is full. Postorder variant: root = LAST element.

```text
function build(pre, preLo, inLo, inHi):     # inorder range [inLo, inHi]
    if inLo > inHi: return null
    root = new Node(pre[preLo])
    k = index of pre[preLo] in inorder      # position in inorder
    leftSize = k - inLo
    root.left  = build(pre, preLo + 1,            inLo,  k - 1)
    root.right = build(pre, preLo + 1 + leftSize, k + 1, inHi)
    return root
```

## graphs

### Graph representations: adjacency list vs matrix vs edge list (`graph-representations`)

Aliases: adjacency list, adjacency matrix, edge list, nabolisteliste, nabomatrix, naboskabsmatrix, naboliste, kantliste, graph data structure, graf repræsentation, sparse graph, dense graph

Complexity: list: space O(V+E), edge test O(deg), iterate neighbours O(deg). matrix: space O(V^2), edge test O(1), iterate neighbours O(V). edge list: space O(E), edge test O(E)

Notes: Sparse graph (E ~ V, maps, roads, grids): list. Dense (E ~ V^2) or constant-time edge queries/Floyd-Warshall: matrix. Undirected: store each edge in both directions. Justify choice with V and E (exam: maps are sparse -> list).

```text
Adjacency list:   adj[u] = list of (v, weight)          space O(V + E)
Adjacency matrix: M[u][v] = weight, or INF / 0 if none  space O(V^2)
Edge list:        list of (u, v, weight)                space O(E)   (Kruskal, Bellman-Ford)

                      list        matrix     edge list
add edge              O(1)        O(1)       O(1)
has edge (u,v)?       O(deg u)    O(1)       O(E)
neighbours of u       O(deg u)    O(V)       O(E)
remove edge           O(deg u)    O(1)       O(E)
traverse all (BFS)    O(V + E)    O(V^2)     -
```

### Breadth-first search (distance + parent) (`bfs`)

Aliases: BFS, breadth first search, bredde først søgning, bredde-først, level by level, shortest path unweighted, korteste vej uvægtet, queue graph search

Complexity: O(V + E) with adjacency list (O(V^2) with matrix); space O(V)

Notes: Finds shortest paths in NUMBER OF EDGES (unweighted graph). Mark visited when ENQUEUEING, not when dequeuing. Unreached vertices keep dist = INF. Matches the re-exam BFS.

```text
function BFS(G, source):
    for each vertex v in G.V:
        visited[v] = false
        dist[v] = INF
        prev[v] = null
    dist[source] = 0
    visited[source] = true
    Q = queue containing source
    while Q is not empty:
        u = Q.dequeue()
        for each v adjacent to u:
            if not visited[v]:
                visited[v] = true
                dist[v] = dist[u] + 1
                prev[v] = u
                Q.enqueue(v)
    return (dist, prev)
```

### Reconstruct path from prev[] array (`path-reconstruction`)

Aliases: reconstruct path, path from predecessor, rekonstruer sti, gendan vej, backtrack path, prev array, predecessor array, shortest path output

Complexity: O(length of path) <= O(V)

Notes: Walk from target back to source via prev, then reverse. If prev[target] == null and target != source there is no path. Works for BFS, Dijkstra, A*, Bellman-Ford.

```text
function buildPath(prev, source, target):
    path = empty list
    v = target
    while v != null:
        path.append(v)
        v = prev[v]
    reverse(path)
    if path is empty or path[0] != source:
        return EMPTY                 # unreachable
    return path
```

### Depth-first search (recursive) (`dfs-recursive`)

Aliases: DFS, depth first search, dybde først søgning, dybde-først, recursive graph traversal, rekursiv grafsøgning, reachability, nåbarhed

Complexity: O(V + E) with adjacency list; space O(V) (recursion depth up to V)

Notes: Use for reachability, components, cycle detection, topological sort. NOT shortest paths. Deep graphs can overflow the call stack -> use iterative version.

```text
function DFS(G, source):
    for each vertex v: visited[v] = false
    explore(source)

function explore(u):
    visited[u] = true
    visit(u)                              # preorder action
    for each v adjacent to u:
        if not visited[v]:
            explore(v)
    # postorder action here (finish time)
```

### Depth-first search (iterative, explicit stack) (`dfs-iterative`)

Aliases: iterative dfs, dfs with stack, dfs stak, iterativ dybde først, non-recursive dfs

Complexity: O(V + E); space O(V + E) worst case (vertices can be pushed several times)

Notes: Mark visited when POPPED so a vertex pushed twice is handled once. Visit order can differ from the recursive version (neighbours come out reversed). Replace stack by queue and you get BFS-like behaviour.

```text
function DFSiter(G, source):
    for each vertex v: visited[v] = false
    S = stack containing source
    while S is not empty:
        u = S.pop()
        if visited[u]: continue
        visited[u] = true
        visit(u)
        for each v adjacent to u:
            if not visited[v]:
                S.push(v)
```

### Connected components (undirected graph) (`connected-components`)

Aliases: components, connected, sammenhængskomponenter, sammenhængende, is graph connected, er grafen sammenhængende, number of components, islands

Complexity: O(V + E)

Notes: Graph is connected iff the count is 1 (one BFS/DFS from any vertex reaches all V). For DIRECTED graphs this gives weak components only; strongly connected components need Kosaraju/Tarjan. needs: dfs-recursive.

```text
function components(G):
    for each vertex v: comp[v] = -1
    count = 0
    for each vertex v in G.V:
        if comp[v] == -1:
            label(v, count)
            count = count + 1
    return (count, comp)

function label(u, c):
    comp[u] = c
    for each v adjacent to u:
        if comp[v] == -1: label(v, c)
```

### Cycle detection in an undirected graph (`cycle-undirected`)

Aliases: detect cycle undirected, find cycle, har grafen en cyklus, cyklus uorienteret, is a tree, er et træ, forest check, acyclic

Complexity: O(V + E) (a graph with >= V edges in one component must have a cycle)

Notes: DFS: a visited neighbour that is not the parent => cycle. Compare edges, not vertices, if multi-edges exist (assume simple graph). Tree check: connected AND E == V - 1. Alternative: union-find, edge joining same set => cycle.

```text
function hasCycle(G):
    for each vertex v: visited[v] = false
    for each vertex s in G.V:
        if not visited[s] and dfs(s, null): return true
    return false

function dfs(u, parent):
    visited[u] = true
    for each v adjacent to u:
        if not visited[v]:
            if dfs(v, u): return true
        else if v != parent:
            return true
    return false
```

### Cycle detection in a directed graph (recursion stack / colours) (`cycle-directed`)

Aliases: directed cycle, isCyclic, recStack, cyklus orienteret, DAG check, is dag, back edge, tilbagekant, deadlock detection

Complexity: O(V + E) with adjacency list (O(V^2) with matrix as in exam 2024)

Notes: A cycle exists iff DFS finds a BACK edge: an edge to a vertex still on the recursion stack (grey). Visited-but-finished (black) is fine (cross/forward edge). Loop over ALL start vertices for disconnected graphs (exam 2024 Q2.4). Meaning of a cycle in a follower graph: a post can circulate forever.

```text
function isCyclic(G):
    for each vertex v: state[v] = WHITE
    for each vertex v in G.V:
        if state[v] == WHITE and visit(v): return true
    return false

function visit(u):
    state[u] = GREY                      # on recursion stack
    for each v adjacent to u:
        if state[v] == GREY: return true
        if state[v] == WHITE and visit(v): return true
    state[u] = BLACK                     # finished
    return false
```

### Topological sort (DFS, reverse postorder) (`topological-sort-dfs`)

Aliases: topological sort, topologisk sortering, toposort, topo sort, DAG ordering, dependency order, build order, afhængighedsrækkefølge, reverse postorder

Complexity: O(V + E)

Notes: Only for DAGs (directed acyclic). Push vertex AFTER all its descendants are done; reverse the list. If a back edge is found there is a cycle and no topological order exists. Order is not unique.

```text
function topoSort(G):
    for each vertex v: state[v] = WHITE
    order = empty list
    for each vertex v in G.V:
        if state[v] == WHITE:
            if not dfs(v, order): return CYCLE
    reverse(order)
    return order

function dfs(u, order):
    state[u] = GREY
    for each v adjacent to u:
        if state[v] == GREY: return false
        if state[v] == WHITE and not dfs(v, order): return false
    state[u] = BLACK
    order.append(u)                      # postorder
    return true
```

### Topological sort (Kahn, in-degree queue) (`topological-sort-kahn`)

Aliases: kahn, kahn's algorithm, in-degree topological sort, indgrad, topological order queue, course prerequisites, task scheduling

Complexity: O(V + E)

Notes: Repeatedly remove vertices with in-degree 0. If fewer than V vertices were output, the graph has a cycle. Using a priority queue instead of a queue gives the lexicographically smallest order (then O((V+E) log V)).

```text
function kahn(G):
    for each vertex v: indeg[v] = 0
    for each edge (u, v): indeg[v] = indeg[v] + 1
    Q = queue of all v with indeg[v] == 0
    order = empty list
    while Q is not empty:
        u = Q.dequeue()
        order.append(u)
        for each v adjacent to u:
            indeg[v] = indeg[v] - 1
            if indeg[v] == 0: Q.enqueue(v)
    if length(order) < V: return CYCLE
    return order
```

### Dijkstra's algorithm (priority queue) (`dijkstra`)

Aliases: dijkstra, shortest path weighted, korteste vej, single source shortest path, SSSP, priority queue shortest path, prioritetskø, vægtet korteste vej

Complexity: O((V + E) log V) with binary heap; O(V^2) with array; O(E + V log V) with Fibonacci heap; space O(V)

Notes: REQUIRES non-negative weights: a finalised vertex is never improved; a negative edge could lower it later (use Bellman-Ford). Greedy: extract smallest tentative dist. Lazy-deletion version below skips stale entries instead of decrease_priority.

```text
function Dijkstra(G, source):
    for each vertex v: dist[v] = INF; prev[v] = null
    dist[source] = 0
    Q = priority queue with (0, source)
    while Q is not empty:
        (d, u) = Q.extract_min()
        if d > dist[u]: continue              # stale entry
        for each arc (u, v) with weight w:
            alt = dist[u] + w
            if alt < dist[v]:
                dist[v] = alt
                prev[v] = u
                Q.insert((alt, v))            # or decrease_priority(v, alt)
    return (dist, prev)
```

### Dijkstra O(V^2) (no heap, adjacency matrix) (`dijkstra-array`)

Aliases: simple dijkstra, dijkstra matrix, dijkstra array, dijkstra uden heap, O(V^2) dijkstra, dense graph dijkstra

Complexity: O(V^2); space O(V)

Notes: Best for dense graphs (E ~ V^2) where heap overhead does not pay off. Same idea as O(V^2) Prim, but the key is the distance from the SOURCE, not from the tree.

```text
function DijkstraArray(W, source, n):     # W[u][v] = weight or INF
    for v = 0 to n - 1: dist[v] = INF; prev[v] = null; done[v] = false
    dist[source] = 0
    for k = 1 to n:
        u = unfinished vertex with smallest dist[u]
        if u does not exist or dist[u] == INF: break
        done[u] = true
        for v = 0 to n - 1:
            if not done[v] and W[u][v] != INF and dist[u] + W[u][v] < dist[v]:
                dist[v] = dist[u] + W[u][v]
                prev[v] = u
    return (dist, prev)
```

### Bellman-Ford (negative weights, negative cycle detection) (`bellman-ford`)

Aliases: bellman ford, negative edges, negative weights, negative cycle, negative kanter, negativ cyklus, relaxation, edge relaxation, shortest path negative

Complexity: O(V * E); space O(V)

Notes: Relax every edge V-1 times; a V-th pass that still improves something proves a reachable negative cycle (shortest path undefined). Early exit if a pass changes nothing. Undirected negative edge = negative cycle.

```text
function BellmanFord(G, source):
    for each vertex v: dist[v] = INF; prev[v] = null
    dist[source] = 0
    for i = 1 to V - 1:
        changed = false
        for each edge (u, v, w):
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                changed = true
        if not changed: break
    for each edge (u, v, w):
        if dist[u] != INF and dist[u] + w < dist[v]:
            return NEGATIVE_CYCLE
    return (dist, prev)
```

### A* search (open/closed set, f = g + h) (`astar`)

Aliases: a star, a-star, A*, astar, heuristic search, heuristisk søgning, best first, informed search, pathfinding, open set, closed set, f g h

Complexity: worst O(E log V) like Dijkstra (exponential in depth with a bad heuristic: O(b^d)); with a good heuristic far fewer vertices expanded; space O(V)

Notes: f(n) = g(n) + h(n): cost so far + estimate to goal. h admissible (never overestimates) => optimal path. h consistent (h(u) <= w(u,v) + h(v)) => each vertex expanded once (closed set safe). h = 0 gives Dijkstra; h perfect gives a straight line. Needs a goal and a meaningful heuristic (coordinates).

```text
function AStar(G, start, goal, h):
    for each vertex v: g[v] = INF; prev[v] = null
    g[start] = 0
    open = priority queue with (h(start), 0, start)     # ordered by f = g + h
    while open is not empty:
        (f, gu, u) = open.extract_min()
        if gu > g[u]: continue                          # stale entry
        if u == goal: return (buildPath(prev, start, goal), g[goal])
        for each arc (u, v) with weight w:
            alt = g[u] + w
            if alt < g[v]:                              # better route (re-open if needed)
                g[v] = alt
                prev[v] = u
                open.insert((alt + h(v), alt, v))
    return FAILURE                                      # goal unreachable
```

### A* on a grid: neighbours (4/8) and heuristics (Manhattan, Euclid, Chebyshev) (`astar-grid-heuristics`)

Aliases: manhattan distance, euclidean distance, chebyshev distance, octile, grid heuristic, heuristik gitter, 4-connected, 8-connected, diagonal movement, grid neighbours, gitter naboer

Complexity: heuristic O(1); grid with R x C cells: V = RC, E <= 8V

Notes: Pick h that never overestimates for YOUR movement rules: 4-neighbour, cost 1 -> Manhattan. 8-neighbour, all moves cost 1 -> Chebyshev; diagonal cost sqrt2 -> octile (or Euclid, weaker but admissible). Euclid is admissible for any movement but expands more. Obstacles only make real cost larger, so all stay admissible.

```text
dx = |x1 - x2|;  dy = |y1 - y2|
Manhattan (4 dirs, cost 1):          h = dx + dy
Euclid    (any direction):           h = sqrt(dx^2 + dy^2)
Chebyshev (8 dirs, all cost 1):      h = max(dx, dy)
Octile    (8 dirs, diag = sqrt2):    h = (dx + dy) + (sqrt2 - 2) * min(dx, dy)

4 neighbours: (x+1,y) (x-1,y) (x,y+1) (x,y-1)
8 neighbours: all (x+i, y+j), i,j in {-1,0,1}, not both 0
valid(nx, ny): 0 <= nx < W and 0 <= ny < H and grid[ny][nx] is not a wall
step cost: 1 for straight, sqrt2 for diagonal (or 1 if Chebyshev model)
```

### Shortest path on a grid with BFS (`grid-bfs`)

Aliases: grid pathfinding, maze solver, labyrint, gitter korteste vej, grid bfs, flood fill, 2d grid, robot grid, shortest path in maze

Complexity: O(R * C) time and space

Notes: Every free cell is a vertex, each of the 4 (or 8) neighbours an edge of weight 1; the graph is implicit, no adjacency list needed. Weighted terrain -> Dijkstra / A*. Check bounds BEFORE indexing.

```text
function gridBFS(grid, R, C, start, goal):
    dist[r][c] = -1 for all cells
    dist[start] = 0
    Q = queue containing start
    while Q is not empty:
        (r, c) = Q.dequeue()
        if (r, c) == goal: return dist[r][c]
        for (dr, dc) in [(1,0), (-1,0), (0,1), (0,-1)]:
            nr = r + dr;  nc = c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] is free and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                Q.enqueue((nr, nc))
    return -1                                    # unreachable
```

### Floyd-Warshall (all-pairs shortest paths) (`floyd-warshall`)

Aliases: floyd warshall, all pairs shortest path, APSP, alle par korteste veje, distance matrix, transitive closure, afstandsmatrix

Complexity: time O(V^3); space O(V^2)

Notes: k must be the OUTER loop. dist initialised from the weight matrix (0 on diagonal, INF if no edge). Handles negative edges (not negative cycles: dist[i][i] < 0 reveals one). Alternative: Dijkstra from every vertex, O(V (V+E) log V), better for sparse graphs. Exam 2024 Jan: meter data-loss matrix -> best collection point = row with smallest sum.

```text
function FloydWarshall(W, n):
    d = copy of W                # d[i][i] = 0, d[i][j] = INF if no edge
    for k = 0 to n - 1:
        for i = 0 to n - 1:
            for j = 0 to n - 1:
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d

function bestCollector(d, n):    # vertex with smallest total distance to others
    best = argmin over i of (sum over j of d[j][i])     # use d[i][j] if data flows out of i
```

### Bidirectional BFS (re-exam 2026, level by level) (`bidirectional-bfs`)

Aliases: bidirectional search, two-way bfs, tovejs søgning, meet in the middle bfs, BidirectionalBFS, search from both ends

Complexity: O(b^(d/2)) vertices discovered vs O(b^d) for plain BFS; worst case still O(V + E)

Notes: Expand ONE FULL LEVEL from source, then one full level from target, THEN test for a meeting vertex; pick the meeting vertex with minimum distS + distT (stopping at the first touching vertex mid-level can give a longer path). source == target -> path [source]. JoinPaths(meeting, prevS, prevT) = path source->meeting via prevS + meeting->target via prevT reversed.

```text
function BidirectionalBFS(G, source, target):
    if source == target: return [source]
    distS[all] = INF;  distT[all] = INF;  prevS[all] = null;  prevT[all] = null
    distS[source] = 0;  distT[target] = 0
    QS = queue with source;  QT = queue with target
    while QS is not empty and QT is not empty:
        expandLevel(QS, distS, prevS)
        expandLevel(QT, distT, prevT)
        best = null
        for each vertex v:
            if distS[v] < INF and distT[v] < INF:
                if best == null or distS[v] + distT[v] < distS[best] + distT[best]:
                    best = v
        if best != null: return JoinPaths(best, prevS, prevT)
    return EMPTY

function expandLevel(Q, dist, prev):
    for i = 1 to Q.size():                # exactly the current level
        u = Q.dequeue()
        for each v adjacent to u:
            if dist[v] == INF:
                dist[v] = dist[u] + 1
                prev[v] = u
                Q.enqueue(v)
```

### Visit several goals: nearest-goal greedy with Dijkstra (exam 2026 Q4d) (`multi-goal-dijkstra`)

Aliases: multiple goals, delivery robot, traveling salesman heuristic, TSP nearest neighbour, nearest neighbour heuristic, flere mål, visit all goals, DeliverToMultipleGoals, approximate tsp, travelling salesman

Complexity: g Dijkstra runs: O(g (V + E) log V); result not optimal (NP-hard problem, nearest neighbour is a heuristic)

Notes: Exam allows an approximate answer. From the current position repeatedly Dijkstra to every remaining goal (or one run from current node, read all dist), go to the closest, append path, repeat. Better: precompute pairwise goal distances then 2-opt, or exact DP over subsets O(2^g g^2) for tiny g. Handle unreachable goals (skip/report).

```text
function DeliverToMultipleGoals(Graph G, Node start, Set goals):
    current = start
    remaining = copy of goals
    fullPath = [start]
    totalCost = 0
    while remaining is not empty:
        best = null; bestPath = null; bestCost = INF
        for each g in remaining:
            (path, cost) = Dijkstra(G, current, g)
            if cost < bestCost:
                best = g; bestPath = path; bestCost = cost
        if best == null: break                      # remaining goals unreachable
        fullPath.append(bestPath without its first node)
        totalCost = totalCost + bestCost
        current = best
        remaining.remove(best)
    return (fullPath, totalCost)
```

### Which graph algorithm? BFS vs Dijkstra vs A* (and graph modelling checklist) (`graph-algorithm-choice`)

Aliases: bfs vs dijkstra, dijkstra vs a*, choose algorithm, vælg algoritme, graph modelling, model as graph, modellering som graf, nodes and edges, directed or undirected, edge weights meaning, korteste vej valg

Complexity: BFS O(V+E); Dijkstra O((V+E) log V); A* <= Dijkstra; Bellman-Ford O(VE); Floyd-Warshall O(V^3)

Notes: Exam pattern: (a) vertices/edges/directed?/weights, (b) matrix vs list (sparse -> list), (c) algorithm trade-offs, (d) write/modify pseudocode. Always justify with graph features: weighted?, negative?, coordinates available?, size, dense/sparse.

```text
MODEL: vertices = locations/stations/users;  edges = direct connection (road, track, follows);
       directed if one-way / follower (A follows B != B follows A);  weight = distance, time, cost, data loss.
       Line changes: split station into one vertex per (station, line); edge weight = travel time on a line,
       transfer edge between the copies = change time (>= 0)  -> plain Dijkstra works.

unweighted, fewest edges            -> BFS                      O(V+E)
weighted, all weights >= 0          -> Dijkstra                 O((V+E) log V)
weighted + goal + good heuristic    -> A*                       explores fewer vertices, optimal if h admissible
negative edges                      -> Bellman-Ford             O(VE), detects negative cycles
all pairs                           -> Floyd-Warshall / Dijkstra from each vertex
DAG ordering, dependencies          -> topological sort
reachability, components, cycles    -> DFS / BFS
cheapest network connecting all     -> MST (Prim / Kruskal)
Uniform grid, cost 1                -> BFS is already optimal; A* with Manhattan is faster in practice.
```

## mst

### Prim's algorithm (priority queue) (`prim-pq`)

Aliases: prim, prims algorithm, minimum spanning tree, MST, mindste udspændende træ, minimalt udspændende træ, udspændende træ, spanning tree, prim heap

Complexity: O(E log V) with binary heap (lazy: O(E log E) = O(E log V)); space O(V + E)

Notes: Grow ONE tree from a start vertex: always add the cheapest edge leaving the tree. Undirected, connected, weighted graph. If the graph is disconnected you get a spanning tree of the start's component only (count < V). Weights may be negative.

```text
function Prim(G, start):
    for each vertex v: inTree[v] = false
    inTree[start] = true
    M = empty edge set;  total = 0
    PQ = priority queue of edges (w, u, v)
    for each arc (start, v, w): PQ.insert((w, start, v))
    while PQ is not empty and |M| < V - 1:
        (w, u, v) = PQ.extract_min()
        if inTree[v]: continue
        inTree[v] = true
        M.add((u, v));  total = total + w
        for each arc (v, x, w2):
            if not inTree[x]: PQ.insert((w2, v, x))
    return (M, total)          # |M| < V - 1  =>  graph not connected
```

### Prim's algorithm O(V^2) (key[] array, adjacency matrix) (`prim-array`)

Aliases: prim simple, prim matrix, prim array, prim key parent, prim O(V^2), prim uden heap, prim dense graph, exam prim

Complexity: O(V^2); space O(V) (+ matrix O(V^2)); best for dense graphs

Notes: key[v] = cheapest edge weight connecting v to the tree, parent[v] = the tree vertex it comes from. Each round: pick non-tree vertex with smallest key (linear scan), add it, update keys of its neighbours. Order of picking vertices = 'order added to MST' (exam 2026 Q3a). Ties: pick smallest index/alphabetical.

```text
function PrimArray(W, n, start):              # W[u][v] = weight, INF if no edge
    for v = 0 to n - 1: key[v] = INF; parent[v] = null; inTree[v] = false
    key[start] = 0
    for k = 1 to n:
        u = non-tree vertex with smallest key[u]
        if u does not exist or key[u] == INF: break      # disconnected
        inTree[u] = true
        for v = 0 to n - 1:
            if not inTree[v] and W[u][v] < key[v]:
                key[v] = W[u][v]
                parent[v] = u
    return parent                              # edges (parent[v], v) for v != start
```

### Kruskal's algorithm (sort edges + union-find) (`kruskal`)

Aliases: kruskal, kruskals algorithm, mst kruskal, sort edges, mindste udspændende træ kruskal, cheapest edge first, spanning forest

Complexity: O(E log E) = O(E log V) (sorting dominates); union-find ~O(E alpha(V)); space O(V + E)

Notes: Take edges in increasing weight; keep an edge iff its endpoints are in DIFFERENT components (else it closes a cycle). Stop after V-1 edges. On a disconnected graph it yields a minimum spanning FOREST. Good for sparse graphs / edge lists. needs: union-find.

```text
function Kruskal(V, edges):
    sort edges by weight ascending
    for each vertex v: makeSet(v)
    M = empty list;  total = 0
    for each edge (u, v, w) in edges:
        if find(u) != find(v):
            union(u, v)
            M.append((u, v, w));  total = total + w
            if |M| == V - 1: break
    return (M, total)
```

### Union-find / disjoint sets (path compression + union by rank) (`union-find`)

Aliases: disjoint set, disjoint sets, DSU, union find, unionfind, find union, path compression, unionering, rank, disjunkte mængder, equivalence classes

Complexity: find/union amortised O(alpha(n)) ~ O(1) with both optimisations (inverse Ackermann); only compression or only rank: O(log n); naive: O(n); space O(n)

Notes: Representative = root of the tree. find compresses the path (all nodes on it point to root). union attaches the shorter tree under the taller (rank ~ height). Always union the ROOTS, not the arguments. Used by Kruskal, connected components, cycle detection.

```text
function makeSet(x):
    parent[x] = x
    rank[x] = 0

function find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])          # path compression
    return parent[x]

function union(a, b):                        # returns false if already same set
    ra = find(a);  rb = find(b)
    if ra == rb: return false
    if rank[ra] < rank[rb]: swap(ra, rb)
    parent[rb] = ra                          # attach lower rank under higher
    if rank[ra] == rank[rb]: rank[ra] = rank[ra] + 1
    return true
```

### MST properties: cut, cycle, uniqueness, counting (`mst-properties`)

Aliases: cut property, cycle property, mst unique, mst uniqueness, entydigt mst, skæringsegenskab, cyklusegenskab, spanning tree facts, number of edges in spanning tree, mst correctness, why does prim work

Complexity: spanning tree has exactly V - 1 edges; adding any edge to a tree creates exactly one cycle

Notes: Both Prim and Kruskal are greedy and correct because of the cut property. Also: MST minimises the SUM, not the longest path between two vertices; it is not a shortest-path tree (Dijkstra's tree differs). Different MSTs have the same total weight and the same sorted weight multiset.

```text
Spanning tree : connected, acyclic subgraph containing ALL V vertices, exactly V - 1 edges.
Cut property  : for any cut (S, V \ S), the cheapest edge crossing the cut belongs to some MST
                (to EVERY MST if it is the unique cheapest).  -> justifies Prim and Kruskal.
Cycle property: the heaviest edge on any cycle is not in any MST (if it is the unique heaviest).
Uniqueness    : if all edge weights are distinct the MST is unique.
                Equal weights may give several MSTs (same total weight). Unique MST can still exist with ties.
Connectivity  : only a connected graph has a spanning tree; otherwise a spanning forest.
Changing weights: adding the same constant to all weights, or squaring positive weights, keeps the MST.
Prim vs Kruskal: Prim = one growing tree (dense, matrix); Kruskal = forest merging (sparse, edge list).
Max spanning tree: negate weights or sort descending.
```

### Degree-constrained Prim (max degree k) - exam 2026 Q3b (`prim-degree-constrained`)

Aliases: degree k constrained, degree constrained minimum spanning tree, max degree mst, grad begrænset mst, modify prim, modificer prim, degree limit prim, bounded degree spanning tree

Complexity: O(E log V) like Prim; heuristic, not optimal (the exact problem is NP-hard for k >= 2, k = 2 is Hamiltonian path)

Notes: Idea: keep deg[] of tree vertices. An edge (u, v) with u in the tree may only be taken while deg[u] < k (v is new, so deg[v] becomes 1; for k = 1 only V = 2 can succeed). Check the degree when the edge is POPPED, not when pushed, since deg[u] changes in between. May fail (count < V - 1): report failure. Exam asks for a modification only - state it in words plus changed lines. needs: prim-pq.

```text
function PrimDegree(G, start, k):
    for each vertex v: inTree[v] = false; deg[v] = 0
    inTree[start] = true
    M = empty edge set
    PQ = priority queue of (w, u, v);  insert all arcs of start
    while PQ is not empty and |M| < V - 1:
        (w, u, v) = PQ.extract_min()
        if inTree[v]: continue
        if deg[u] >= k: continue            # u is saturated: skip this edge  (NEW)
        inTree[v] = true
        deg[u] = deg[u] + 1                 # (NEW)
        deg[v] = deg[v] + 1                 # (NEW)
        M.add((u, v))
        for each arc (v, x, w2):
            if not inTree[x]: PQ.insert((w2, v, x))
    if |M| < V - 1: return FAILURE          # no tree found with this heuristic
    return M

# Array version (O(V^2)): when u reaches degree k, edges from u are no longer allowed, so
# key[v] must be recomputed from the unsaturated tree vertices only (keys that came from u become invalid).
```

### How to run Prim / Kruskal by hand (exam procedure) (`mst-worked-prim`)

Aliases: prim by hand, prim trace, kruskal by hand, kruskal trace, order added to mst, apply prim to graph, kør prim, manuel prim, highest degree in mst, højeste grad

Complexity: n/a (hand simulation)

Notes: Write a table: step | vertex added | edge | total. Mark ties explicitly. Degree of vertex in MST = number of chosen edges touching it (exam 2026 Q3a asks for the max degree).

```text
PRIM from A (write each step):
    step  tree set        candidate edges leaving tree (w)     chosen edge   
    1     {A}             A-B 4, A-C 2                           A-C (2)
    2     {A,C}           A-B 4, C-B 1, C-D 7                    C-B (1)
    3     ...
  Order added = A, C, B, ...    Total = sum of chosen weights.
  Check: V - 1 edges, no cycle, every vertex reached.
  Degree: count chosen edges per vertex; report the maximum.

KRUSKAL: list all edges sorted by weight; go down the list;
    accept if endpoints in different sets, otherwise write "skip (cycle)"; stop at V - 1 edges.
Tie-breaking can change WHICH MST is found but never its total weight.
```

## design

### Algorithm design techniques: when to use which (`design-techniques-overview`)

Aliases: design paradigms, algorithm design, algoritmedesign, algoritmeteknikker, which technique, problem solving strategy, brute force vs greedy vs dp, optimization problem, optimeringsproblem

Complexity: see individual techniques

Notes: Exam hint: for optimisation problems an approximate answer beats none. Start with brute force (correct but slow), then say how to improve. Always state complexity and whether the result is optimal.

```text
Brute force       try every candidate / all subsets / permutations        simple, correct, O(2^n) or O(n!)
Divide & conquer  split into independent subproblems, solve, combine      merge sort, binary search, max subarray
Greedy            take the locally best choice, never undo                needs greedy-choice + optimal substructure
                                                                           (activity selection, Huffman, MST, Dijkstra)
Dynamic prog.     OVERLAPPING subproblems + optimal substructure; store    knapsack, LCS, edit distance, coin change
Backtracking      build solution step by step, undo (backtrack) on dead    n-queens, subset sum, sudoku
                  ends, prune with constraints
Branch & bound    backtracking for optimisation + bound to cut branches   TSP, integer programming
Approximation /   fast, not guaranteed optimal; give a quality bound if    nearest neighbour TSP, greedy set cover
 heuristic        possible
Decide: independent subproblems -> D&C;  overlapping -> DP;  local choice provably safe -> greedy;
        small n or no structure -> brute force/backtracking;  NP-hard and big -> heuristic/approximation.
```

### Brute force: enumerate all subsets / permutations (`brute-force-subsets`)

Aliases: brute force, exhaustive search, udtømmende søgning, all subsets, power set, potensmængde, permutations, permutationer, bitmask, generate and test

Complexity: subsets: O(2^n * n); permutations: O(n! * n)

Notes: Baseline for NP-hard problems (TSP, subset sum, knapsack). Fine for n <= ~20 (subsets) or n <= ~10 (permutations). Say it is correct but exponential, then improve.

```text
function allSubsets(A, n):
    for mask = 0 to 2^n - 1:
        subset = { A[i] : bit i of mask is 1 }
        process(subset)

function bruteForceTSP(dist, n):            # fix city 0 as start
    best = INF
    for each permutation p of cities 1..n-1:
        cost = dist[0][p[0]] + sum dist[p[i]][p[i+1]] + dist[p[n-2]][0]
        best = min(best, cost)
    return best
```

### Divide and conquer template (`divide-and-conquer-template`)

Aliases: divide and conquer, del og hersk, divide conquer combine, D&C, split and merge, recursive divide

Complexity: T(n) = a T(n/b) + f(n): see master theorem. merge sort: O(n log n); binary search: O(log n)

Notes: Three steps: divide, conquer (recurse on subproblems, base case = trivial size), combine. State the recurrence and solve it. Subproblems must be independent (else DP).

```text
function solve(problem):
    if size(problem) <= BASE:
        return solveDirectly(problem)         # base case
    (p1, p2) = divide(problem)                # e.g. halves
    r1 = solve(p1)
    r2 = solve(p2)
    return combine(r1, r2)                    # cost f(n)

# merge sort: a = 2, b = 2, f(n) = n  ->  T(n) = 2T(n/2) + n = O(n log n)
# binary search: a = 1, b = 2, f(n) = 1  ->  O(log n)
```

### Maximum subarray (divide and conquer, plus Kadane) (`max-subarray-dc`)

Aliases: maximum subarray, max subarray sum, kadane, største delsum, maksimal delsekvens, maximum sum contiguous subarray, max contiguous sum

Complexity: divide and conquer: T(n) = 2T(n/2) + O(n) = O(n log n); Kadane O(n) time, O(1) space; brute force O(n^2)

Notes: Best subarray is entirely left, entirely right, or crosses the midpoint (best suffix of left half + best prefix of right half). Non-empty subarray assumed; all-negative arrays return the largest element.

```text
function maxSub(A, lo, hi):
    if lo == hi: return A[lo]
    mid = (lo + hi) / 2
    left  = maxSub(A, lo, mid)
    right = maxSub(A, mid + 1, hi)
    s = 0;  bl = -INF
    for i = mid down to lo:  s = s + A[i];  bl = max(bl, s)
    s = 0;  br = -INF
    for j = mid + 1 to hi:   s = s + A[j];  br = max(br, s)
    return max(left, right, bl + br)

function kadane(A):                       # O(n)
    best = A[0];  cur = A[0]
    for i = 1 to n - 1:
        cur = max(A[i], cur + A[i])
        best = max(best, cur)
    return best
```

### Count inversions (merge sort) + closest pair idea (`count-inversions`)

Aliases: inversions, inversioner, count inversions, merge sort count, closest pair of points, tætteste par, closest pair, divide and conquer examples

Complexity: inversions O(n log n) time, O(n) space (brute force O(n^2)); closest pair O(n log n)

Notes: Inversion = pair i < j with A[i] > A[j]. While merging, if the right element goes first, it forms an inversion with ALL remaining left elements (mid - i + 1). Closest pair idea: sort by x, split in halves, d = min(dLeft, dRight), then check only points within d of the dividing line, sorted by y, each against its next <= 7 neighbours -> O(n log n).

```text
function sortCount(A, tmp, lo, hi):
    if lo >= hi: return 0
    mid = (lo + hi) / 2
    c = sortCount(A, tmp, lo, mid) + sortCount(A, tmp, mid + 1, hi)
    i = lo;  j = mid + 1;  k = lo
    while i <= mid and j <= hi:
        if A[i] <= A[j]:
            tmp[k] = A[i];  i = i + 1
        else:
            tmp[k] = A[j];  j = j + 1
            c = c + (mid - i + 1)                  # A[i..mid] all > A[j]
        k = k + 1
    while i <= mid: tmp[k] = A[i]; i = i + 1; k = k + 1
    while j <= hi:  tmp[k] = A[j]; j = j + 1; k = k + 1
    copy tmp[lo..hi] back into A[lo..hi]
    return c
```

### Greedy algorithm template (and when it is correct) (`greedy-template`)

Aliases: greedy, grådig algoritme, grådige algoritmer, greedy choice property, exchange argument, greedy strategy, local optimum

Complexity: usually dominated by the sort: O(n log n)

Notes: Correct only if (1) greedy-choice property (a locally best choice is part of SOME optimal solution) and (2) optimal substructure. Prove by exchange argument; disprove with a counterexample (e.g. coin change {1,3,4}). Greedy is a good fast approximation when not optimal.

```text
function greedy(items):
    sort items by the greedy criterion
    solution = empty
    for each item in sorted order:
        if item is feasible together with solution:
            add item to solution
    return solution

# Greedy = optimal:   activity selection (earliest finish), Huffman, Kruskal, Prim, Dijkstra, fractional knapsack
# Greedy != optimal:  0/1 knapsack, coin change with arbitrary coins, TSP nearest neighbour, graph colouring
```

### Activity selection / interval scheduling (greedy) (`activity-selection`)

Aliases: interval scheduling, activity selection problem, aktivitetsvalg, schedule meetings, meeting rooms, maximum non-overlapping intervals, earliest finish time, intervalplanlægning

Complexity: O(n log n) for the sort + O(n) scan; space O(n)

Notes: Sort by FINISH time, take every activity that starts at or after the last chosen finish. Sorting by start time or by duration is NOT optimal. Maximises the NUMBER of activities.

```text
function selectActivities(acts):              # acts = list of (start, finish)
    sort acts by finish ascending
    chosen = empty list
    lastFinish = -INF
    for each (s, f) in acts:
        if s >= lastFinish:
            chosen.append((s, f))
            lastFinish = f
    return chosen
```

### Coin change: greedy and its pitfall (`coin-change-greedy`)

Aliases: greedy coin change, making change, vekselpenge, mønter, coin problem, greedy counterexample, canonical coin system

Complexity: O(k) after coins sorted descending (k = number of denominations); O(amount / smallest coin) steps

Notes: Greedy is optimal for canonical systems (e.g. 1,2,5,10,20,50) but NOT in general: coins {1,3,4}, amount 6 -> greedy 4+1+1 = 3 coins, optimal 3+3 = 2 coins. Use the DP (coin-change-dp) when optimality is needed. Greedy may fail to find any solution (coins {5,4}, amount 8 needs 4+4, greedy takes 5 then stuck).

```text
function greedyChange(coins, amount):         # coins sorted descending
    count = 0
    for each c in coins:
        count = count + amount / c            # integer division
        amount = amount mod c
    if amount != 0: return FAIL
    return count
```

### Fractional knapsack (greedy by value/weight) (`fractional-knapsack`)

Aliases: knapsack greedy, fractional knapsack, brøk rygsæk, rygsækproblem greedy, value per weight, continuous knapsack

Complexity: O(n log n) time (sort), O(n) space

Notes: Items may be split, so take highest value/weight first and a fraction of the last. Greedy is NOT optimal for the 0/1 knapsack (items indivisible) - use DP there.

```text
function fractionalKnapsack(items, W):       # items = (value, weight)
    sort items by value / weight descending
    total = 0
    for each (v, w) in items:
        if W == 0: break
        take = min(w, W)
        total = total + v * (take / w)
        W = W - take
    return total
```

### Huffman coding (greedy, priority queue) (`huffman`)

Aliases: huffman, huffman tree, huffman kode, prefix code, optimal prefix code, compression, komprimering, huffmantræ

Complexity: O(n log n) for n distinct symbols; space O(n)

Notes: Repeatedly merge the two least frequent trees into one whose frequency is the sum; frequent symbols end up near the root = short codes. Codes: left edge 0, right edge 1; symbols are LEAVES so no code is a prefix of another. Total bits = sum freq * depth.

```text
function Huffman(symbols, freq):
    PQ = min-priority queue of leaf nodes (freq[s], s)
    while PQ.size() > 1:
        a = PQ.extract_min()
        b = PQ.extract_min()
        PQ.insert(new Node(freq = a.freq + b.freq, left = a, right = b))
    return PQ.extract_min()              # root

function assignCodes(t, code):
    if t is leaf: codeOf[t.symbol] = code (use "0" if the tree is a single leaf)
    else:
        assignCodes(t.left,  code + "0")
        assignCodes(t.right, code + "1")
```

### Dynamic programming: top-down (memoisation) template (`dp-memoization-template`)

Aliases: memoization, memoisation, memo, top-down dp, dynamic programming, dynamisk programmering, caching recursion, overlapping subproblems, memoiseret rekursion

Complexity: time = (#distinct states) x (work per state); space = #states (+ recursion depth)

Notes: Recipe: 1) define state (what do the parameters mean?) 2) recurrence 3) base cases 4) answer = which state 5) cache. Needs optimal substructure AND overlapping subproblems. Use a sentinel (-1) for 'not computed'.

```text
memo = table filled with UNKNOWN

function f(state):
    if state is a base case: return base value
    if memo[state] != UNKNOWN: return memo[state]
    result = combine( f(smaller state 1), f(smaller state 2), ... )     # recurrence
    memo[state] = result
    return result
```

### Dynamic programming: bottom-up (tabulation) template + Fibonacci (`dp-tabulation-template`)

Aliases: tabulation, bottom-up dp, dp table, fibonacci, fibonacci dynamic programming, dp tabel, iterative dp, fib

Complexity: Fibonacci: naive recursion O(2^n), memo/table O(n) time, O(n) space, rolling variables O(1) space

Notes: Fill the table in an order where every dependency is already computed. If row i only needs row i-1, keep two rows (space optimisation). Bottom-up avoids recursion depth limits.

```text
function fibTable(n):
    if n <= 1: return n
    prev = 0;  cur = 1
    for i = 2 to n:
        next = prev + cur
        prev = cur
        cur = next
    return cur

# general shape:
#   dp[base states] = known values
#   for states in dependency order:  dp[s] = combine(dp[smaller states])
#   return dp[goal state]
```

### 0/1 knapsack (dynamic programming) (`knapsack-01`)

Aliases: knapsack, 0-1 knapsack, rygsækproblemet, rygsæk, subset sum dp, knapsack dp, zero one knapsack

Complexity: O(n * W) time, O(W) space (1-D) - pseudo-polynomial; the problem is NP-hard

Notes: dp[w] = best value with capacity w. Loop capacity DOWNWARDS so each item is used at most once (upwards = unbounded knapsack). 2-D table dp[i][w] needed if you must recover WHICH items. Greedy by value/weight is not optimal here.

```text
function knapsack(value, weight, n, W):
    dp[0..W] = 0
    for i = 0 to n - 1:
        for w = W down to weight[i]:
            dp[w] = max(dp[w], dp[w - weight[i]] + value[i])
    return dp[W]

# 2-D recurrence: dp[i][w] = dp[i-1][w]                                  if weight[i] > w
#                          = max(dp[i-1][w], dp[i-1][w-weight[i]] + value[i])  otherwise
```

### Longest common subsequence (LCS) (`lcs`)

Aliases: longest common subsequence, længste fælles delsekvens, LCS, common subsequence, diff, sequence alignment

Complexity: O(m * n) time and space (O(min(m,n)) space if only the length is needed)

Notes: Subsequence (not necessarily contiguous) - NOT the same as longest common substring (reset to 0 on mismatch). dp[i][j] = LCS length of X[0..i-1], Y[0..j-1]. Recover the string by walking back from dp[m][n].

```text
function LCS(X, Y):
    m = length(X);  n = length(Y)
    dp[0..m][0..n] = 0
    for i = 1 to m:
        for j = 1 to n:
            if X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```

### Edit distance (Levenshtein) (`edit-distance`)

Aliases: levenshtein, levenshtein distance, edit distance, redigeringsafstand, string distance, spell checker, stavekontrol, minimum edits

Complexity: O(m * n) time and space (O(n) space with two rows)

Notes: Operations: insert, delete, substitute (each cost 1). dp[i][j] = distance between X[0..i-1] and Y[0..j-1]; first row/column = i or j (all inserts / deletes). Edit distance of empty strings = 0.

```text
function editDistance(X, Y):
    m = length(X);  n = length(Y)
    for i = 0 to m: dp[i][0] = i
    for j = 0 to n: dp[0][j] = j
    for i = 1 to m:
        for j = 1 to n:
            cost = 0 if X[i-1] == Y[j-1] else 1
            dp[i][j] = min(dp[i-1][j] + 1,            # delete
                           dp[i][j-1] + 1,            # insert
                           dp[i-1][j-1] + cost)       # substitute / match
    return dp[m][n]
```

### Coin change: minimum number of coins (dynamic programming) (`coin-change-dp`)

Aliases: min coins, minimum coins, coin change dp, mønt problem dp, fewest coins, mindste antal mønter, change making

Complexity: O(amount * k) time, O(amount) space (k = number of denominations)

Notes: dp[a] = fewest coins making amount a; dp[0] = 0; INF = impossible. Correct for ANY coin system (unlike greedy). To count the NUMBER OF WAYS use dp[a] += dp[a - c] with the coin loop OUTSIDE.

```text
function minCoins(coins, amount):
    dp[0] = 0
    dp[1..amount] = INF
    for a = 1 to amount:
        for each c in coins:
            if c <= a and dp[a - c] != INF:
                dp[a] = min(dp[a], dp[a - c] + 1)
    if dp[amount] == INF: return -1
    return dp[amount]
```

### Longest increasing subsequence (LIS) (`lis`)

Aliases: longest increasing subsequence, længste voksende delsekvens, LIS, increasing subsequence, patience sorting

Complexity: DP: O(n^2) time, O(n) space; binary-search (tails) version: O(n log n)

Notes: dp[i] = length of the longest strictly increasing subsequence ENDING at i. Answer = max over i (not dp[n-1]). Empty array -> 0. For non-strict use upper_bound.

```text
function LIS(A):
    n = length(A)
    if n == 0: return 0
    dp[0..n-1] = 1
    best = 1
    for i = 1 to n - 1:
        for j = 0 to i - 1:
            if A[j] < A[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
        best = max(best, dp[i])
    return best

# O(n log n): tails[k] = smallest tail of an increasing subsequence of length k+1;
#             for x in A: binary search first tails[k] >= x, replace it (or append if none)
```

### Backtracking template (choose, explore, un-choose) (`backtracking-template`)

Aliases: backtracking, tilbagesporing, recursive search, pruning, beskæring, constraint satisfaction, choose explore unchoose, depth first search solution space, sudoku

Complexity: worst case exponential in the number of decisions (e.g. O(2^n) subsets, O(n!) permutations); pruning cuts it in practice

Notes: Build the solution one decision at a time; the moment a partial solution violates a constraint, stop and undo (prune). Always UNDO state after the recursive call. Counting vs finding one solution: return bool / counter.

```text
function solve(partial):
    if isComplete(partial):
        report(partial);  return true         # or collect and continue
    for each candidate c in candidates(partial):
        if isValid(partial, c):                # prune here
            apply(partial, c)                  # choose
            if solve(partial): return true     # explore
            undo(partial, c)                   # un-choose (backtrack)
    return false
```

### N-queens (backtracking) (`n-queens`)

Aliases: n queens, eight queens, 8 queens, dronningeproblemet, queens problem, n dronninger, place queens

Complexity: worst case O(n!) (far fewer nodes in practice thanks to pruning); space O(n)

Notes: One queen per row; try each column; conflicts via column and the two diagonals (r + c and r - c + n - 1). Returns the number of solutions (n = 8: 92; n = 1: 1; n = 2,3: 0).

```text
function queens(r, n):                       # place row r
    if r == n: return 1
    count = 0
    for c = 0 to n - 1:
        if not col[c] and not diag1[r + c] and not diag2[r - c + n - 1]:
            col[c] = diag1[r + c] = diag2[r - c + n - 1] = true      # choose
            count = count + queens(r + 1, n)
            col[c] = diag1[r + c] = diag2[r - c + n - 1] = false     # undo
    return count
```

### Subset sum (backtracking, non-negative numbers) (`subset-sum-backtracking`)

Aliases: subset sum, delmængde sum, subset sum problem, sum of subset, partition problem, include exclude recursion

Complexity: O(2^n) time, O(n) recursion depth; DP alternative O(n * target) pseudo-polynomial; NP-complete

Notes: Per element two choices: include or exclude. Pruning target < 0 is only valid for NON-NEGATIVE numbers. target == 0 returns true at once (empty subset), so ask for non-empty if needed.

```text
function subsetSum(A, i, target):
    if target == 0: return true
    if i == length(A) or target < 0: return false
    return subsetSum(A, i + 1, target - A[i])      # include A[i]
        or subsetSum(A, i + 1, target)             # exclude A[i]
```

### Branch and bound (notes) (`branch-and-bound`)

Aliases: branch and bound, B&B, grenbegrænsning, bounding, lower bound, upper bound, pruning optimisation, best first search tree

Complexity: worst case still exponential; quality depends on the bound

Notes: Backtracking for OPTIMISATION: keep the best complete solution found so far; abandon (prune) a partial solution if its optimistic bound (lower bound for min, upper bound for max) is no better. Good initial solution (greedy/heuristic) prunes more. Typical: TSP, knapsack, job assignment.

```text
best = INF                                   # e.g. cost of a greedy solution
function search(partial, cost):
    if cost + lowerBound(partial) >= best: return        # prune
    if isComplete(partial):
        best = cost;  bestSolution = copy(partial);  return
    for each choice c (cheapest bound first):
        search(partial + c, cost + cost(c))
```

### Approximation / heuristic: nearest-neighbour TSP (`approx-tsp-nearest-neighbour`)

Aliases: nearest neighbour, nearest neighbor, TSP, travelling salesman, traveling salesman problem, den handelsrejsendes problem, approximation algorithm, approksimation, heuristic, heuristik, approximate solution

Complexity: O(n^2) time; tour up to O(log n) times optimal (no constant bound); MST-doubling gives 2-approximation for METRIC TSP; exact TSP is NP-hard (O(n!) or O(2^n n^2) DP)

Notes: Exam rule: an approximate answer is better than no algorithm. For optimisation problems say: 'this is a heuristic, not optimal, because ...'. Improve with 2-opt. Nearest neighbour = greedy.

```text
function nearestNeighbourTour(dist, n, start):
    visited[0..n-1] = false
    tour = [start];  visited[start] = true;  cur = start;  total = 0
    for k = 1 to n - 1:
        next = unvisited city with minimum dist[cur][next]
        visited[next] = true
        tour.append(next);  total = total + dist[cur][next]
        cur = next
    total = total + dist[cur][start]            # return home (omit for a path)
    return (tour, total)
```

### P, NP, NP-complete, NP-hard in a few lines (`p-np-notes`)

Aliases: P vs NP, NP complete, NP-hard, NP hard, np-komplet, polynomial time, polynomiel tid, intractable, decision problem, reduction, reduktion, complexity classes, kompleksitetsklasser

Complexity: P: polynomial time; NP: verifiable in polynomial time; NP-hard: at least as hard as everything in NP

Notes: Practical consequence: for NP-hard problems (TSP, knapsack, subset sum, graph colouring, Hamiltonian path, degree-constrained MST) expect no known polynomial algorithm -> use brute force for small n, DP/B&B, or an approximation/heuristic. Pseudo-polynomial = polynomial in the NUMERIC VALUE (knapsack O(nW)).

```text
P            : decision problems solvable in polynomial time (sorting, shortest path, MST, 2-colouring)
NP           : solution can be VERIFIED in polynomial time (P is a subset of NP; P = NP is open)
NP-complete  : in NP and every NP problem reduces to it (SAT, subset sum, Hamiltonian cycle, 3-colouring, decision-TSP)
NP-hard      : at least as hard as NP-complete, need not be in NP (optimisation TSP)
To show X is NP-hard: reduce a known NP-hard problem A to X in polynomial time (A <=p X).
Exponential growth: n = 20 -> 2^n ~ 10^6, n! ~ 2*10^18.
```

## strings

### KMP prefix function (failure function, pi array, exam style with -1) (`kmp-prefix`)

Aliases: KMP, knuth morris pratt, prefix function, failure function, pi array, præfiksfunktion, fejlfunktion, longest prefix suffix, LPS, border array, prefix table

Complexity: O(m) time, O(m) space (m = pattern length); amortised: k only decreases as often as it increased

Notes: pi[i] = length of the longest proper prefix of P[0..i-1] that is also a suffix of it; pi[0] = -1 (exam 2024 convention, array has m+1 entries). Exam 2024: P = abaa gives pi = -1, 0, 0, 1, 1. Many books use lps[i] without the -1 shift (lps[i] = pi[i+1]).

```text
function computePrefix(P):               # m = length(P), pi[0..m]
    pi[0] = -1
    for i = 1 to m:
        k = pi[i - 1]
        while k != -1 and P[k] != P[i - 1]:
            k = pi[k]                    # fall back
        pi[i] = k + 1
    return pi
```

### KMP string search (`kmp-search`)

Aliases: KMP search, knuth morris pratt search, pattern matching, string matching, strengsøgning, mønstergenkendelse, substring search, find pattern in text, find alle forekomster

Complexity: O(n + m) time (preprocessing O(m) + scan O(n)), O(m) extra space; naive worst O(n * m)

Notes: Text pointer s NEVER moves back; on mismatch the pattern pointer k falls back via pi. After a full match (k == m) fall back too, so overlapping matches are found. Returns 0-based start indices. Empty pattern: handle separately. needs: kmp-prefix. Exam 2024: show k/s steps in a table.

```text
function KMP(T, P):                      # n = length(T), m = length(P)
    pi = computePrefix(P)
    matches = empty list
    k = 0                                # chars of P matched
    for s = 0 to n - 1:
        while k != -1 and (k == m or P[k] != T[s]):
            k = pi[k]
        k = k + 1
        if k == m:
            matches.append(s - m + 1)    # match ends at s
    return matches
```

### Naive (brute force) string search (`naive-string-search`)

Aliases: naive string matching, brute force string search, naiv strengsøgning, simple pattern matching, sliding window pattern, naiive search

Complexity: worst O((n - m + 1) * m) = O(n m) (e.g. T = aaaa...a, P = aaab); best O(n) / O(m) if first char mismatches or match at front; space O(1)

Notes: Slide the pattern over the text one step at a time, compare left to right. On random text it is nearly linear; KMP/Rabin-Karp guarantee O(n + m) / expected O(n + m).

```text
function naiveSearch(T, P):
    for i = 0 to n - m:
        j = 0
        while j < m and T[i + j] == P[j]:
            j = j + 1
        if j == m: report match at i
```

### Rabin-Karp (rolling hash string search) (`rabin-karp`)

Aliases: rabin karp, rolling hash, rullende hash, hash string search, karp rabin, polynomial hash, multiple pattern search

Complexity: expected O(n + m); worst O(n * m) (many hash collisions / spurious hits); space O(1)

Notes: Compare hash of the pattern with the hash of each text window; on equal hashes VERIFY character by character (collisions). Rolling update: drop leading char, shift, add new char, all mod Q. Good for many patterns of equal length (2-D matching, plagiarism).

```text
function RabinKarp(T, P):                # base B, prime modulus Q
    h = B^(m-1) mod Q
    p = hash(P);  t = hash(T[0..m-1])    # hash(S) = (S[0]*B^(m-1) + ... + S[m-1]) mod Q
    for i = 0 to n - m:
        if p == t and T[i..i+m-1] == P:  # verify!
            report match at i
        if i < n - m:
            t = ((t - T[i] * h) * B + T[i + m]) mod Q      # keep t non-negative
```

## complexity

### Big-O, Omega, Theta definitions (`big-o-definitions`)

Aliases: big O, big oh, omega, theta, asymptotic notation, asymptotisk notation, O notation, definition of big o, upper bound, øvre grænse, lower bound, nedre grænse, tight bound, little o

Complexity: n/a

Notes: Big-O is an UPPER bound, NOT automatically the worst case: 'best case is O(n)' is meaningful. Say worst-case Theta when exact. Drop constants and lower-order terms: 3n^2 + 5n + 7 = O(n^2). Different logarithm bases differ by a constant, so O(log n) needs no base.

```text
f(n) = O(g(n))      :  exist c > 0, n0 such that  f(n) <= c * g(n)   for all n >= n0     (at most)
f(n) = Omega(g(n))  :  exist c > 0, n0 such that  f(n) >= c * g(n)   for all n >= n0     (at least)
f(n) = Theta(g(n))  :  both O(g) and Omega(g)                                             (exactly, same growth)

Example: 3n^2 + 5n + 7 <= 15 n^2 for n >= 1  =>  O(n^2);  also >= 3n^2 => Omega(n^2) => Theta(n^2).
Rules: O(f) + O(g) = O(max(f, g));   O(f) * O(g) = O(f * g);   constants vanish;
       sequential blocks ADD, nested blocks MULTIPLY.
```

### Common growth rates, ordered (`growth-rates`)

Aliases: growth rate, vækstrate, order of growth, complexity classes order, faster growing, log n vs n, ranking of functions, common complexities, komplekse tider

Complexity: 1 < log n < sqrt n < n < n log n < n^2 < n^3 < 2^n < n! < n^n

Notes: n = 1000: log n ~ 10, n log n ~ 10^4, n^2 = 10^6, n^3 = 10^9, 2^n ~ 10^301. Examples: O(1) array index / hash avg; O(log n) binary search, BST (balanced); O(n) scan; O(n log n) merge/heap sort; O(n^2) bubble/insertion; O(2^n) subsets; O(n!) permutations. Polynomial vs exponential is the key divide.

```text
O(1)        constant      array access, push on stack, hash lookup (avg)
O(log n)    logarithmic   binary search, balanced BST, heap push/pop
O(n)        linear        scan, linked list find, BFS on a path
O(n log n)  linearithmic  merge sort, heap sort, quicksort (avg), Kruskal
O(n^2)      quadratic     two nested loops, bubble/insertion/selection sort
O(n^3)      cubic         triple loop, Floyd-Warshall, naive matrix multiply
O(2^n)      exponential   all subsets, naive Fibonacci, brute-force knapsack
O(n!)       factorial     all permutations, brute-force TSP
```

### Loop analysis patterns (how to count iterations) (`loop-analysis-patterns`)

Aliases: analyse loops, analyser løkker, nested loops, indlejrede løkker, count iterations, antal iterationer, triangular loop, n(n-1)/2, logarithmic loop, halving loop, doubling loop, loop complexity, dependent inner loop

Complexity: see patterns

Notes: Count how often the INNERMOST statement runs as a function of n, then simplify. Write the exact sum first (e.g. n(n-1)/2), then the Big-O. Check what the loop variable does (+1, *2, /2) and what the exit condition is. Early return changes best case, not worst.

```text
for i = 0 to n - 1:  body                         n iterations              -> O(n)
for i = 0 to n - 1: for j = 0 to n - 1: body      n * n                     -> O(n^2)
for i = 0 to n - 1: for j = 0 to m - 1: body      n * m                     -> O(n m)   (two variables!)
for i = 0 to n - 1: for j = i + 1 to n - 1: body  (n-1) + (n-2) + ... + 0
                                                  = n(n-1)/2                -> O(n^2)
for i = 0 to n - 1: for j = 0 to i: body          1 + 2 + ... + n = n(n+1)/2 -> O(n^2)
while n > 1: n = n / 2                            floor(log2 n) iterations  -> O(log n)
for (i = 1; i < n; i = i * 2)                     doubling: log2 n          -> O(log n)
for i = 0 to n - 1: (inner loop doubling)         n * log n                 -> O(n log n)
for i = 1 to n: for j = 1; j <= i; j = j * 2      sum of log i              -> O(n log n)
i = 1; while i * i <= n: i = i + 1                sqrt n                    -> O(sqrt n)
two loops one after another                       n + m                     -> O(max) / O(n + m)
loop calling an O(n) function (e.g. getNodeAt)    n * n                     -> O(n^2)
recursion that halves + linear work               see master theorem        -> O(n log n)
```

### Amortised analysis (dynamic array push_back) (`amortised-analysis`)

Aliases: amortized, amortiseret, amortiseret analyse, dynamic array, vector push_back, resize doubling, accounting method, aggregate method, amortised O(1), array doubling

Complexity: push_back: worst O(n) (one resize), amortised O(1); n pushes total O(n)

Notes: Amortised = average cost per operation over a WORST-CASE sequence (no randomness, no probability). Doubling: copies happen at sizes 1, 2, 4, ..., so total copies < 2n. Growing by a constant (+10) gives O(n) amortised per push (total O(n^2)). Also: union-find, hash table rehash, queue from two stacks.

```text
function push_back(x):
    if size == capacity:
        newArr = new array of 2 * capacity       # O(size) copy
        copy all elements to newArr
        arr = newArr;  capacity = 2 * capacity
    arr[size] = x
    size = size + 1

Aggregate: n pushes cost  n  +  (1 + 2 + 4 + ... + n/2)  <  n + n  =  2n   =>   2n / n = O(1) amortised.
Accounting: charge 3 per push: 1 pays the write, 2 saved as credit to pay copying this element and one old element at the next resize.
```

### How to write a complexity answer (`how-to-answer-complexity`)

Aliases: complexity answer, kompleksitet svar, algorithm analysis answer, analyse algorithm exam, begrund kompleksitet, justify big o, algoritmeanalyse, time complexity analysis steps

Complexity: n/a

Notes: Examiners reward: the cost measure, the exact count, the Big-O, the justification, best/worst case, and assumptions (e.g. size is maintained, array access O(1)). One sentence per step is enough.

```text
1. Define n (size of what?) and what counts as one step (comparison, node visit, pointer move).
2. State the cost of each helper function FIRST (e.g. getNodeAt = O(n)) - answer the sub-question explicitly.
3. Count how often the loops run: exact expression (n(n-1)/2), then simplify.
4. Combine: sequential = add, nested/called per iteration = multiply.
5. Give WORST case (and best / average if asked or if different) and say which input triggers it
   (sorted input, all elements equal, target absent, list of length n, ...).
6. Justify in one or two sentences; state assumptions (singly linked, head pointer only, size known).
7. Compare alternatives if asked (O(n^2) vs O(n): why - one traversal vs repeated traversals).
8. Space complexity if asked: extra memory beyond the input (recursion depth counts).
Template: "Worst case is O(...) because the outer loop runs n times and each iteration calls X which is O(n); this happens when ..."
```

### Recurrence cheat sheet and Master theorem (`recurrence-master-theorem`)

Aliases: master theorem, mestersætningen, recurrence relation, rekursionsligning, solve recurrence, T(n), recursion tree, rekursionstræ, substitution method, divide and conquer complexity

Complexity: T(n) = a T(n/b) + Theta(n^d): d < log_b a -> n^(log_b a); d = log_b a -> n^d log n; d > log_b a -> n^d

Notes: Master theorem needs equal-size subproblems (a >= 1, b > 1). For T(n) = T(n-1) + ... use unrolling / recursion tree instead (master theorem does not apply). Recursion depth = space complexity of the call stack.

```text
Master theorem  T(n) = a*T(n/b) + f(n),  f(n) = Theta(n^d):
    compare d with log_b(a):
    d < log_b a :  T = Theta(n^(log_b a))      work dominated by leaves
    d = log_b a :  T = Theta(n^d * log n)      every level equal
    d > log_b a :  T = Theta(f(n)) = Theta(n^d)  work dominated by root

T(n) = T(n/2) + 1           = O(log n)        binary search
T(n) = T(n/2) + n           = O(n)            quickselect (avg)
T(n) = 2T(n/2) + 1          = O(n)            tree traversal
T(n) = 2T(n/2) + n          = O(n log n)      merge sort, max subarray D&C
T(n) = 3T(n/2) + n          = O(n^1.585)      Karatsuba
T(n) = 4T(n/2) + n          = O(n^2)
T(n) = T(n-1) + 1           = O(n)            linear recursion (list length, factorial)
T(n) = T(n-1) + n           = O(n^2)          quicksort worst, insertion sort
T(n) = 2T(n-1) + 1          = O(2^n)          Towers of Hanoi, naive subsets
T(n) = T(n-1) + T(n-2) + 1  = O(phi^n) ~ O(1.62^n)   naive Fibonacci
```

### Space complexity notes (`space-complexity-notes`)

Aliases: space complexity, memory complexity, pladskompleksitet, lagerkompleksitet, auxiliary space, in-place, extra memory, recursion stack space, hukommelse

Complexity: see notes

Notes: Space = extra memory beyond the input, including the recursion stack (depth x frame size). In place = O(1) extra. Say whether the input storage is counted.

```text
iterative loop over array                    O(1)
recursion depth d                            O(d):  linear recursion O(n), halving recursion O(log n)
DFS recursion                                O(V) worst;  BFS queue O(V)
merge sort                                   O(n) buffer + O(log n) stack
quicksort                                    O(log n) stack (if recursing on the smaller part first), worst O(n)
heap sort, insertion/selection/bubble        O(1)
adjacency list                               O(V + E);  adjacency matrix  O(V^2)
DP table                                     O(states); often reducible (previous row only: LCS O(min(m, n)), knapsack O(W))
hash table                                   O(n)
BST / AVL                                    O(n) nodes;  AVL height field = O(1) per node
```

### Worked analysis: removeAll on linked list (exam 2026 Q1) and re-exam duplicates (`worked-analysis-2026-removeall`)

Aliases: removeAll, getNodeAt, deleteNodeAt, analyse this code, analyser kode, linked list complexity, hægtet liste kompleksitet, containsDuplicates, fetchNode, exam 2026 question 1, index based traversal, singly linked list tail, worked example complexity

Complexity: removeAll_A O(n^2); removeAll_B O(n); last element singly (head only) O(n) vs doubly with tail O(1); containsDuplicates_V1 O(n^3), V2 O(n^2)

Notes: Key insight: an index-based helper restarts from head every call, so a loop calling it multiplies cost. Pointer-based single pass is O(n). In B note the inner scan must be a separate pass after the head loop (indentation in the PDF is ambiguous): each iteration either advances or deletes a node, so at most n iterations.

```text
EXAM 2026 Q1 (singly linked list, head only, size known)
a) getNodeAt(index):    worst O(n)  - walks min(index, n) links, O(index) in general; index 0 -> O(1)
   deleteNodeAt(index): worst O(n)  - index == 0 is O(1); otherwise getNodeAt(index - 1) = O(index), rest O(1)
   removeAll_A: while index < size: getNodeAt(index) O(index) + maybe deleteNodeAt(index) O(index).
      Every iteration either deletes (size - 1) or index + 1, so exactly n iterations in total,
      each O(n)  =>  O(n) * O(n) = O(n^2) worst case, e.g. nothing matches (iteration k costs ~k, sum ~ n^2/2).
      (If ALL match, index stays 0 and each iteration is O(1): that case is O(n) - best case.)
b) removeAll_B: head loop removes leading matches (<= n pointer steps), then ONE traversal with current/current.next:
      each step either unlinks one node or advances by one, so total <= n steps, each O(1)  =>  O(n).
      Single pass, no restarts. Space O(1).
c) Last element: singly list with only head: walk to the end = O(n).
   Doubly list with tail pointer: tail is stored => O(1).   Cause: direct access to the end via tail pointer.

RE-EXAM 2026 Q1
   fetchNode(i): O(n) (walk i links).
   containsDuplicates_V1: outer i = 0..n-1 (fetchNode(i) = O(i)); inner j = i+1..n-1 each fetchNode(j) = O(j)
      => sum over i, j>i of j ~ n^3/6  =>  O(n^3)   (n^2 pairs x O(n) lookup each)
   containsDuplicates_V2: pairs (current, runner) = n(n-1)/2, each O(1) pointer step  =>  O(n^2); V2 is a factor n faster.
      (Hash set would give O(n) expected.)
   Delete LAST element: singly + tail ref: need predecessor of tail -> walk from head, O(n); doubly + tail: tail.prev, O(1).
```

### Worked analysis: funcA / funcB / funcC (exam 2025) and cocktail sort (exam 2024) (`worked-analysis-2025-funcs`)

Aliases: funcA funcB funcC, exam 2025 algorithm analysis, myAlgorithm, cocktail shaker sort, bidirectional bubble sort, bubble sort analysis, trace algorithm, what does this function do, hvad gør funktionen, exam 2024 question 1

Complexity: funcA O(n); funcB Theta(n^2); funcC O(n^2) worst (all even), O(n) best (all odd); cocktail sort O(n^2) worst, O(n) best

Notes: Answer pattern for these tasks: (a) trace with the given input, (b) one-sentence purpose, (c) Big-O + which input is worst case. For {3, 5, 2}: funcA = 10, funcB = 20, funcC = 3.

```text
funcA(values): sum of all elements.     n iterations                       -> O(n) always.
funcB(values): sum over ALL pairs i < j of (values[i] + values[j]).
      inner iterations: (n-1) + (n-2) + ... + 0 = n(n-1)/2                 -> Theta(n^2), independent of values.
      {3,5,2}: (3+5) + (3+2) + (5+2) = 8 + 5 + 7 = 20
funcC(values): for each EVEN element at index i it counts i + 1 steps (j = 0..i).
      worst: all even -> 1 + 2 + ... + n = n(n+1)/2                        -> O(n^2)
      best: all odd -> only the n parity tests                             -> O(n)
      {3,5,2}: only index 2 is even -> j = 0,1,2 -> count = 3
funcA({3,5,2}) = 3 + 5 + 2 = 10

MyAlgorithm 2024 = cocktail shaker sort (bidirectional bubble sort): each pass of the for loop moves the
largest element right AND the smallest left; stops when a whole pass swaps nothing.
      A = [2,4,3,7,1]. Worst case input: reverse sorted. Passes ~ n/2 + 1, each pass ~ 2(n-1) comparisons
      -> about n^2 comparisons: O(n^2). Best case (already sorted): one pass, O(n).
      Optimisations: shrink the range after each pass; stop the for loop at n/2; neither changes worst-case O(n^2).
```

