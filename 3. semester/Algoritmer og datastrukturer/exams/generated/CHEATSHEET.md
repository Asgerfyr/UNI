# Cheat sheet (generated, do not edit)

Answer templates (prose for Word) are in `ANSWERS.md`.

## basics

### Swap two elements (`swap`)

Aliases: swap, exchange, byt, ombyt, bytte, swap elements, swap array elements

Complexity: O(1) time, O(1) extra space

Notes: Needs a temporary variable. Used by sorting and heap code.

```text
# swap(A, i, j): exchanges the elements at positions i and j of array A, in place.
# Input: array A, valid indices i and j. Output: nothing (A is modified).
# Data flow: copy A[i] aside, overwrite A[i] with A[j], then put the saved value in A[j].
function swap(A, i, j):
    tmp = A[i]          # save A[i], otherwise it is lost when overwritten
    A[i] = A[j]         # A[j] value now in both slots
    A[j] = tmp          # restore the saved old A[i] into slot j
```

### Linear search (`linear-search`)

Aliases: sequential search, linear find, lineaer soegning, lineær søgning, sekventiel søgning, find element

Complexity: best O(1), avg O(n), worst O(n); extra space O(1)

Notes: Works on unsorted data. Returns index or -1 when not found.

```text
# linearSearch: finds x in an unsorted array by checking every position in order.
# Input: array A, its length n, value x. Output: first index with A[i] == x, else -1.
# Data flow: scans A from left to right; stops at the first match (best O(1), worst n).
function linearSearch(A, n, x):
    for i = 0 to n - 1:         # i = next index to inspect; all before i are not x
        if A[i] == x:           # match found
            return i            # return the position (first occurrence)
    return -1                   # whole array scanned, x is not present
```

### Binary search (iterative) (`binary-search-iterative`)

Aliases: binary search, binær søgning, binaer soegning, halveringssøgning, bisection, binary search loop, binær søgning iterativ

Complexity: O(log n) time, O(1) extra space

Notes: Array must be sorted. Use lo + (hi - lo) / 2 to avoid overflow. Returns index or -1.

```text
# binarySearch: finds x in a SORTED array by repeatedly halving the search range.
# Input: sorted array A, length n, value x. Output: index of x, or -1 if absent.
# Data flow: x can only lie in A[lo..hi]; each step compares the middle and discards half.
function binarySearch(A, n, x):
    lo = 0                              # left end of the range still possible
    hi = n - 1                          # right end (inclusive); n == 0 gives hi = -1, no loop
    while lo <= hi:                     # range A[lo..hi] is non-empty
        mid = lo + (hi - lo) / 2        # middle index; this form cannot overflow
        if A[mid] == x:
            return mid                  # found
        else if A[mid] < x:
            lo = mid + 1                # x is larger: it can only be right of mid
        else:
            hi = mid - 1                # x is smaller: it can only be left of mid
    return -1                           # range became empty: x is not present
```

### Minimum of array (`array-min`)

Aliases: min of array, find min, smallest element, minimum, mindste element, find mindste, findmin

Complexity: O(n) time, O(1) extra space

Notes: Array must be non-empty. Returns the index of the smallest element.

```text
# findMin: finds the position of the smallest element of a non-empty array.
# Input: array A, length n >= 1. Output: index m with A[m] minimal (first one on ties).
# Data flow: scans left to right; m always indexes the minimum of A[0..i-1].
function findMin(A, n):
    m = 0                       # start: A[0] is the minimum of the first 1 element
    for i = 1 to n - 1:         # invariant: A[m] is the smallest of A[0..i-1]
        if A[i] < A[m]:         # strictly smaller, so ties keep the earlier index
            m = i               # new minimum found
    return m                    # index (not value) of the minimum
```

### Maximum of array (`array-max`)

Aliases: max of array, find max, largest element, maximum, største element, find største, findmax

Complexity: O(n) time, O(1) extra space

Notes: Array must be non-empty. Returns the index of the largest element.

```text
# findMax: finds the position of the largest element of a non-empty array.
# Input: array A, length n >= 1. Output: index m with A[m] maximal (first one on ties).
# Data flow: scans left to right; m always indexes the maximum of A[0..i-1].
function findMax(A, n):
    m = 0                       # start: A[0] is the maximum of the first 1 element
    for i = 1 to n - 1:         # invariant: A[m] is the largest of A[0..i-1]
        if A[i] > A[m]:         # strictly larger, so ties keep the earlier index
            m = i               # new maximum found
    return m                    # index (not value) of the maximum
```

## linear

### Dynamic array: push_back with doubling (`dynarray-push-back`)

Aliases: dynamic array, dynamisk array, array list, arraylist, vector push_back, resizable array, append, grow array, fordobling

Complexity: push_back amortised O(1), worst single call O(n) (resize); access by index O(1); space O(n)

Notes: Double capacity when size == capacity (start at 1 if 0). Doubling gives total n pushes = O(n) work, so O(1) amortised. Growing by a constant +k would be O(n) amortised.

```text
# push_back(x): appends x to a dynamic array, doubling the capacity when it is full.
# State: data = backing array, size = elements used, capacity = slots allocated.
# Effect: x ends up at index size (old size); size grows by 1; maybe data is replaced.
# Data flow: if full, copy into an array twice as big; then write x at the first free slot.
function push_back(x):
    if size == capacity:                # no free slot left, must grow
        newCap = 2 * capacity           # use 1 if capacity == 0
        B = new array of size newCap
        for i = 0 to size - 1:          # copy the old elements: O(size), rare
            B[i] = data[i]
        data = B                        # switch to the bigger array (free the old one)
        capacity = newCap
    data[size] = x                      # size = index of the first free slot
    size = size + 1                     # one more element in use
```

### Dynamic array: insert at index (`dynarray-insert-at`)

Aliases: array insert, insert at position, indsaet i array, indsaet paa indeks, shift right, vector insert

Complexity: O(n) worst/avg (shift n-index elements), O(1) at the end (amortised); best case insert at end

Notes: Valid index is 0..size (size = append). Shift from the back to avoid overwriting. Grow first if full (needs: dynarray-push-back resize).

```text
# insertAt(index, x): inserts x at position index, shifting later elements one step right.
# Input: index in 0..size (size = append), value x. Effect: size grows by 1; error if bad index.
# Data flow: grow if full; copy elements from the back to open a gap; write x into the gap.
function insertAt(index, x):
    if index < 0 or index > size:       # index == size is allowed (append)
        error "index out of range"
    if size == capacity:
        grow()                       # double capacity (see push_back)
    for i = size down to index + 1:     # go from the back so nothing is overwritten
        data[i] = data[i - 1]           # move element one step right
    data[index] = x                     # the gap at index is now free
    size = size + 1
```

### Dynamic array: erase at index (`dynarray-erase-at`)

Aliases: array delete, remove at index, slet fra array, fjern element, shift left, vector erase

Complexity: O(n) worst/avg (shift left), O(1) for the last element

Notes: Valid index 0..size-1. Shift from the front. Optionally shrink when size < capacity/4 (not capacity/2, avoids thrashing).

```text
# eraseAt(index): removes the element at index, shifting later elements one step left.
# Input: index in 0..size-1. Effect: size shrinks by 1; error if bad index. Order is kept.
# Data flow: copy each later element over its predecessor, front to back; drop the last slot.
function eraseAt(index):
    if index < 0 or index >= size:      # size itself is NOT valid here
        error "index out of range"
    for i = index to size - 2:          # last move is data[size-2] = data[size-1]
        data[i] = data[i + 1]           # overwrite the removed element, then close the gap
    size = size - 1                     # old last slot is now unused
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
# Node and LinkedList: the skeleton used by all singly linked list snippets.
# Node = one element plus a pointer to the next node (null at the end).
# LinkedList = head (first node), optional tail (last node), size (number of nodes).
class Node:
    value               # the stored element
    next = null         # following node, null for the last one

class LinkedList:
    head = null         # first node; null means the list is empty
    tail = null        # optional: last node, makes push_back O(1)
    size = 0            # number of nodes, keeps size() O(1)
```

### Singly linked list: push_front (insert at head) (`sll-push-front`)

Aliases: insert at head, prepend, add first, indsaet forrest, tilfoej foerst, addFirst, insert front

Complexity: O(1)

Notes: Works for empty list. With a tail pointer: if the list was empty, tail = new node too.

```text
# push_front(x): inserts x as the new first node of the list.
# Input: value x. Effect: head becomes the new node; size grows by 1; tail set if list was empty.
# Data flow: new node points at the old head, then head is moved to the new node.
function push_front(x):
    n = new Node(x)                 # fresh node, next is null for now
    n.next = head                   # link first, so the old list is not lost
    head = n                        # n is now the first node
    if tail == null:                # list was empty: the new node is also the last
        tail = n
    size = size + 1
```

### Singly linked list: push_back without tail pointer (`sll-push-back`)

Aliases: append, insert at end, add last, addLast, tilfoej bagerst, indsaet bagerst, insert back no tail

Complexity: O(n) (walk to the last node)

Notes: Special case: empty list. Stop at cur.next == null, not cur == null, otherwise you lose the last node.

```text
# push_back(x): appends x at the end of a list that has NO tail pointer (walks to the end).
# Input: value x. Effect: x becomes the last node; size grows by 1. Time O(n).
# Data flow: if empty, x becomes head; otherwise walk to the last node and link x after it.
function push_back(x):
    n = new Node(x)                     # next is null, so it is a valid last node
    if head == null:                    # empty list: new node is the whole list
        head = n
    else:
        cur = head
        while cur.next != null:         # stop AT the last node, not after it
            cur = cur.next
        cur.next = n                    # attach after the old last node
    size = size + 1
```

### Singly linked list: push_back with tail pointer (`sll-push-back-tail`)

Aliases: append with tail, enqueue linked, add last O(1), tail insert, tilfoej bagerst med hale, tail pointer

Complexity: O(1)

Notes: Empty list: head and tail both become the new node. Deleting the last node needs tail updated (SLL cannot step back, O(n)).

```text
# push_back(x): appends x in O(1) using the tail pointer.
# Input: value x. Effect: x becomes the last node and the new tail; size grows by 1.
# Data flow: link x after the old tail (or make it head if empty), then move tail to x.
function push_back(x):
    n = new Node(x)                 # next is null
    if tail == null:                # empty list: n is both first and last
        head = n
        tail = n
    else:
        tail.next = n               # link after the old last node
        tail = n                    # n is the new last node
    size = size + 1
```

### Singly linked list: getNodeAt(index) (`sll-get-node-at`)

Aliases: get node at index, get i-th node, access by index linked list, indeksadgang, nth node, get(index), traverse to index

Complexity: O(index) = O(n) worst, O(1) best (index 0)

Notes: Returns null if index >= size (or negative). This is the exam helper; indexing a linked list is why index-based loops become O(n^2).

```text
# getNodeAt(index): returns the node at position index (0 = head), or null if out of range.
# Input: index >= 0. Output: node pointer or null. No modification.
# Data flow: starts at head and follows next index times; stops early at the end of the list.
function getNodeAt(index):
    current = head                              # node at position count
    count = 0                                   # position of current
    while current != null and count < index:    # stop at the end or when count reaches index
        current = current.next
        count = count + 1
    return current                              # null if the list was shorter than index + 1
```

### Singly linked list: count nodes by traversal (`sll-size-count`)

Aliases: length, size, laengde, antal elementer, count nodes, list length

Complexity: O(n); O(1) if size is stored as a member

Notes: Use only if there is no size member. Also the template for any full traversal (sum, max, print).

```text
# countNodes(): counts the nodes by walking the whole list (use when there is no size member).
# Input: none (uses head). Output: number of nodes. No modification.
# Data flow: cur visits each node once from head to the null end; count is incremented per node.
function countNodes():
    count = 0                       # nodes seen so far
    cur = head
    while cur != null:              # null = past the last node
        count = count + 1
        cur = cur.next              # step to the next node (progress)
    return count                    # empty list returns 0
```

### Singly linked list: find value (linear search) (`sll-find`)

Aliases: search, contains, lookup, soeg, find element, linear search linked list, indeholder

Complexity: O(n) worst/avg, O(1) best (first node)

Notes: Returns the node (or null). Return index instead by counting alongside.

```text
# find(x): returns the first node whose value equals x, or null if there is none.
# Input: value x. Output: node pointer or null. No modification.
# Data flow: walks from head to the end, comparing each node's value with x.
function find(x):
    cur = head                  # node being examined
    while cur != null:          # null = past the last node
        if cur.value == x:
            return cur          # first match
        cur = cur.next          # step forward
    return null                 # every node checked, x not in list
```

### Singly linked list: insert after a given node (`sll-insert-after`)

Aliases: insert after node, insertAfter, indsaet efter knude, splice in, insert in middle, insert at position

Complexity: O(1) given the node; O(n) if you first have to find it via index

Notes: Order matters: set n.next BEFORE p.next = n. Insert at index i: p = getNodeAt(i-1) (i == 0 is push_front). If p was tail, update tail.

```text
# insertAfter(p, x): inserts a new node with value x directly after node p, in O(1).
# Input: node p (not null, must be in the list), value x. Effect: size grows by 1.
# Data flow: new node takes over p's successor, then p points to the new node.
function insertAfter(p, x):
    n = new Node(x)
    n.next = p.next             # first: n continues where p used to continue
    p.next = n                  # then: p points to n (reverse order would lose the rest)
    if tail == p:               # p was the last node, so n is the new last
        tail = n
    size = size + 1
```

### Singly linked list: deleteNodeAt(index) (`sll-delete-at-index`)

Aliases: delete at index, remove at index, slet knude, fjern paa indeks, deleteNodeAt, erase index, delete node

Complexity: O(index) = O(n) worst (finding the predecessor), unlink itself O(1); index 0 is O(1)

Notes: Exam style: index 0 is special (head). Guard previous != null and previous.next != null. Only decrement size if a node was really removed (the exam version does not guard).

```text
# deleteNodeAt(index): removes the node at position index (0 = head); does nothing if out of range.
# Input: index >= 0. Effect: node is unlinked; size shrinks by 1 only if a node was removed.
# Data flow: index 0 moves head; otherwise find the predecessor and skip over its next node.
function deleteNodeAt(index):
    if index == 0:                          # head has no predecessor: special case
        if head != null:                    # empty list: nothing to remove
            head = head.next                # second node (or null) becomes head
            size = size - 1
    else:
        previous = getNodeAt(index - 1)     # node BEFORE the one to delete
        if previous != null and previous.next != null:   # both previous and the target exist
            previous.next = previous.next.next           # bypass the target node
            size = size - 1
```

### Singly linked list: delete first node with value (`sll-delete-by-value`)

Aliases: remove value, delete by value, remove first occurrence, slet vaerdi, fjern foerste forekomst, erase value, remove element

Complexity: O(n) worst/avg, O(1) best (value at head)

Notes: Keep a pointer to the node BEFORE the candidate (look at cur.next). Head is a special case. Update tail if the last node is removed.

```text
# deleteValue(x): removes the first node whose value equals x.
# Input: value x. Output: true if a node was removed, false if x was not in the list.
# Data flow: handle head separately; else cur trails one node behind the candidate (cur.next).
function deleteValue(x):
    if head == null:                    # empty list
        return false
    if head.value == x:                 # head match: no predecessor exists
        head = head.next
        if head == null:                # list became empty
            tail = null
        size = size - 1
        return true
    cur = head                          # invariant: no node up to cur holds x
    while cur.next != null and cur.next.value != x:   # look one node ahead
        cur = cur.next
    if cur.next == null:                # reached the end without a match
        return false
    if cur.next == tail:                # removing the last node: cur becomes last
        tail = cur
    cur.next = cur.next.next            # bypass the matching node
    size = size - 1
    return true
```

### Singly linked list: removeAll(target) in one pass (`sll-remove-all`)

Aliases: remove all, delete all occurrences, fjern alle, slet alle forekomster, removeAll, pointer based approach, filter list

Complexity: O(n) time, O(1) extra space. Index-based version (getNodeAt + deleteNodeAt in a loop) is O(n^2).

Notes: Exam 2026 spring Q1. First strip matching heads, then look one node ahead (cur.next) so cur only advances when nothing was deleted (consecutive matches!). Update tail if last removed.

```text
# removeAll(target): removes every node whose value equals target, in one pass, O(1) space.
# Input: value target. Effect: matching nodes unlinked; size and tail updated.
# Data flow: first drop matching nodes at the head; then cur looks at cur.next and either
# deletes it (cur stays, next one may also match) or advances.
function removeAll(target):
    while head != null and head.value == target:    # strip all matching heads
        head = head.next
        size = size - 1
    if head == null:                    # everything was removed
        tail = null
        return
    cur = head                          # invariant: cur.value != target, nodes up to cur are kept
    while cur.next != null:
        if cur.next.value == target:
            cur.next = cur.next.next    # unlink; do NOT advance (new next may match too)
            size = size - 1
        else:
            cur = cur.next              # next is kept: move on
    tail = cur                          # cur ended on the last remaining node
```

### Singly linked list: reverse in place (`sll-reverse`)

Aliases: reverse list, reverse linked list, vend liste, omvendt liste, invert list, reverse pointers

Complexity: O(n) time, O(1) extra space

Notes: Save next BEFORE overwriting cur.next. Afterwards head = prev (old tail); new tail is the old head. Empty/single list works unchanged.

```text
# reverse(): reverses the list in place by flipping every next pointer.
# Input: none (uses head). Effect: head = old last node, tail = old head. O(n) time, O(1) space.
# Data flow: prev = already reversed part, cur = first node not yet processed.
function reverse():
    prev = null                 # reversed part starts empty
    cur = head                  # first unprocessed node
    tail = head                 # old head ends up last (null for empty list)
    while cur != null:
        nxt = cur.next          # save the rest BEFORE overwriting cur.next
        cur.next = prev         # flip the pointer backwards
        prev = cur              # cur joins the reversed part
        cur = nxt               # continue with the saved rest
    head = prev                 # prev is the old last node = new head
```

### Doubly linked list: insert after node (head and tail) (`dll-insert-after`)

Aliases: doubly linked list, dobbelthaegtet liste, DLL, insert doubly, prev next pointers, indsaet efter, double linked list

Complexity: O(1) given the node

Notes: Four pointers change: n.prev, n.next, p.next.prev (or tail), p.next. Node has prev and next. p == null means insert at front (handle separately).

```text
# insertAfter(p, x): inserts x after node p in a doubly linked list, in O(1).
# Input: node p (not null, in the list), value x. Effect: size grows by 1; tail updated if p was last.
# Data flow: set the new node's two pointers, then fix the neighbours' pointers back to it.
function insertAfter(p, x):
    n = new Node(x)
    n.prev = p                      # n sits right after p
    n.next = p.next                 # n points on to p's old successor
    if p.next != null:
        p.next.prev = n             # old successor now points back to n
    else:
        tail = n                    # p was last, so n is the new last
    p.next = n                      # finally link p forward to n
    size = size + 1
```

### Doubly linked list: delete a given node (`dll-delete-node`)

Aliases: delete doubly, unlink node, remove node dll, slet knude dobbelthaegtet, erase node, unlink

Complexity: O(1) given the node (a SLL needs O(n) to find the predecessor)

Notes: Handle the node being head and/or tail. This is the main advantage of DLL.

```text
# deleteNode(p): unlinks node p from a doubly linked list in O(1) and frees it.
# Input: node p (not null, in the list). Effect: head/tail updated if p was an end; size shrinks by 1.
# Data flow: make p's predecessor skip p, make p's successor skip p, then free p.
function deleteNode(p):
    if p.prev != null:
        p.prev.next = p.next        # predecessor now points past p
    else:
        head = p.next               # p was the first: head moves on
    if p.next != null:
        p.next.prev = p.prev        # successor now points back past p
    else:
        tail = p.prev               # p was the last: tail moves back
    delete p
    size = size - 1
```

### Stack (array): push, pop, peek (`stack-array`)

Aliases: stak, stack, LIFO, last in first out, array stack, push pop top, stack array

Complexity: push O(1) amortised (O(1) if fixed capacity), pop O(1), peek O(1), isEmpty O(1); space O(n)

Notes: Top is at index size-1. pop on empty = error/underflow. Grow like a dynamic array if there is no fixed capacity.

```text
# Stack in an array (LIFO): push adds on top, pop removes the top, peek reads it.
# State: A = array, size = number of elements, top element is A[size - 1].
# Data flow: all three operations touch only the end of the used part, so each is O(1).
function push(x):
    if size == capacity:            # full: enlarge like a dynamic array
        grow()
    A[size] = x                     # first free slot becomes the new top
    size = size + 1

function pop():                     # returns and removes the top element
    if size == 0:                   # underflow
        error "stack empty"
    size = size - 1                 # shrink first: A[size] is now the old top
    return A[size]

function peek():                    # returns the top element without removing it
    if size == 0:
        error "stack empty"
    return A[size - 1]              # top is the last used slot
```

### Stack (linked list): push, pop, peek (`stack-linked`)

Aliases: stak hægtet, linked stack, stack linked list, LIFO linked, push front pop front

Complexity: push O(1), pop O(1), peek O(1) worst case (no resize); space O(n) plus a pointer per element

Notes: Top = head: push is push_front, pop removes head. No amortisation needed, unlike the array version.

```text
# Stack as a linked list (LIFO): the top is the head, so every operation is O(1).
# State: head = top node (null when empty), size = number of nodes.
# Data flow: push links a new node in front of head; pop takes the value and moves head on.
function push(x):
    n = new Node(x)
    n.next = head                   # new node points to the old top
    head = n                        # and becomes the top
    size = size + 1

function pop():                     # returns and removes the top element
    if head == null:                # underflow
        error "stack empty"
    x = head.value                  # save the value before the node is dropped
    head = head.next                # second node becomes the top
    size = size - 1
    return x

function peek():                    # returns the top element without removing it
    if head == null:
        error "stack empty"
    return head.value
```

### Queue (circular array): enqueue, dequeue (`queue-circular-array`)

Aliases: kø, queue, FIFO, first in first out, ring buffer, circular buffer, cirkulaer kø, array queue

Complexity: enqueue O(1), dequeue O(1), peek O(1) (fixed capacity; O(1) amortised if it doubles); space O(capacity)

Notes: Keep front index and size (distinguishes full from empty). Back slot = (front + size) % cap. Growing a circular array must copy in logical order starting at front.

```text
# Queue (FIFO) in a circular array: enqueue at the back, dequeue at the front, both O(1).
# State: A = array of size capacity, front = index of the first element, size = element count.
# Data flow: elements occupy A[front], A[front+1], ... wrapping mod capacity; no shifting needed.
function enqueue(x):
    if size == capacity:
        error "queue full"          # or grow, copying A[(front+i) % cap]
    A[(front + size) % capacity] = x    # first free slot after the last element (wraps around)
    size = size + 1

function dequeue():                 # returns and removes the oldest element
    if size == 0:
        error "queue empty"
    x = A[front]                    # oldest element
    front = (front + 1) % capacity  # advance front, wrapping past the end
    size = size - 1
    return x
```

### Queue (linked list with tail): enqueue, dequeue (`queue-linked`)

Aliases: kø hægtet, linked queue, queue linked list, FIFO linked, enqueue dequeue

Complexity: enqueue O(1), dequeue O(1), peek O(1); space O(n)

Notes: Enqueue at tail, dequeue at head (the opposite is O(n) in a SLL). When the last node is dequeued set tail = null too.

```text
# Queue (FIFO) as a linked list: enqueue at the tail, dequeue at the head, both O(1).
# State: head = oldest node, tail = newest node (both null when empty), size = node count.
# Data flow: new nodes are linked after tail; dequeue takes the value from head and moves head on.
function enqueue(x):
    n = new Node(x)
    if tail == null:                # empty queue: n is also the head
        head = n
    else:
        tail.next = n               # link after the current last node
    tail = n                        # n is the new last node
    size = size + 1

function dequeue():                 # returns and removes the oldest element
    if head == null:
        error "queue empty"
    x = head.value
    head = head.next                # second node becomes the front
    if head == null:                # queue became empty: tail would dangle
        tail = null
    size = size - 1
    return x
```

### Deque (doubly linked list): push/pop at both ends (`deque-dll`)

Aliases: deque, double ended queue, dobbeltendet kø, dequeue both ends, push_front pop_back, addFirst addLast removeFirst removeLast

Complexity: pushFront, pushBack, popFront, popBack all O(1); space O(n)

Notes: Needs a DLL with head AND tail (SLL cannot pop_back in O(1)). Circular array also works, all four ops O(1) amortised. Empty-after-pop: both pointers null.

```text
# Deque (double-ended queue) as a doubly linked list: add/remove at both ends in O(1).
# State: head = front node, tail = back node (both null when empty); each node has prev and next.
# Data flow: every operation fixes the end pointer and the one neighbour link; the empty case
# (head == null or tail == null) is handled by setting the other end pointer too.
function pushFront(x):
    n = new Node(x)
    n.next = head                   # n goes in front of the old head
    if head != null:
        head.prev = n               # old head points back to n
    else:
        tail = n                    # list was empty: n is also the tail
    head = n

function pushBack(x):
    n = new Node(x)
    n.prev = tail                   # n goes behind the old tail
    if tail != null:
        tail.next = n               # old tail points forward to n
    else:
        head = n                    # list was empty: n is also the head
    tail = n

function popFront():                # returns and removes the front element
    if head == null: error "empty"
    x = head.value
    head = head.next                # second node becomes the front
    if head != null: head.prev = null   # new head has no predecessor
    else: tail = null               # list became empty
    return x

function popBack():                 # returns and removes the back element
    if tail == null: error "empty"
    x = tail.value
    tail = tail.prev                # second last node becomes the back
    if tail != null: tail.next = null   # new tail has no successor
    else: head = null               # list became empty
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
// STL cheat sheet: vector, list, stack, queue, deque and their main operations with costs.
// Shows: add/remove at the ends, insert/erase in the middle, and each container's interface.
// Data flow: each block is an independent example; pop on stack/queue does NOT return the value.
#include <vector>
#include <list>
#include <stack>
#include <queue>
#include <deque>

std::vector<int> v = {3, 1, 2};    // dynamic array, v[i] is O(1)
v.push_back(4);  v.pop_back();     // add/remove at the back: O(1) amortised
v.insert(v.begin() + 1, 9);        // O(n)
v.erase(v.begin());                // O(n)
int n = v.size();                  // number of elements

std::list<int> l;                  // doubly linked
l.push_front(1);  l.push_back(2);  // O(1) at both ends
l.remove(2);                       // removes all with value 2
l.reverse();                       // reverses in place, O(n)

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
# hash(k, m): maps integer key k to a bucket index in 0..m-1 (division method).
# Input: integer key k (may be negative), table size m > 0. Output: index in [0, m-1].
# Data flow: k mod m, then +m and mod m again so a negative remainder becomes non-negative.
function hash(k, m):
    return ((k mod m) + m) mod m    # mod of a negative k can be negative; +m fixes the range
```

### Hash function: string polynomial (Horner) (`hash-string-horner`)

Aliases: string hash, polynomial hash, horner, horner's rule, hash string, streng hash, djb2, rolling hash base

Complexity: O(length of string)

Notes: h = s0*B^(L-1) + ... + s(L-1) via Horner, mod m at every step to avoid overflow. B = 31 or 33, m prime. Summing characters alone is a bad hash (anagrams collide).

```text
# hashString(s, m): hash of a string into 0..m-1 using a polynomial (Horner's rule).
# Input: string s, table size m (prime is best). Output: integer in [0, m-1].
# Data flow: processes characters left to right; h = h*31 + char, reduced mod m each step.
function hashString(s, m):
    h = 0                               # empty string hashes to 0
    for i = 0 to length(s) - 1:         # i = next character to mix in
        h = (h * 31 + s[i]) mod m       # shift previous chars by base 31, add this one; mod keeps h small
    return h                            # position matters, so anagrams usually differ
```

### Hash table, separate chaining: insert (`hash-chaining-insert`)

Aliases: chaining, separate chaining, kædning, kaedning, hash table insert, hashtabel indsaet, buckets, put

Complexity: avg O(1 + n/m) = O(1) with load factor bounded; worst O(n) (all keys in one bucket)

Notes: T = array of m lists. Search the bucket first to avoid duplicates (update value). Insert at the front of the bucket list = O(1). Rehash when n/m > ~1.

```text
# insert(key, value): puts a (key, value) pair into a table with separate chaining.
# State: T = array of m bucket lists, n = number of stored pairs.
# Effect: if key exists its value is overwritten, otherwise a new pair is added.
# Data flow: hash picks bucket i; scan that list for key; if absent add at the list front.
function insert(key, value):
    i = hash(key) mod m                 # bucket index for this key
    for node in T[i]:                   # only this one list can hold the key
        if node.key == key:             # duplicate keys are not allowed
            node.value = value          # update the existing entry instead
            return                      # n unchanged
    T[i].push_front((key, value))       # new key: O(1) insert at the front of the list
    n = n + 1                           # one more stored pair (load factor n/m grows)
```

### Hash table, separate chaining: find (`hash-chaining-find`)

Aliases: hash lookup, hash search, get, contains hash, hashtabel soeg, hashtabel find, lookup chaining

Complexity: avg O(1 + n/m), worst O(n)

Notes: Returns pointer/null here. Cost of unsuccessful search ~ load factor, successful ~ 1 + load/2.

```text
# find(key): looks up key in a separate-chaining table.
# Input: key. Output: the stored value, or null if key is absent. No modification.
# Data flow: hash picks bucket i; scans only that list; cost ~ length of the list.
function find(key):
    i = hash(key) mod m             # the only bucket that can contain key
    for node in T[i]:               # walk the chain
        if node.key == key:         # compare keys (not hashes)
            return node.value       # found
    return null                     # chain ended without a match: key absent
```

### Hash table, separate chaining: erase (`hash-chaining-erase`)

Aliases: hash delete, hash remove, hashtabel slet, remove key, delete key chaining

Complexity: avg O(1 + n/m), worst O(n)

Notes: No tombstones needed with chaining: just unlink from the bucket list.

```text
# erase(key): removes key from a separate-chaining table.
# Input: key. Output: true if a pair was removed, false if key was absent.
# Data flow: hash picks bucket i; scan its list; unlink the matching node.
function erase(key):
    i = hash(key) mod m                 # bucket that would hold key
    for node in T[i]:
        if node.key == key:
            remove node from T[i]       # unlink from the list; no tombstone needed
            n = n - 1                   # one fewer stored pair
            return true
    return false                        # not found, table unchanged
```

### Open addressing, linear probing: insert (`hash-linear-probing-insert`)

Aliases: open addressing, linear probing, lineaer probing, aaben adressering, probe sequence, hash insert probing, closed hashing

Complexity: expected O(1/(1-a)) probes for load a = n/m < 1; worst O(m); needs n < m

Notes: Probe i, i+1, i+2 ... mod m. States EMPTY / USED / DELETED. Remember the first DELETED slot but keep searching until EMPTY to rule out a duplicate. Primary clustering. Keep load < 0.5-0.7.

```text
# insert(key): adds key to an open-addressing table using linear probing.
# State: K[0..m-1] keys, state[j] in EMPTY / USED / DELETED, n = used count (needs n < m).
# Effect: nothing if key is already present; otherwise stores it in the first reusable slot.
# Data flow: probes i, i+1, ... (mod m); remembers the first DELETED slot but keeps going
# until EMPTY, because the key could still be further along the probe chain.
function insert(key):
    i = hash(key) mod m                  # home slot, start of the probe sequence
    slot = -1                            # first reusable slot (-1 = none seen yet)
    for step = 0 to m - 1:               # at most m probes, visits every slot once
        j = (i + step) mod m             # slot probed in this step (wraps around)
        if state[j] == EMPTY:            # chain ends here: key is certainly not stored
            if slot == -1:
                slot = j                 # no tombstone earlier, use this empty slot
            break
        if state[j] == DELETED:          # tombstone: reusable, but key may lie further on
            if slot == -1:
                slot = j                 # remember only the first one
        else if K[j] == key:             # USED slot with the same key
            return                       # already present, do nothing
    if slot == -1:                       # no EMPTY or DELETED slot in m probes
        error "table full"
    K[slot] = key                        # store the key
    state[slot] = USED                   # mark the slot as occupied
    n = n + 1                            # one more key
```

### Open addressing, linear probing: find (`hash-linear-probing-find`)

Aliases: probing search, probing lookup, open addressing find, hash find probing, soeg probing, contains open addressing

Complexity: expected O(1/(1-a)) unsuccessful, O((1/a) ln(1/(1-a))) successful (uniform probing); worst O(m)

Notes: Stop at EMPTY (not at DELETED!). Loop at most m steps, otherwise a table without EMPTY slots loops forever. Returns index or -1.

```text
# find(key): looks up key in an open-addressing table (linear probing).
# Input: key. Output: slot index j with K[j] == key, or -1 if absent. No modification.
# Data flow: follows the same probe sequence as insert; EMPTY means the chain ended.
function find(key):
    i = hash(key) mod m                       # home slot
    for step = 0 to m - 1:                    # at most m probes, so a full table cannot loop forever
        j = (i + step) mod m                  # slot probed in this step
        if state[j] == EMPTY:                 # stop here: key would have been placed at or before this slot
            return -1
        if state[j] == USED and K[j] == key:  # DELETED slots are skipped, not stopped at
            return j
    return -1                                 # probed all m slots without a match
```

### Open addressing: erase with tombstones (DELETED) (`hash-linear-probing-erase`)

Aliases: tombstone, tombstones, lazy deletion, markeret som slettet, delete open addressing, hash remove probing, deleted marker

Complexity: same as find: expected O(1/(1-a)), worst O(m)

Notes: NEVER set the slot back to EMPTY: it would cut the probe chain and later finds would miss keys. Tombstones count towards the load when deciding to rehash. needs: hash-linear-probing-find

```text
# erase(key): deletes key from an open-addressing table using a tombstone.
# Input: key. Output: true if key was removed, false if it was not present.
# Data flow: find locates the slot j; mark it DELETED (not EMPTY) so probe chains stay intact.
function erase(key):
    j = find(key)               # slot of key, or -1
    if j == -1:
        return false            # key absent, nothing to do
    state[j] = DELETED          # tombstone: later finds continue past this slot
    n = n - 1                   # one fewer live key (tombstones still count for rehash load)
    return true
```

### Quadratic probing: probe sequence (`hash-quadratic-probing`)

Aliases: quadratic probing, kvadratisk probing, probe i^2, secondary clustering, quadratic probe sequence

Complexity: same as open addressing: expected O(1) at load < 0.5; worst O(m)

Notes: j = (h + c1*s + c2*s^2) mod m, typically h + s^2. Guaranteed to find a free slot only if m is prime and load < 0.5 (or m = 2^k with c1 = c2 = 1/2). Removes primary clustering, has secondary clustering.

```text
# probe(key, s): slot index tried in probe number s (s = 0, 1, 2, ...) with quadratic probing.
# Input: key, probe number s. Output: slot in [0, m-1]. Pure function, no table access.
# Data flow: start at the home slot hash(key), then jump by s squared, wrapping mod m.
function probe(key, s):
    return (hash(key) + s * s) mod m    # s = 0 is the home slot; offsets grow 0, 1, 4, 9, ...
# e.g. h = 5, m = 11: 5, 6, 9, 3, 10, 8, ...
```

### Double hashing: probe sequence (`hash-double-hashing`)

Aliases: double hashing, dobbelt hashing, second hash function, h2, double hash probe, rehashing probe

Complexity: expected O(1/(1-a)) probes; worst O(m); closest to uniform probing

Notes: Step size h2(k) must never be 0 and must be coprime with m: use m prime and h2(k) = 1 + (k mod (m - 1)). No primary or secondary clustering.

```text
# h2 and probe: double hashing, the step size comes from a second hash of the key.
# probe(key, s) = slot tried in probe number s = 0, 1, 2, ... Output in [0, m-1].
# Data flow: start at hash(key), then jump h2(key) slots each step (wrapping mod m).
function h2(key):
    return 1 + (key mod (m - 1))    # step size in 1..m-1, never 0 (0 would stay in one slot)

function probe(key, s):
    return (hash(key) + s * h2(key)) mod m   # different keys get different step sizes
```

### Load factor and rehash (resize hash table) (`hash-rehash-load-factor`)

Aliases: load factor, belastningsfaktor, rehash, resize hash table, grow table, udvid hashtabel, alpha, lambda

Complexity: rehash O(n + m) once, amortised O(1) per insert when m doubles

Notes: load a = n/m. Rehash at a > 0.5-0.7 (open addressing, a < 1 required) or a > 1 (chaining). New m = next prime >= 2m. Must REinsert every key (hash depends on m). Rehash also clears tombstones.

```text
# rehash(): grows the table and re-inserts every live key into the new table.
# State: T = old table, m = size, n = stored count; load factor a = n / m.
# Effect: m becomes the next prime >= 2m, n is rebuilt by insert; tombstones disappear.
# Data flow: keep the old table, make an empty bigger one, insert each old entry again
# (positions must be recomputed because hash(key) mod m changes with m).
function rehash():
    old = T                               # keep the old entries
    m = nextPrime(2 * m)                  # new size: about double, prime
    T = new empty table of size m
    n = 0                                 # insert below counts the keys again
    for each entry e in old:              # skip EMPTY and DELETED
        insert(e.key, e.value)            # recompute the slot with the new m

# in insert, before adding:
#   if (n + 1) / m > maxLoad: rehash()    # keeps probe chains short; amortised O(1)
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
// STL cheat sheet: hash containers (unordered_*, average O(1)) and ordered ones (map/set, O(log n)).
// Shows: counting frequencies, find/erase, iteration, a set for duplicates, lower_bound.
// Data flow: each line is an independent usage example; names (words, x) come from the caller.
#include <unordered_map>
#include <unordered_set>
#include <map>
#include <set>

std::unordered_map<std::string, int> freq;        // word -> count, hash table, no order
for (const std::string& w : words) freq[w]++;      // inserts 0 first
auto it = freq.find("abc");                        // iterator to the entry, or end() if absent
if (it != freq.end()) std::cout << it->second;     // it->first = key, it->second = value
freq.erase("abc");                                 // remove by key (no effect if absent)
for (const auto& [k, v] : freq) { /* unordered */ }   // structured binding: key k, value v

std::unordered_set<int> seen;                      // set of ints, no duplicates
if (!seen.count(x)) seen.insert(x);                // or seen.insert(x).second
bool has = seen.find(x) != seen.end();             // membership test without inserting

std::map<int, int> ordered;                        // red-black tree, sorted keys
auto lo = ordered.lower_bound(5);                  // first key >= 5
```

## recursion

### Binary search (recursive) (`binary-search-recursive`)

Aliases: binær søgning rekursiv, binaer soegning rekursiv, recursive binary search, rekursiv binær søgning

Complexity: O(log n) time, O(log n) stack space

Notes: Array must be sorted. Call binarySearch(A, 0, n - 1, x). Returns index or -1.

```text
# binarySearch(A, lo, hi, x): finds x in the SORTED slice A[lo..hi] by recursive halving.
# Input: sorted array A, inclusive bounds lo and hi, value x. Output: index of x, or -1.
# Data flow: compare A[mid]; recurse into the one half that can still hold x.
# Call as binarySearch(A, 0, n - 1, x). Depth is O(log n).
function binarySearch(A, lo, hi, x):
    if lo > hi:                                 # base case: empty range, x is absent
        return -1
    mid = lo + (hi - lo) / 2                    # middle of the current range (no overflow)
    if A[mid] == x:
        return mid                              # base case: found
    else if A[mid] < x:
        return binarySearch(A, mid + 1, hi, x)  # x is larger: search right half
    else:
        return binarySearch(A, lo, mid - 1, x) # x is smaller: search left half
```

### Recursion template (base case + recursive case) (`recursion-template`)

Aliases: recursion, rekursion, base case, basistilfaelde, recursive case, rekursivt kald, recursive function, divide and conquer template

Complexity: time = (number of calls) * (work per call); stack space = recursion depth

Notes: 1) base case(s) that stop, 2) recursive call on a strictly smaller input, 3) combine. Missing/unreachable base case = stack overflow. Check n = 0, empty and single element.

```text
# Generic recursion skeleton: solve a problem by solving smaller copies of it.
# Input: input (any problem instance).  Output: the answer for input; no side effects.
# Data flow: stop on a small input, else split, trust solve() on each part, combine.
function solve(input):
    if input is small enough:         # base case: answered directly, no further recursion
        return directAnswer           # must be reachable, or the recursion never stops
    parts = split(input)              # every part must be strictly smaller (progress)
    results = [solve(p) for p in parts]   # trust: solve(p) returns the correct answer for p
    return combine(results)           # build the answer for input from the sub-answers
```

### Factorial (recursive) (`factorial`)

Aliases: fakultet, n!, factorial recursive, rekursiv fakultet

Complexity: time O(n), space O(n) (stack); T(n) = T(n-1) + O(1)

Notes: 0! = 1. Overflows long long for n > 20. Not tail recursive as written (multiplication after the call).

```text
# Computes n! = 1 * 2 * ... * n.  Input: n, an integer >= 0.  Output: n! (no side effects).
# Data flow: recurses down n, n-1, ..., 1, then multiplies the results on the way back up.
function factorial(n):
    if n <= 1:                        # base case: 0! = 1 and 1! = 1 (also stops n = 0)
        return 1
    return n * factorial(n - 1)       # trust: factorial(n-1) = (n-1)!, so n * (n-1)! = n!
```

### Fibonacci (naive recursion) (`fibonacci-naive`)

Aliases: fib, fibonacci, fibonaccitallene, exponential recursion, naive fibonacci, overlapping subproblems

Complexity: time O(2^n) (really Theta(phi^n), phi ~ 1.618), space O(n) stack; T(n) = T(n-1) + T(n-2) + O(1)

Notes: fib(0) = 0, fib(1) = 1. Recomputes the same subproblems; fix with memoisation (O(n)) or iteration.

```text
# n-th Fibonacci number: fib(0) = 0, fib(1) = 1, fib(n) = fib(n-1) + fib(n-2).
# Input: n >= 0.  Output: fib(n); no side effects.  Slow: same subproblems recomputed.
function fib(n):
    if n <= 1:                        # base cases: fib(0) = 0 and fib(1) = 1
        return n
    return fib(n - 1) + fib(n - 2)    # trust both calls; two calls per level => O(2^n)
```

### Fibonacci (memoised) and iterative (`fibonacci-memo`)

Aliases: fib memo, memoization, memoisering, top-down dynamic programming, dynamic programming fibonacci, fib iterative, cache

Complexity: time O(n), space O(n) memo (iterative: O(1) space)

Notes: Memo array initialised to -1 (= not computed). Each n computed once, so 2n calls total. Iterative version is bottom-up.

```text
# fib(n, memo): top-down Fibonacci with a cache.  memo has size n + 1, filled with -1.
# Returns fib(n); writes each computed value into memo so it is computed only once.
function fib(n, memo):
    if n <= 1:                        # base cases: fib(0) = 0, fib(1) = 1
        return n
    if memo[n] != -1:                 # already computed earlier: reuse it, no recursion
        return memo[n]
    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)   # trust the calls; store the result
    return memo[n]

# fibIter(n): bottom-up Fibonacci.  Returns fib(n) in O(n) time and O(1) space.
# Invariant: before iteration i, a = fib(i - 2) and b = fib(i - 1).
function fibIter(n):
    a = 0                             # fib(0)
    b = 1                             # fib(1)
    for i = 2 to n:                   # does nothing when n < 2
        c = a + b                     # fib(i)
        a = b                         # slide the window one step forward
        b = c
    return (n == 0) ? 0 : b           # b = fib(n) for n >= 1; n = 0 is a special case
```

### Power by repeated squaring (`power-fast`)

Aliases: exponentiation, x^n, potens, fast power, fast exponentiation, square and multiply, pow, hurtig potens

Complexity: O(log n) multiplications; T(n) = T(n/2) + O(1); naive x*x*... is O(n)

Notes: Compute the half power ONCE (two calls would make it O(n)). n >= 0 only; for negative n use 1/power(x, -n). Use modulo inside for modular power.

```text
# Computes x^n by repeated squaring.  Inputs: x (number), n >= 0 (integer exponent).
# Output: x^n (no side effects).  Data flow: halve n each call => only O(log n) multiplications.
function power(x, n):
    if n == 0:                        # base case: x^0 = 1
        return 1
    half = power(x, n div 2)          # trust: half = x^(n div 2); call ONCE, not twice
    if n mod 2 == 0:
        return half * half            # even n: x^n = (x^(n/2))^2
    else:
        return half * half * x        # odd n: x^n = (x^((n-1)/2))^2 * x
```

### GCD (Euclid's algorithm) (`gcd-euclid`)

Aliases: greatest common divisor, stoerste fælles divisor, stoerste faelles divisor, euclid, euklid, gcd, sfd, hcf

Complexity: O(log min(a, b)) steps; space O(log) recursive / O(1) iterative

Notes: gcd(a, 0) = a. Order of a, b does not matter (first step swaps). lcm(a, b) = a / gcd(a, b) * b. Tail recursive.

```text
# Greatest common divisor by Euclid's algorithm.  Inputs: integers a, b >= 0.
# Output: gcd(a, b).  Uses gcd(a, b) = gcd(b, a mod b); the remainder shrinks every call.
function gcd(a, b):
    if b == 0:                        # base case: gcd(a, 0) = a
        return a
    return gcd(b, a mod b)            # trust: same gcd, smaller pair (tail call; swaps if a < b)
```

### Sum of array (recursive: linear and divide and conquer) (`sum-array-recursive`)

Aliases: recursive sum, rekursiv sum, sum array, recursive array processing, max of array recursive, divide and conquer sum

Complexity: linear version: time O(n), stack O(n); halving version: time O(n), stack O(log n); T(n) = 2T(n/2) + O(1)

Notes: Same pattern for max/min/count: change base value and combine. Halving keeps the stack shallow (fewer stack overflows).

```text
# sum(A, i): sum of A[i..end].  Call sum(A, 0) for the whole array.  Returns a number.
# Data flow: peel off A[i], recurse on the rest.  Stack depth n.
function sum(A, i):
    if i == length(A):                # base case: no elements left, empty sum is 0
        return 0
    return A[i] + sum(A, i + 1)       # trust: sum(A, i+1) = sum of A[i+1..end]

# sumRange(A, lo, hi): sum of A[lo..hi] (inclusive).  Call sumRange(A, 0, length(A) - 1).
# Data flow: split in two halves, sum each, add.  Stack depth only log n.
function sumRange(A, lo, hi):          # inclusive
    if lo > hi:                       # base case: empty range (e.g. empty array)
        return 0
    if lo == hi:                      # base case: one element
        return A[lo]
    mid = (lo + hi) div 2             # split point; both halves are strictly smaller
    return sumRange(A, lo, mid) + sumRange(A, mid + 1, hi)   # trust both halves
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
# Prints the moves that transfer n discs from peg "from" to peg "to", using peg "via".
# Inputs: n discs (disc n is the biggest), three peg names.  Output: 2^n - 1 printed moves.
# Rule kept: a bigger disc is never placed on a smaller one.
function hanoi(n, from, to, via):
    if n == 0:                        # base case: no discs, nothing to move
        return
    hanoi(n - 1, from, via, to)       # trust: moves the n-1 smaller discs out of the way onto via
    print "move disc", n, "from", from, "to", to    # biggest disc goes directly to its target
    hanoi(n - 1, via, to, from)       # trust: moves the n-1 discs from via on top of it
```

### Generate all permutations (swap backtracking) (`permutations-backtracking`)

Aliases: permutations, permutationer, backtracking, all orderings, n!, generate permutations, next permutation

Complexity: O(n * n!) time (n! leaves, copying/printing n each), O(n) stack

Notes: Fix position k, try every remaining element there (swap in), recurse, swap back (undo = backtrack). Duplicate values give duplicate permutations (use a set or sort + skip equal).

```text
# Prints every permutation of A.  Call permute(A, 0).  A is changed temporarily but is
# restored when each call returns.  Invariant: A[0..k-1] is the fixed prefix of the
# permutation being built; A[k..end] holds the elements still to be placed.
function permute(A, k):
    if k == length(A):                # base case: all positions fixed, A is one permutation
        output A
        return
    for i = k to length(A) - 1:       # try each remaining element at position k
        swap(A[k], A[i])              # choose: move candidate A[i] into position k
        permute(A, k + 1)             # trust: lists all permutations with this prefix
        swap(A[k], A[i])              # undo the choice (backtrack) so the next i starts clean
```

### Generate all subsets (include/exclude) (`subsets-backtracking`)

Aliases: subsets, delmaengder, power set, potensmængde, potensmaengde, include exclude, combinations, backtracking subsets, 2^n

Complexity: O(n * 2^n) time, O(n) stack

Notes: For each element two choices: skip or take. Also the skeleton for subset-sum / knapsack by brute force (prune when the partial sum is too large).

```text
# Prints all 2^n subsets of A.  Call subsets(A, 0, empty list).
# i = index of the element being decided; current = the subset chosen so far (shared, restored
# on return).  Data flow: for each element, first branch without it, then branch with it.
function subsets(A, i, current):
    if i == length(A):                # base case: every element decided, current is one subset
        output current
        return
    subsets(A, i + 1, current)           # exclude A[i]: trust: lists all subsets without it
    current.append(A[i])                 # include A[i]
    subsets(A, i + 1, current)           # trust: lists all subsets that contain A[i]
    current.removeLast()                 # undo the include so the caller sees current unchanged
```

### Tail recursion vs iteration (`tail-recursion-vs-iteration`)

Aliases: tail recursion, halerekursion, tail call, recursion to loop, convert recursion to iteration, accumulator, stack overflow

Complexity: same time; recursive O(n) stack, loop O(1) (C++ may, not must, optimise tail calls)

Notes: Tail call = the recursive call is the LAST thing done. Add an accumulator parameter, then turn the call into: update parameters, jump to top (loop). Non-tail recursion (tree traversal) needs an explicit stack to convert.

```text
# Three versions of n!: plain recursion, tail recursion, loop.  All take n >= 0, return n!.
# not tail recursive: multiplication happens after the call
function fact(n):
    if n <= 1: return 1               # base case
    return n * fact(n - 1)            # work (the multiply) remains after the call => stack grows

# tail recursive with accumulator: acc holds the product of the numbers already handled.
# Call factTail(n, 1).  The call is the LAST action, so it can be turned into a loop.
function factTail(n, acc):
    if n <= 1: return acc             # base case: acc is already the full answer
    return factTail(n - 1, acc * n)   # pass the partial product down; nothing to do after

# iterative equivalent: parameters become variables, the tail call becomes the loop step.
function factIter(n):
    acc = 1                           # product so far
    while n > 1:                      # same condition as "not the base case"
        acc = acc * n                 # update acc exactly like the call argument
        n = n - 1                     # shrink n exactly like the call argument
    return acc
```

## sorting

### Bubble sort (with early exit) (`bubble-sort`)

Aliases: boblesortering, bubble sort, bubblesort, sinking sort, swap adjacent

Complexity: best O(n) (already sorted, with swapped flag), avg O(n^2), worst O(n^2); space O(1); stable

Notes: After pass i the i largest are in place, so inner loop shrinks. Without the swapped flag best case is also O(n^2). Up to O(n^2) swaps.

```text
# Bubble sort with early exit.  Input: array A.  Sorts A ascending IN PLACE; returns nothing.
# Data flow: each pass bubbles the largest unsorted element to the end by swapping neighbours.
# Invariant: after pass i, A[n-i-1..n-1] holds the i+1 largest elements in final place.
function bubbleSort(A):
    n = length(A)
    for i = 0 to n - 2:               # at most n-1 passes
        swapped = false               # did this pass change anything?
        for j = 0 to n - 2 - i:       # compare pairs in the unsorted part only
            if A[j] > A[j + 1]:       # neighbours out of order (strict > keeps it stable)
                swap(A[j], A[j + 1])
                swapped = true
        if not swapped:               # no swap => already sorted, stop early (best case O(n))
            break
```

### Selection sort (`selection-sort`)

Aliases: udvalgssortering, selection sort, selectionsort, find minimum swap

Complexity: best/avg/worst O(n^2) comparisons, exactly n-1 swaps O(n); space O(1); not stable

Notes: Always n(n-1)/2 comparisons, no early exit. Few writes: good when writes are expensive. Swap over distance breaks stability.

```text
# Selection sort.  Input: array A.  Sorts A ascending IN PLACE; returns nothing.
# Data flow: repeatedly find the minimum of the unsorted suffix and swap it to the front.
# Invariant: A[0..i-1] holds the i smallest elements, sorted, in final place.
function selectionSort(A):
    n = length(A)
    for i = 0 to n - 2:               # position i receives the next smallest element
        m = i                         # m = index of the smallest seen so far in A[i..]
        for j = i + 1 to n - 1:       # scan the rest of the unsorted part
            if A[j] < A[m]:
                m = j                 # new minimum found
        swap(A[i], A[m])              # place it at i (at most one swap per pass)
```

### Insertion sort (`insertion-sort`)

Aliases: indsaetningssortering, insertion sort, insertionsort, card sort, shift and insert

Complexity: best O(n) (sorted), avg O(n^2), worst O(n^2) (reverse sorted); space O(1); stable; O(n + inversions)

Notes: Best for small or nearly sorted arrays (used inside hybrid sorts, e.g. cutoff ~16). Use > (not >=) to keep it stable. j must be signed (can reach -1).

```text
# Insertion sort.  Input: array A.  Sorts A ascending IN PLACE; returns nothing.
# Data flow: grows a sorted prefix; each new element is shifted left into its place.
# Invariant: at the start of iteration i, A[0..i-1] is sorted.
function insertionSort(A):
    for i = 1 to length(A) - 1:       # A[0] alone is sorted, so start at 1
        key = A[i]                    # element to insert into the sorted prefix
        j = i - 1                     # j scans the prefix from right to left
        while j >= 0 and A[j] > key:  # shift bigger elements one step right (> keeps stable)
            A[j + 1] = A[j]
            j = j - 1
        A[j + 1] = key                # j + 1 is the gap where key belongs
```

### Shell sort (`shell-sort`)

Aliases: shellsort, shell sort, diminishing increment, gap insertion sort, shell

Complexity: gap n/2, n/4, ..., 1: worst O(n^2); better gap sequences (Knuth 3k+1) O(n^1.5), Sedgewick O(n^(4/3)); space O(1); not stable

Notes: Gapped insertion sort; the last pass (gap 1) is plain insertion sort on an almost-sorted array.

```text
# Shell sort (gaps n/2, n/4, ..., 1).  Input: array A.  Sorts A ascending IN PLACE.
# Data flow: gapped insertion sort; after a pass with gap g, every g-th element chain is
# sorted.  Large gaps move far-off elements quickly; the final gap 1 pass is plain insertion sort.
function shellSort(A):
    n = length(A)
    gap = n div 2                     # first distance between compared elements
    while gap > 0:
        for i = gap to n - 1:         # insertion sort on the chains i, i-gap, i-2*gap, ...
            tmp = A[i]                # element to insert
            j = i
            while j >= gap and A[j - gap] > tmp:   # shift bigger chain elements gap steps right
                A[j] = A[j - gap]
                j = j - gap
            A[j] = tmp                # tmp's place in its chain
        gap = gap div 2               # shrink the gap; ends after gap = 1
```

### Merge sort (`merge-sort`)

Aliases: fletningssortering, flettesortering, mergesort, merge sort, divide and conquer sort, top-down merge sort

Complexity: best/avg/worst O(n log n); extra space O(n); stable; T(n) = 2T(n/2) + O(n)

Notes: needs: merge. Range [lo, hi] inclusive. Always splits in the middle so depth log n. Good for linked lists and external sorting.

```text
# Merge sort on the inclusive range A[lo..hi].  Call mergeSort(A, 0, length(A) - 1).
# Sorts A ascending IN PLACE (merge uses a temporary copy); returns nothing.
# Data flow: split in halves, sort each recursively, merge the two sorted halves.
function mergeSort(A, lo, hi):
    if lo >= hi:                      # base case: 0 or 1 element is already sorted
        return
    mid = (lo + hi) div 2             # split point; halves are A[lo..mid] and A[mid+1..hi]
    mergeSort(A, lo, mid)             # trust: left half is now sorted
    mergeSort(A, mid + 1, hi)         # trust: right half is now sorted
    merge(A, lo, mid, hi)             # combine: O(n) merge of the two sorted halves (needs merge)
```

### Merge (two sorted halves of an array) (`merge-two-sorted`)

Aliases: merge, flet, merge step, merge sorted arrays, combine sorted halves, merge procedure, two-way merge

Complexity: O(n) time (n = hi - lo + 1), O(n) extra space

Notes: Takes A[lo..mid] and A[mid+1..hi], both sorted. Use <= when comparing so equal keys keep left-first order (stability). Copy leftovers afterwards.

```text
# Merges the sorted ranges A[lo..mid] and A[mid+1..hi] into one sorted range A[lo..hi].
# Inputs: array A and indices lo <= mid <= hi.  Modifies A in place; returns nothing.
# Data flow: copy both halves, then repeatedly write the smaller front element back into A.
function merge(A, lo, mid, hi):
    L = copy of A[lo .. mid]          # left half (sorted)
    R = copy of A[mid + 1 .. hi]      # right half (sorted)
    i = 0                             # next unused element of L
    j = 0                             # next unused element of R
    k = lo                            # next slot to write in A
    while i < length(L) and j < length(R):   # both halves still have elements
        if L[i] <= R[j]:              # <= (not <) takes the left one on ties: stable
            A[k] = L[i]
            i = i + 1
        else:
            A[k] = R[j]
            j = j + 1
        k = k + 1                     # one more slot of A is final
    while i < length(L):              # right half is used up: copy the rest of L
        A[k] = L[i]
        i = i + 1
        k = k + 1
    while j < length(R):              # left half is used up: copy the rest of R
        A[k] = R[j]
        j = j + 1
        k = k + 1
```

### Quicksort (`quicksort`)

Aliases: hurtigsortering, quick sort, quicksort, qsort, partition sort, partition exchange sort

Complexity: best O(n log n), avg O(n log n), worst O(n^2) (sorted input with first/last pivot); extra space O(log n) average stack (O(n) worst); not stable

Notes: needs: partition-lomuto. Recurse on the smaller side first (or loop on the larger) to bound stack at O(log n). Many duplicates: Lomuto degrades, use 3-way partition.

```text
# Quicksort on the inclusive range A[lo..hi].  Call quicksort(A, 0, length(A) - 1).
# Sorts A ascending IN PLACE; returns nothing.  Needs partition (Lomuto).
# Data flow: partition puts the pivot in its final place p, then sort both sides recursively.
function quicksort(A, lo, hi):
    if lo < hi:                       # base case otherwise: 0 or 1 element is sorted
        p = partition(A, lo, hi)      # returns pivot's final index; left <= pivot < right
        quicksort(A, lo, p - 1)       # trust: sorts the part left of the pivot
        quicksort(A, p + 1, hi)       # trust: sorts the part right of the pivot (A[p] stays)
```

### Partition (Lomuto, pivot = last element) (`partition-lomuto`)

Aliases: partition, lomuto, lomuto partition, partitionering, pivot partition, partition last element

Complexity: O(n) time (n = hi - lo + 1), O(1) space

Notes: Invariant: A[lo..i] <= pivot, A[i+1..j-1] > pivot. Pivot ends at its final sorted position p; returns p. Choose another pivot by swapping it to A[hi] first.

```text
# Lomuto partition of A[lo..hi] around pivot = A[hi].  Modifies A in place.
# Returns p, the pivot's final index: A[lo..p-1] <= pivot, A[p] = pivot, A[p+1..hi] > pivot.
# Data flow: j scans left to right; small elements are swapped into the growing left zone.
# Invariant: A[lo..i] holds elements <= pivot, A[i+1..j-1] holds elements > pivot.
function partition(A, lo, hi):
    pivot = A[hi]                     # pivot value = last element
    i = lo - 1                        # end of the "<= pivot" zone (empty at first)
    for j = lo to hi - 1:             # j = next element to classify
        if A[j] <= pivot:
            i = i + 1                 # extend the small zone by one slot
            swap(A[i], A[j])          # move A[j] into it (the displaced big one goes to j)
    swap(A[i + 1], A[hi])             # put the pivot just after the small zone
    return i + 1                      # pivot's final index
```

### Quicksort with Hoare partition (`quicksort-hoare`)

Aliases: hoare partition, hoare, two pointer partition, hoare quicksort, partition from both ends, partition hoare

Complexity: same as quicksort: avg O(n log n), worst O(n^2); about 3x fewer swaps than Lomuto; not stable

Notes: Pivot = A[lo]. Returned j is NOT the pivot's final place: recurse on [lo, j] and [j+1, hi] (not j-1/j+1). Using A[hi] as pivot with this code can loop forever.

```text
# Hoare partition of A[lo..hi] around pivot = A[lo].  Modifies A in place.
# Returns j such that every element of A[lo..j] <= pivot <= every element of A[j+1..hi].
# j is NOT the pivot's final index.  Data flow: i moves right, j moves left, swap
# out-of-place pairs until the pointers cross.
function partitionHoare(A, lo, hi):
    pivot = A[lo]                     # pivot value = first element
    i = lo - 1                        # left pointer, starts just outside the range
    j = hi + 1                        # right pointer, starts just outside the range
    while true:
        i = i + 1                     # advance to an element >= pivot (belongs on the right)
        while A[i] < pivot:
            i = i + 1
        j = j - 1                     # retreat to an element <= pivot (belongs on the left)
        while A[j] > pivot:
            j = j - 1
        if i >= j:                    # pointers met or crossed: partition is done
            return j
        swap(A[i], A[j])              # both out of place: swap them, then continue inward

# Quicksort using Hoare partition.  Sorts A[lo..hi] in place; returns nothing.
function quicksortHoare(A, lo, hi):
    if lo < hi:                       # base case otherwise: 0 or 1 element
        p = partitionHoare(A, lo, hi) # split point: left part A[lo..p], right part A[p+1..hi]
        quicksortHoare(A, lo, p)      # trust: sorts left part (p is INCLUDED, not p - 1)
        quicksortHoare(A, p + 1, hi)  # trust: sorts right part
```

### Pivot choice: median of three (and random) (`pivot-choices-median-of-three`)

Aliases: pivot, pivotvalg, median of three, median-of-three, random pivot, choose pivot, median af tre, quicksort pivot

Complexity: O(1) extra per partition; makes sorted/reverse input O(n log n); worst case still O(n^2) in theory

Notes: First/last pivot: O(n^2) on sorted input. Random pivot: expected O(n log n) for every input. Call before partition-lomuto: it leaves the median in A[hi].

```text
# Pivot helpers: move a good pivot to A[hi] so Lomuto partition (pivot = A[hi]) can use it.
# Input: array A, range lo..hi.  Modify A in place by swaps; return nothing.
# medianOfThreeToEnd: median of A[lo], A[mid], A[hi] ends up in A[hi]; avoids O(n^2) on sorted input.
function medianOfThreeToEnd(A, lo, hi):
    mid = (lo + hi) div 2
    if A[mid] < A[lo]: swap(A[mid], A[lo])      # order the three values by three compare-swaps
    if A[hi] < A[lo]:  swap(A[hi], A[lo])
    if A[hi] < A[mid]: swap(A[hi], A[mid])
    # now A[lo] <= A[mid] <= A[hi]
    swap(A[mid], A[hi])               # median becomes the Lomuto pivot

# randomPivotToEnd: random element moves to A[hi]; expected O(n log n) for every input.
function randomPivotToEnd(A, lo, hi):
    r = random integer in [lo, hi]    # uniformly random index of the new pivot
    swap(A[r], A[hi])                 # Lomuto partition now uses it
```

### Quickselect (k-th smallest) (`quickselect`)

Aliases: selection problem, kth smallest, k-te mindste, median finding, order statistic, nth_element, quickselect, select k

Complexity: avg O(n), worst O(n^2); space O(1) iterative; T(n) = T(n/2) + O(n) on average

Notes: k is 0-based (k = 0 is the minimum). Only recurses into the side containing index k. needs: partition-lomuto. Median = k = n/2.

```text
# Quickselect: finds the k-th smallest element (k is 0-based: k = 0 is the minimum).
# Inputs: array A (reordered in place by partition), k in 0..length(A)-1.  Returns the value.
# Data flow: partition, then keep only the side that contains index k; the other is discarded.
# Invariant: the k-th smallest always lies inside A[lo..hi].  Needs partition.
function quickselect(A, k):
    lo = 0                            # current search window is A[lo..hi]
    hi = length(A) - 1
    while lo <= hi:
        p = partition(A, lo, hi)      # pivot is now at its final sorted index p
        if p == k:                    # pivot is exactly the k-th smallest
            return A[p]
        else if k < p:
            hi = p - 1                # answer is left of the pivot
        else:
            lo = p + 1                # answer is right of the pivot
    error "k out of range"            # window became empty: k was invalid
```

### Heapsort (`heapsort`)

Aliases: heap sort, heapsort, hobsortering, sort with heap, heap-sortering

Complexity: best/avg/worst O(n log n) (build O(n) + n extractions O(log n)); space O(1); not stable

Notes: Uses a MAX-heap to sort ascending in place: swap root with last of heap, shrink heap, sift down. See heap-sift-down / heap-build-heap (0-based). Poor cache behaviour, so slower than quicksort in practice.

```text
# Heapsort.  Input: array A.  Sorts A ascending IN PLACE; returns nothing.  Uses a MAX-heap.
# Data flow: build a max-heap, then repeatedly swap the maximum (root) to the end of the heap
# and shrink the heap.  Invariant: A[end..n-1] holds the largest elements in final order.
function heapSort(A):
    n = length(A)
    for i = n div 2 - 1 down to 0:            # build max-heap: sift down every internal node
        siftDown(A, i, n)                     # (bottom-up, O(n); leaves are already heaps)
    for end = n - 1 down to 1:                # end = last index of the current heap
        swap(A[0], A[end])                    # maximum goes to its final place
        siftDown(A, 0, end)                   # heap = A[0 .. end-1]: repair the root

# siftDown(A, i, n): restores the max-heap property below index i within A[0..n-1].
# Assumes both subtrees of i are already max-heaps.  Moves A[i] down along the larger child.
function siftDown(A, i, n):                   # max-heap version
    while true:
        l = 2 * i + 1                         # left child index (0-based)
        r = 2 * i + 2                         # right child index
        largest = i                           # index of the biggest among i, l, r
        if l < n and A[l] > A[largest]: largest = l     # l < n: child must exist
        if r < n and A[r] > A[largest]: largest = r
        if largest == i: break                # heap property holds here: done
        swap(A[i], A[largest])                # push the small value one level down
        i = largest                           # continue from the child
```

### Counting sort (stable) (`counting-sort`)

Aliases: taellesortering, tællesortering, counting sort, countingsort, non-comparison sort, integer sort, key indexed counting

Complexity: O(n + k) time, O(n + k) space for keys in 0..k; stable; beats n log n when k = O(n)

Notes: Prefix sums give the end position of each key; fill output from the RIGHT to be stable (needed by radix sort). Negative keys: subtract min first. For records use key(A[i]).

```text
# Counting sort (stable).  Inputs: array A of integers in 0..k, and k.
# Returns a NEW sorted array B (A is unchanged).  No key comparisons: keys are used as indices.
# Data flow: count occurrences, turn counts into end positions (prefix sums), place elements.
function countingSort(A, k):                   # keys in 0..k
    n = length(A)
    count = array of k + 1 zeros
    for i = 0 to n - 1:
        count[A[i]] = count[A[i]] + 1          # count[v] = how many times v occurs
    for v = 1 to k:
        count[v] = count[v] + count[v - 1]     # count[v] = number of keys <= v
    B = new array of size n
    for i = n - 1 down to 0:                   # go right to left so equal keys keep order (stable)
        count[A[i]] = count[A[i]] - 1          # next free slot (from the right) for this key
        B[count[A[i]]] = A[i]                  # place A[i] at its final position
    return B
```

### Radix sort (LSD, base 10) (`radix-sort`)

Aliases: radixsort, radix sort, cifersortering, digit sort, LSD radix, least significant digit

Complexity: O(d * (n + b)) for d digits in base b (b = 10); space O(n + b); stable; O(n) for fixed d

Notes: Sort by least significant digit first with a STABLE sort (counting sort) per digit. Non-negative ints. d = number of digits of the maximum.

```text
# LSD radix sort, base 10.  Input: array A of non-negative integers.  Sorts A ascending IN PLACE
# (A is replaced by the sorted result); returns nothing.
# Data flow: stable counting sort on each digit, from least to most significant.
function radixSort(A):
    maxVal = max(A)                   # decides how many digits to process
    exp = 1                           # 1 = ones digit, 10 = tens digit, ...
    while maxVal div exp > 0:         # while the maximum still has a digit at this position
        countingSortByDigit(A, exp)   # stable sort by that digit (keeps earlier digit order)
        exp = exp * 10

# Stable counting sort of A by the digit (x div exp) mod 10.  Replaces A with the result.
function countingSortByDigit(A, exp):
    count = array of 10 zeros         # one counter per digit value 0..9
    for x in A:
        count[(x div exp) mod 10] += 1
    for d = 1 to 9:
        count[d] = count[d] + count[d - 1]     # count[d] = number of elements with digit <= d
    B = new array of size length(A)
    for i = length(A) - 1 down to 0:  # right to left => stable
        d = (A[i] div exp) mod 10
        count[d] = count[d] - 1       # next free slot for this digit
        B[count[d]] = A[i]
    A = B                             # copy the sorted result back
```

### Bucket sort (brief) (`bucket-sort`)

Aliases: bucketsort, bucket sort, spandsortering, distribution sort, uniform distribution sort

Complexity: avg O(n + k) for uniformly distributed input, worst O(n^2) (all in one bucket, insertion sort inside); space O(n + k); stable if buckets are

Notes: Values in [0, 1): bucket index floor(n * x). Sort each bucket (insertion sort), concatenate in order. For other ranges scale: (x - min) / (max - min + 1).

```text
# Bucket sort.  Input: array A of numbers in [0, 1).  Returns a NEW sorted list.
# Data flow: scatter into n buckets by value, sort each small bucket, concatenate in order.
# Fast (O(n) average) only when the values are spread roughly uniformly.
function bucketSort(A):                       # 0 <= A[i] < 1
    n = length(A)
    B = array of n empty lists                # bucket i covers values in [i/n, (i+1)/n)
    for x in A:
        B[floor(n * x)].append(x)             # index = floor(n * x) is in 0..n-1
    for i = 0 to n - 1:
        insertionSort(B[i])                   # buckets are tiny on average
    return concatenation of B[0], B[1], ..., B[n - 1]   # lower buckets hold smaller values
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
// Cheat sheet: sorting with the C++ standard library.  Each line sorts or queries v / p in place.
// A comparator comp(x, y) must return true iff x belongs strictly BEFORE y (use <, never <=).
#include <algorithm>
#include <functional>

std::vector<int> v = {5, 2, 9, 1};
std::sort(v.begin(), v.end());                          // ascending, O(n log n), not stable
std::sort(v.begin(), v.end(), std::greater<int>());     // descending
std::stable_sort(v.begin(), v.end());                   // keeps the order of equal elements

struct Person { std::string name; int age; };
std::vector<Person> p;
std::sort(p.begin(), p.end(), [](const Person& a, const Person& b) {   // custom order via lambda
    if (a.age != b.age) return a.age < b.age;           // primary key
    return a.name < b.name;                             // tie-break
});

std::nth_element(v.begin(), v.begin() + k, v.end());    // v[k] is k-th smallest, O(n) avg
std::partial_sort(v.begin(), v.begin() + k, v.end());   // k smallest, sorted, rest unordered
bool ok = std::is_sorted(v.begin(), v.end());           // true if already ascending
```

## heap

### Binary heap in an array: index formulas (`heap-index-formulas`)

Aliases: heap, hob, binary heap, binaer hob, parent left right, heap array representation, heap indices, complete binary tree array, heap property

Complexity: height floor(log2 n); parent/left/right O(1)

Notes: Complete binary tree stored level by level. Min-heap: A[parent] <= A[child]; max-heap: >=. Leaves are indices n/2 .. n-1 (0-based). Only the root is the guaranteed min/max; siblings are unordered.

```text
# Array layout of a binary heap (complete tree stored level by level, root at index 0 or 1).
# Given node index i, these formulas give the parent and child indices; n = number of elements.
# 0-based (C++ vectors)
parent(i) = (i - 1) div 2             # root (i = 0) has no parent
left(i)   = 2 * i + 1                 # valid only if < n
right(i)  = 2 * i + 2                 # valid only if < n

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
# Sift-up in a MIN-heap: restores the heap property after A[i] may be smaller than its parent.
# Inputs: array A, index i of the new/decreased element.  Modifies A in place; returns nothing.
# Data flow: swap with the parent while the parent is larger; i climbs towards the root.
# Invariant: the heap property holds everywhere except possibly between A[i] and its parent.
function siftUp(A, i):
    while i > 0 and A[(i - 1) div 2] > A[i]:   # i > 0: root has no parent; parent larger: violation
        swap(A[i], A[(i - 1) div 2])           # move the smaller value up one level
        i = (i - 1) div 2                      # continue from the parent's position
```

### Heap: sift-down (heapify), min-heap (`heap-sift-down`)

Aliases: sift down, bubble down, percolate down, sink, heapify, min-heapify, max-heapify, ned i hoben, siftDown, downheap, trickle down

Complexity: O(log n) worst (O(height of node)), O(1) best; iterative O(1) space

Notes: Swap with the SMALLER child (min-heap) until both children are >= it. n = current heap size (not vector size). For a max-heap pick the larger child (see heapsort).

```text
# Sift-down (heapify) in a MIN-heap: restores the heap property below index i.
# Inputs: array A, index i of the possibly-too-large element, n = current heap size.
# Assumes both subtrees of i are already heaps.  Modifies A in place; returns nothing.
# Data flow: swap A[i] with its smaller child until both children are >= it or it is a leaf.
function siftDown(A, i, n):
    while true:
        l = 2 * i + 1                          # left child index (0-based)
        r = 2 * i + 2                          # right child index
        smallest = i                           # index of the smallest among i, l, r
        if l < n and A[l] < A[smallest]: smallest = l   # l < n: child must exist
        if r < n and A[r] < A[smallest]: smallest = r
        if smallest == i:                      # A[i] <= both children: heap property holds
            break
        swap(A[i], A[smallest])                # push A[i] one level down
        i = smallest                           # continue in the child's subtree
```

### Heap: insert (push) (`heap-insert`)

Aliases: heap push, insert into heap, indsaet i hob, add to priority queue, enqueue pq, heap add, offer

Complexity: O(log n) worst, O(1) average for random input; amortised with dynamic array

Notes: Append at the end (keeps the tree complete), then sift-up. needs: heap-sift-up

```text
# Inserts x into a MIN-heap stored in A[0..n-1] (n = current size, assumed to have room).
# Modifies A and n; returns nothing.  Needs siftUp.
# Data flow: put x in the first free slot (keeps the tree complete), then bubble it up.
function insert(x):
    A[n] = x                          # new last leaf
    n = n + 1                         # heap is one element bigger
    siftUp(A, n - 1)                  # fix any violation between x and its ancestors
```

### Heap: peek (find-min / find-max) (`heap-peek`)

Aliases: peek, top, find min, find max, get min, minimum, front of priority queue, findMin

Complexity: O(1)

Notes: The root A[0] is the min (min-heap) or max (max-heap). Empty heap: error.

```text
# Returns the minimum (min-heap) or maximum (max-heap) WITHOUT removing it.  O(1).
# The heap property guarantees the root A[0] is the extreme element.
function peek():
    if n == 0:                        # edge case: empty heap has no root
        error "heap empty"
    return A[0]                       # root = smallest (min-heap) / largest (max-heap)
```

### Heap: extract-min (pop), extract-max for max-heap (`heap-extract-min`)

Aliases: extract min, extract max, delete min, deleteMin, pop heap, remove root, dequeue pq, udtag minimum, poll, remove min

Complexity: O(log n) worst, avg also ~O(log n) (the last element is usually large and sinks to the bottom)

Notes: Take the root, move the LAST element to the root, shrink, sift-down. Handle size 1 (no sift) and empty. needs: heap-sift-down

```text
# Removes and returns the minimum of a MIN-heap A[0..n-1] (n = current size).
# Modifies A and n.  Needs siftDown.  (Max-heap: same code with a max siftDown.)
# Data flow: save the root, move the last element to the root, shrink, sift it down.
function extractMin():
    if n == 0:                        # edge case: nothing to remove
        error "heap empty"
    min = A[0]                        # the answer (root)
    n = n - 1                         # shrink the heap; A[n] is the old last element
    A[0] = A[n]                       # fill the hole at the root (keeps the tree complete)
    if n > 0:                         # if the heap had only one element, nothing to repair
        siftDown(A, 0, n)             # the moved element is probably too big: sink it
    return min
```

### Heap: build-heap (bottom-up heapify), O(n) (`heap-build-heap`)

Aliases: build heap, buildHeap, make heap, heapify array, floyd, byg hob, bottom-up heap construction, build max heap, make_heap

Complexity: O(n) (not O(n log n)); inserting n elements one by one is O(n log n)

Notes: Sift down every internal node from the last one (n/2 - 1) up to the root. Leaves are already heaps. Order matters: go from the bottom up. See heap-build-proof for why O(n).

```text
# Turns an arbitrary array A[0..n-1] into a MIN-heap in place in O(n).  Needs siftDown.
# Data flow: sift down each internal node, from the last one back to the root.
# Invariant: when node i is processed, both its subtrees are already heaps.
function buildHeap(A, n):
    for i = n div 2 - 1 down to 0:    # n/2 - 1 = last internal node; indices >= n/2 are leaves (already heaps)
        siftDown(A, i, n)             # makes the subtree rooted at i a heap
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
// Self-contained MIN-heap of ints (a priority queue; the smallest element is on top).
// Storage: vector a in 0-based complete-tree layout (parent (i-1)/2, children 2i+1 and 2i+2).
// push/pop modify the heap; top/empty/size only read.  All ops O(log n) or better.
class MinHeap {
    std::vector<int> a;                         // the heap elements
    void siftUp(int i) {                        // fix a too-small element at i: bubble it up
        while (i > 0 && a[(i - 1) / 2] > a[i]) {    // i > 0 and parent larger: violation
            std::swap(a[i], a[(i - 1) / 2]);    // move the smaller value up
            i = (i - 1) / 2;                    // continue from the parent
        }
    }
    void siftDown(int i) {                      // fix a too-large element at i: sink it
        int n = a.size();                       // current heap size
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, s = i;    // children; s = smallest of i, l, r
            if (l < n && a[l] < a[s]) s = l;    // l < n: child must exist
            if (r < n && a[r] < a[s]) s = r;
            if (s == i) break;                  // heap property holds: done
            std::swap(a[i], a[s]);              // push the larger value one level down
            i = s;                              // continue in that child's subtree
        }
    }
public:
    bool empty() const { return a.empty(); }
    int size() const { return a.size(); }
    int top() const { return a.at(0); }         // smallest element; at() throws if empty
    void push(int x) { a.push_back(x); siftUp(a.size() - 1); }   // append leaf, bubble it up
    int pop() {                                 // remove and return the smallest element
        int mn = a.at(0);                       // answer = root (throws if empty)
        a[0] = a.back();                        // last element fills the hole at the root
        a.pop_back();                           // shrink the heap
        if (!a.empty()) siftDown(0);            // sink the moved element; skip if now empty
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
// Cheat sheet: std::priority_queue usage (default max-heap; min-heap via std::greater).
// push/pop are O(log n), top is O(1); pop() returns void, so read top() first.
#include <queue>
#include <functional>

std::priority_queue<int> maxPQ;                                     // largest on top
std::priority_queue<int, std::vector<int>, std::greater<int>> minPQ;    // smallest on top
minPQ.push(5); minPQ.push(1);
int smallest = minPQ.top();   minPQ.pop();                          // pop returns void
while (!minPQ.empty()) { /* ... */ }

// (distance, node) pairs: smallest distance first (Dijkstra / Prim); pairs compare by first
using P = std::pair<int, int>;
std::priority_queue<P, std::vector<P>, std::greater<P>> pq;
pq.push({0, source});
auto [d, u] = pq.top();  pq.pop();
if (d > dist[u]) continue;                                          // stale entry: a shorter one was already handled

// custom comparator: lowest cost first (cmp true means a sinks below b, so > gives a min-heap)
struct Task { int cost; std::string name; };
auto cmp = [](const Task& a, const Task& b) { return a.cost > b.cost; };
std::priority_queue<Task, std::vector<Task>, decltype(cmp)> tq(cmp);
```

### Heap: decrease-key / change-key (note) (`heap-decrease-key`)

Aliases: decrease key, decreaseKey, change priority, update priority, mindsk noegle, lazy deletion pq, increase key, heap update

Complexity: O(log n) given the index (sift-up for decrease in a min-heap, sift-down for increase); finding the item by value is O(n) unless you keep a position map

Notes: std::priority_queue has no decrease-key: push a new (smaller) entry and ignore stale ones when popped (lazy deletion), heap size grows up to O(E).

```text
# decreaseKey: lowers the key at index i of a MIN-heap A and repairs the heap.
# Inputs: array A, index i, newValue <= A[i].  Modifies A in place.  Needs siftUp.
# Data flow: a smaller key can only violate the property upwards, so sift up.
function decreaseKey(A, i, newValue):      # min-heap, newValue <= A[i]
    if newValue > A[i]:                    # would be an increase: not allowed here
        error "new key is larger"
    A[i] = newValue                        # overwrite the key
    siftUp(A, i)                           # bubble it towards the root

# changeKey: sets A[i] to any new value; the direction of the repair depends on the change.
# n = current heap size.  Needs siftUp and siftDown.
function changeKey(A, i, newValue, n):     # either direction
    old = A[i]
    A[i] = newValue
    if newValue < old: siftUp(A, i)        # smaller: may violate towards the root
    else: siftDown(A, i, n)                # larger (or equal): may violate towards the leaves

# keep pos[item] = index in A, update it on every swap, to find items in O(1)
```

### d-ary heap (note) (`d-ary-heap-note`)

Aliases: d-ary heap, d-aer hob, ternary heap, 4-ary heap, d-heap, wider heap, d-ary

Complexity: height log_d n; insert/siftUp O(log_d n); extractMin/siftDown O(d * log_d n)

Notes: Wide heaps favour many insert/decrease-key operations (Prim/Dijkstra on dense graphs: choose d ~ m/n) and are more cache-friendly. d = 2 is the binary heap.

```text
# Index formulas for a d-ary heap (each node has up to d children); d = 2 is the binary heap.
# 0-based d-ary heap
parent(i)   = (i - 1) div d           # parent of node i
child(i, c) = d * i + c + 1           # c = 0 .. d-1: the c-th child of node i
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
# Finds the k largest elements of A.  Inputs: array A (any order), k >= 1.
# Returns a min-heap H holding the k largest (unordered); A is unchanged.
# Data flow: H is a min-heap of size <= k, so its root H.peek() is the smallest of the
# current top k; a new element only matters if it beats that root.
function kLargest(A, k):
    H = empty min-heap
    for x in A:
        if size(H) < k:               # fewer than k kept so far: keep x
            H.insert(x)
        else if x > H.peek():         # x beats the weakest of the current top k
            H.extractMin()            # drop the weakest
            H.insert(x)               # keep x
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
# Node of a binary tree: holds one key and links to at most two children.
# A null link means "no child there"; a leaf has both links null.
# Used by every tree snippet; a tree is just a pointer to its root node.
Node:
    key                    # the stored value
    left   = null          # root of left subtree (null = no left child)
    right  = null          # root of right subtree (null = no right child)
```

### Tree traversals: preorder, inorder, postorder (recursive) (`tree-traversals-recursive`)

Aliases: preorder, inorder, postorder, in-order, pre-order, post-order, traversal, gennemløb, træ gennemløb, dybde først træ, depth first tree traversal, visit order

Complexity: time O(n); extra space O(h) call stack (O(n) worst case for degenerate tree)

Notes: Preorder = node, L, R. Inorder = L, node, R (sorted order in a BST). Postorder = L, R, node (children before parent: delete tree, height, evaluate expression).

```text
# Recursive depth-first traversals of a binary tree. Input t = root (may be null).
# No return value; each node is passed to visit() exactly once, in the stated order.
# Data flow: recurse into both subtrees; the only difference is WHEN visit(t) happens.

function preorder(t):             # order: node, left, right
    if t == null: return          # base case: empty subtree, nothing to do
    visit(t)                      # node first (e.g. copy tree, print prefix)
    preorder(t.left)              # then the whole left subtree
    preorder(t.right)             # then the whole right subtree

function inorder(t):              # order: left, node, right (sorted for a BST)
    if t == null: return          # base case: empty subtree
    inorder(t.left)               # everything smaller first
    visit(t)                      # node between its subtrees
    inorder(t.right)              # everything larger last

function postorder(t):            # order: left, right, node
    if t == null: return          # base case: empty subtree
    postorder(t.left)             # children are finished before the parent
    postorder(t.right)
    visit(t)                      # node last (e.g. delete tree, compute height)
```

### Inorder and preorder traversal with explicit stack (`tree-traversals-iterative`)

Aliases: iterative inorder, iterative traversal, stack traversal, non-recursive traversal, iterativt gennemløb, iterativ inorder, stak

Complexity: time O(n); extra space O(h)

Notes: Inorder: go left as far as possible, pop, visit, go right. Preorder: pop, visit, push right THEN left. Avoids stack overflow on deep trees.

```text
# Iterative depth-first traversals using an explicit stack S instead of recursion.
# Input root (may be null); no return value, visit() is called once per node.
# Data flow: S holds the nodes whose visit/right subtree is still pending.

function inorderIter(root):       # order: left, node, right
    S = empty stack               # S = ancestors we went left from, not yet visited
    cur = root                    # cur = next node to descend from (null = none)
    while cur != null or S is not empty:   # stop when nothing left to descend or pop
        while cur != null:        # walk down the left spine as far as possible
            S.push(cur)           # remember node: it is visited after its left subtree
            cur = cur.left
        cur = S.pop()             # leftmost unvisited node: all smaller keys are done
        visit(cur)
        cur = cur.right           # then handle its right subtree (may be null -> pop next)

function preorderIter(root):      # order: node, left, right
    if root == null: return       # edge case: empty tree
    S = stack containing root     # S = nodes discovered but not yet visited
    while S is not empty:
        t = S.pop()               # top of stack = next node in preorder
        visit(t)                  # visit before its children
        if t.right != null: S.push(t.right)   # push right FIRST so it is popped last
        if t.left != null:  S.push(t.left)    # left is on top, so it is visited next
```

### Level-order traversal (BFS on a tree) (`tree-level-order`)

Aliases: level order, breadth first tree, bredde først træ, niveau gennemløb, BFS tree, queue traversal, kø

Complexity: time O(n); extra space O(w), w = max width (up to O(n))

Notes: Uses a queue. To process level by level, take size = Q.size() at the start of each round.

```text
# Level-order (breadth-first) traversal: visits nodes depth by depth, left to right.
# Input root (may be null); no return value, visit() is called once per node.
# Data flow: queue Q holds discovered nodes in FIFO order; children go to the back.
function levelOrder(root):
    if root == null: return       # edge case: empty tree
    Q = queue containing root     # Q = nodes seen but not yet visited (current + next level)
    while Q is not empty:
        t = Q.dequeue()           # oldest node = shallowest unvisited node
        visit(t)
        if t.left != null:  Q.enqueue(t.left)    # children are queued behind all
        if t.right != null: Q.enqueue(t.right)   # nodes of the current level
```

### BST insert (`bst-insert`)

Aliases: binary search tree insert, binært søgetræ indsæt, BST insertion, indsættelse, add to bst, tree insert

Complexity: avg O(log n) (random order), worst O(n) (sorted input -> degenerate); best O(1) into empty tree

Notes: Parameter by reference (Node*&) so the new node is linked in. Duplicates ignored here. The insertion ORDER decides the shape; first key is the root.

```text
# Insert key x into the BST rooted at t; duplicates are ignored.
# Input: t = subtree root (may be null), x = key. Returns the (possibly new) subtree root.
# Data flow: walk down by comparing x with t.key; the new leaf is linked in at the null spot.
function insert(t, x):            # returns new subtree root
    if t == null:                 # base case: found the empty spot where x belongs
        return new Node(x)        # new leaf becomes this subtree (caller links it in)
    if x < t.key:                 # x belongs in the left subtree
        t.left = insert(t.left, x)      # re-link: child root may have changed (null -> leaf)
    else if x > t.key:            # x belongs in the right subtree
        t.right = insert(t.right, x)
    return t                      # x == t.key: already present; otherwise root unchanged
```

### BST search / contains (`bst-find`)

Aliases: binary search tree find, bst search, binært søgetræ søg, lookup, contains, opslag, find in tree

Complexity: avg O(log n), worst O(h) = O(n) for degenerate tree; best O(1); space O(1) iterative

Notes: Cost is the height h, not n. Iterative version needs no stack.

```text
# Search for key x in the BST rooted at t.
# Input: t = root (may be null), x = key. Returns the node holding x, or null if absent.
# Data flow: t moves down one level per step; at most h comparisons (h = height).
function find(t, x):
    while t != null:              # invariant: if x is in the tree, it is in the subtree at t
        if x < t.key:
            t = t.left            # x can only be among the smaller keys
        else if x > t.key:
            t = t.right           # x can only be among the larger keys
        else:
            return t              # keys equal: found
    return null                   # fell off the tree: x is not present
```

### BST findMin / findMax (`bst-min-max`)

Aliases: minimum in bst, maximum in bst, smallest, largest, mindste, største, leftmost, rightmost, findMin, findMax

Complexity: O(h): avg O(log n), worst O(n); space O(1)

Notes: Min = follow left until null; max = follow right. Needed by bst-delete (inorder successor = findMin of right subtree).

```text
# Smallest / largest key of the BST rooted at t.
# Input: t = subtree root (may be null). Returns the node with min / max key, or null if empty.
# Data flow: BST order puts the minimum at the end of the left spine, maximum at the right spine.
function findMin(t):
    if t == null: return null     # edge case: empty tree has no minimum
    while t.left != null:         # a smaller key exists as long as there is a left child
        t = t.left
    return t                      # no left child: this is the leftmost = smallest node

function findMax(t):
    if t == null: return null     # edge case: empty tree has no maximum
    while t.right != null:        # a larger key exists as long as there is a right child
        t = t.right
    return t                      # rightmost = largest node
```

### BST inorder successor / predecessor (no parent pointers) (`bst-successor`)

Aliases: successor, predecessor, efterfølger, forgænger, inorder successor, next larger key, næste større

Complexity: O(h): avg O(log n), worst O(n); space O(1)

Notes: Successor = smallest key strictly greater than x. If node has right subtree it is findMin(right); else the lowest ancestor where we went left. Predecessor is the mirror image.

```text
# Inorder successor / predecessor of key x in a BST, WITHOUT parent pointers.
# Input: root = tree root, x = key (need not be in the tree). Returns the node with the
# smallest key > x (successor) / largest key < x (predecessor), or null if none exists.
# Data flow: search from the root; remember the last node where we turned left / right.
function successor(root, x):
    s = null                      # s = best candidate so far (smallest key seen that is > x)
    t = root
    while t != null:
        if x < t.key:
            s = t                 # t.key > x: t is a candidate, but a smaller one may be left
            t = t.left
        else:
            t = t.right           # t.key <= x: successor must be larger, go right
    return s                      # null if x is the maximum

function predecessor(root, x):    # mirror image of successor
    p = null                      # p = best candidate so far (largest key seen that is < x)
    t = root
    while t != null:
        if x > t.key:
            p = t                 # t.key < x: candidate, a larger one may be to the right
            t = t.right
        else:
            t = t.left            # t.key >= x: predecessor must be smaller, go left
    return p                      # null if x is the minimum
```

### BST delete (leaf, one child, two children) (`bst-delete`)

Aliases: binary search tree remove, bst remove, slet fra træ, slet knude, fjern knude, delete node, remove node bst, two children, to børn, inorder successor replacement

Complexity: avg O(log n), worst O(n) (findMin + recursive delete: still one root-to-leaf path); space O(h) recursion

Notes: Leaf: remove. One child: replace node by its child. Two children: copy key of inorder successor (findMin(right)) - or predecessor (findMax(left)) - into node, then delete that key from the subtree (it has <= 1 child). needs: bst-min-max. Matches the lecture remove() cases 1-5.

```text
# Delete key x from the BST rooted at t (needs findMin from bst-min-max).
# Input: t = subtree root (may be null), x = key. Returns the new subtree root; the caller
# stores it back (t.left = remove(...)). If x is absent the tree is unchanged.
# Data flow: search for x; replace the node by its child, or by its inorder successor's key.
function remove(t, x):            # returns new subtree root
    if t == null: return null                     # case 1: not found, nothing to delete
    if x < t.key:
        t.left = remove(t.left, x)                # case 2: x is in the left subtree
    else if x > t.key:
        t.right = remove(t.right, x)              # case 3: x is in the right subtree
    else if t.left != null and t.right != null:   # case 4: two children
        t.key = findMin(t.right).key              # copy inorder successor's key into t
        t.right = remove(t.right, t.key)          # delete that key below (it has <= 1 child)
    else:                                         # case 5: 0 or 1 child
        if t.left != null: return t.left          # bypass t: its only child takes its place
        return t.right                            # may be null (leaf): subtree becomes empty
    return t                                      # cases 2-4: t stays the subtree root
```

### Tree height (edges) and depth (`bst-height`)

Aliases: height of tree, højde, depth of node, dybde, tree height recursion, compute height, max depth

Complexity: time O(n) (visits every node); space O(h)

Notes: Convention from the exams: height counts EDGES, so empty tree = -1, single node = 0. With node-counting convention return 0 for null instead.

```text
# Height of the tree rooted at t, counted in EDGES (empty = -1, single node = 0).
# Input: t = root (may be null). Returns an integer; tree is not modified.
# Data flow: height of a node = 1 + the larger height of its two subtrees (postorder).
function height(t):
    if t == null: return -1       # base case: empty tree; makes a leaf get 1 + (-1) = 0
    return 1 + max(height(t.left), height(t.right))   # edge to taller child + its height
```

### Count nodes / leaves / sum in a tree (`tree-count-nodes`)

Aliases: size of tree, number of nodes, antal knuder, count leaves, antal blade, tree size, recursive count

Complexity: time O(n); space O(h)

Notes: Typical postorder recursion: answer = combine(answer(left), answer(right)) + own contribution. Same shape for sum, max, contains.

```text
# Count all nodes / only the leaves of the tree rooted at t.
# Input: t = root (may be null). Returns an integer; tree is not modified.
# Data flow: postorder recursion: answer(t) = combine(answer(left), answer(right)) + own part.
function countNodes(t):
    if t == null: return 0        # base case: empty tree has no nodes
    return 1 + countNodes(t.left) + countNodes(t.right)   # this node + both subtrees

function countLeaves(t):
    if t == null: return 0        # base case: empty tree has no leaves
    if t.left == null and t.right == null: return 1   # no children: t itself is a leaf
    return countLeaves(t.left) + countLeaves(t.right) # interior node counts only via children
```

### Check whether a binary tree is a BST (`bst-is-valid`)

Aliases: validate bst, is bst, isBST, er søgetræ, bst property check, verify binary search tree, valid bst

Complexity: time O(n); space O(h)

Notes: Common mistake: only comparing a node with its direct children. Pass (lo, hi) bounds down. Alternative: inorder traversal must be strictly increasing. Unique keys assumed (use <= / >= if duplicates allowed on one side).

```text
# Check that the binary tree at t satisfies the BST property (unique keys).
# Input: t = root, lo / hi = open bounds every key in this subtree must lie strictly between.
# Returns true/false. Data flow: bounds tighten on the way down: left child gets hi = t.key,
# right child gets lo = t.key, so the whole subtree is checked, not just direct children.
function isBST(t, lo, hi):        # call isBST(root, -inf, +inf)
    if t == null: return true     # base case: empty tree is a valid BST
    if t.key <= lo or t.key >= hi: return false   # key outside the allowed range: violation
    return isBST(t.left, lo, t.key) and isBST(t.right, t.key, hi)   # both subtrees valid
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
# AVL helpers: stored height, balance factor, and the rotation case table.
# A node stores its own height (edges, null = -1); balance = left height - right height.
# Data flow: after an insert/delete, recompute update(n) bottom-up; if |balance(n)| > 1
# the lowest such node n is fixed with the rotation(s) from the table.
function height(n):  return -1 if n == null else n.height   # null subtree has height -1
function update(n):  n.height = 1 + max(height(n.left), height(n.right))  # recompute from children
function balance(n): return height(n.left) - height(n.right)  # >0 left-heavy, <0 right-heavy

Case table (n = lowest unbalanced node):
    balance(n) > 1  and balance(n.left)  >= 0 :  LL  -> rotateRight(n)      # left child leans left (or tie)
    balance(n) > 1  and balance(n.left)  <  0 :  LR  -> rotateLeft(n.left), rotateRight(n)   # zig-zag: straighten, then rotate
    balance(n) < -1 and balance(n.right) <= 0 :  RR  -> rotateLeft(n)       # right child leans right (or tie)
    balance(n) < -1 and balance(n.right) >  0 :  RL  -> rotateRight(n.right), rotateLeft(n)   # zig-zag: straighten, then rotate
```

### AVL rotations: single (LL, RR) and double (LR, RL) (`avl-rotations`)

Aliases: rotate left, rotate right, single rotation, double rotation, enkelt rotation, dobbelt rotation, LL rotation, RR rotation, LR rotation, RL rotation, left-right, right-left, tree rotation

Complexity: each rotation O(1)

Notes: LL (left-left heavy) = rotateRight(n). RR = rotateLeft(n). LR = rotateLeft(n.left) then rotateRight(n). RL = rotateRight(n.right) then rotateLeft(n). Rotations preserve the BST inorder order. Update heights bottom-up (old root first). needs: avl-balance-factor.

```text
# AVL rotations: local pointer changes that lower one side and keep the inorder order.
# Input: the unbalanced node (subtree root). Returns the NEW subtree root; the caller must
# store it in the parent link (e.g. n = rotateRight(n)). Heights are fixed with update().
# Data flow: the heavy child moves up, the old root moves down on the opposite side.
function rotateRight(y):          # LL case, y = unbalanced node
    x = y.left                    # x = left child, becomes the new subtree root
    y.left = x.right              # x's right subtree (keys between x and y) moves under y
    x.right = y                   # y becomes x's right child
    update(y)                     # y is now lower: fix its height FIRST (bottom-up)
    update(x)                     # then x, which depends on y's height
    return x                      # new subtree root

function rotateLeft(x):           # RR case, mirror of rotateRight
    y = x.right                   # y = right child, becomes the new subtree root
    x.right = y.left              # y's left subtree (keys between x and y) moves under x
    y.left = x                    # x becomes y's left child
    update(x)                     # x is now lower: update it first
    update(y)
    return y

function rotateLeftRight(n):      # LR case: left child is right-heavy
    n.left = rotateLeft(n.left)   # step 1: turn the zig-zag into a straight left chain (LL)
    return rotateRight(n)         # step 2: ordinary right rotation at n

function rotateRightLeft(n):      # RL case: right child is left-heavy
    n.right = rotateRight(n.right)  # step 1: turn the zig-zag into a straight right chain (RR)
    return rotateLeft(n)          # step 2: ordinary left rotation at n
```

### AVL insert with rebalancing (`avl-insert`)

Aliases: avl insertion, avl tilføj, insert into avl, avl indsæt, balance tree after insert, rebalance

Complexity: O(log n) worst case; at most one single/double rotation per insert

Notes: Insert like a BST, then on the way back up call rebalance(). needs: avl-rotations, avl-balance-factor. Exam 2025: max ONE rotation (single or double) after an insert.

```text
# AVL insert: ordinary BST insert, then rebalance every node on the way back up.
# Input: n = subtree root (may be null), x = key. Returns the new subtree root (caller re-links).
# Needs update, balance, rotateLeft/Right from avl-balance-factor and avl-rotations.
# Data flow: recursion goes down to the leaf; on return each ancestor is checked once.
function rebalance(n):            # restore the AVL property at n; returns new subtree root
    update(n)                     # height may have changed in a subtree below
    if balance(n) > 1:            # left-heavy by 2
        if balance(n.left) < 0: n.left = rotateLeft(n.left)     # LR -> LL
        return rotateRight(n)     # LL fix (also finishes the LR case)
    if balance(n) < -1:           # right-heavy by 2
        if balance(n.right) > 0: n.right = rotateRight(n.right) # RL -> RR
        return rotateLeft(n)      # RR fix (also finishes the RL case)
    return n                      # |balance| <= 1: nothing to do

function insert(n, x):
    if n == null: return new Node(x)      # height 0
    if x < n.key:   n.left  = insert(n.left, x)         # insert into left subtree
    else if x > n.key: n.right = insert(n.right, x)     # insert into right subtree
    else: return n                         # duplicate
    return rebalance(n)           # on the way up: fix n and return the (maybe new) root
```

### AVL delete (notes + code) (`avl-delete`)

Aliases: avl remove, avl slet, delete from avl, avl deletion, rebalance after delete

Complexity: O(log n); may need up to O(log n) rotations (one per level)

Notes: Delete as in a BST (two children: copy inorder successor, delete it from right subtree), then rebalance at EVERY node on the way back up. Tie (balance of heavy child == 0) -> single rotation. needs: avl-insert (rebalance), bst-min-max.

```text
# AVL delete: ordinary BST delete, then rebalance every node on the way back up.
# Input: n = subtree root (may be null), x = key. Returns the new subtree root (caller re-links).
# Needs rebalance (avl-insert) and findMin (bst-min-max). Absent x leaves the tree unchanged.
# Data flow: recurse to the node, remove it, then each ancestor is rebalanced on return.
function remove(n, x):
    if n == null: return null     # base case: x not found
    if x < n.key:   n.left  = remove(n.left, x)         # x is in the left subtree
    else if x > n.key: n.right = remove(n.right, x)     # x is in the right subtree
    else:                         # found the node to delete
        if n.left == null:  return n.right    # 0 or 1 child: child replaces n (already balanced)
        if n.right == null: return n.left     # only a left child: it replaces n
        n.key = findMin(n.right).key          # two children: copy inorder successor's key
        n.right = remove(n.right, n.key)      # then delete the successor from the right subtree
    return rebalance(n)           # fix height/balance of n on the way up (may rotate)
```

### Left-child right-sibling representation (n-ary tree as binary tree) (`left-child-right-sibling`)

Aliases: LCRS, first child next sibling, n-ary tree, general tree, generelt træ, venstre barn højre søskende, multiway tree, tree with many children

Complexity: space O(n); visit all children of v: O(deg(v)); traversal O(n)

Notes: Every node gets exactly 2 pointers regardless of its number of children. Preorder of the LCRS binary tree = preorder of the original tree; the right pointer is NOT a child edge but a sibling edge.

```text
# Left-child right-sibling (LCRS): store an n-ary tree with only two pointers per node.
# firstChild points to the first child, nextSibling to the next child of the same parent.
# Data flow: children of v form a linked list that starts at v.firstChild.
Node:
    value                          # the stored value
    firstChild  = null      # = left: first (leftmost) child, null if leaf
    nextSibling = null      # = right: next child of the same parent, null if last

function addChild(parent, c):      # make c a child of parent (becomes the first child)
    c.nextSibling = parent.firstChild   # old children hang behind c in the sibling list
    parent.firstChild = c               # c is now the head of the child list

function countNodes(t):             # works on the whole sibling chain
    if t == null: return 0          # base case: no node / end of sibling chain
    return 1 + countNodes(t.firstChild) + countNodes(t.nextSibling)  # t + its descendants + later siblings (with theirs)

function forEachChild(v):
    c = v.firstChild                # start at the first child
    while c != null:                # walk along the sibling list: O(number of children)
        visit(c)
        c = c.nextSibling           # move to the next sibling
```

### Rebuild a binary tree from preorder + inorder (`tree-from-preorder-inorder`)

Aliases: reconstruct tree, construct tree from traversals, genopbyg træ, preorder and inorder, tree from traversal, build tree from traversals

Complexity: O(n) with a hash map key->inorder index (O(n^2) with linear search); space O(n)

Notes: Preorder's first element is the root; its position in inorder splits left/right subtree (left size = k). Needs distinct keys. Preorder alone (or inorder alone) does NOT determine the tree; preorder+postorder does not either unless the tree is full. Postorder variant: root = LAST element.

```text
# Rebuild a binary tree (distinct keys) from its preorder sequence pre and inorder sequence.
# Input: pre = preorder keys, preLo = index in pre of this subtree's root,
# [inLo, inHi] = the range of the inorder sequence covered by this subtree.
# Returns the subtree root. Data flow: root = first preorder element; its inorder position
# splits the inorder range into left part (left subtree) and right part (right subtree).
function build(pre, preLo, inLo, inHi):     # inorder range [inLo, inHi]
    if inLo > inHi: return null             # base case: empty range = empty subtree
    root = new Node(pre[preLo])             # preorder: first element of the range is the root
    k = index of pre[preLo] in inorder      # position in inorder
    leftSize = k - inLo                     # number of keys left of the root = left subtree size
    root.left  = build(pre, preLo + 1,            inLo,  k - 1)   # left subtree follows the root in pre
    root.right = build(pre, preLo + 1 + leftSize, k + 1, inHi)    # right subtree follows the left one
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
# Breadth-first search from source: shortest paths measured in NUMBER OF EDGES.
# Input: G = unweighted graph, source = start vertex. Returns (dist, prev): dist[v] = edges
# from source (INF if unreachable), prev[v] = predecessor on a shortest path (null for source).
# Data flow: queue Q holds discovered vertices; they leave in order of increasing distance.
function BFS(G, source):
    for each vertex v in G.V:
        visited[v] = false        # nothing discovered yet
        dist[v] = INF             # INF = unreached
        prev[v] = null            # no predecessor yet
    dist[source] = 0              # source is 0 edges from itself
    visited[source] = true        # mark when ENQUEUED so a vertex enters Q only once
    Q = queue containing source   # Q = discovered vertices whose neighbours are not yet explored
    while Q is not empty:
        u = Q.dequeue()           # closest unexplored vertex (distances in Q differ by <= 1)
        for each v adjacent to u:
            if not visited[v]:    # first time we reach v: this is a shortest route to it
                visited[v] = true
                dist[v] = dist[u] + 1   # one edge further than u
                prev[v] = u             # remember how we got here (see buildPath)
                Q.enqueue(v)            # explore v's neighbours later
    return (dist, prev)
```

### Reconstruct path from prev[] array (`path-reconstruction`)

Aliases: reconstruct path, path from predecessor, rekonstruer sti, gendan vej, backtrack path, prev array, predecessor array, shortest path output

Complexity: O(length of path) <= O(V)

Notes: Walk from target back to source via prev, then reverse. If prev[target] == null and target != source there is no path. Works for BFS, Dijkstra, A*, Bellman-Ford.

```text
# Rebuild the path source -> target from a predecessor array (from BFS, Dijkstra, A*, ...).
# Input: prev[v] = predecessor of v (null for source and unreachable vertices), source, target.
# Returns the list of vertices from source to target, or EMPTY if target is unreachable.
# Data flow: follow prev from target back to the start, then reverse.
function buildPath(prev, source, target):
    path = empty list
    v = target
    while v != null:              # stops at the vertex with no predecessor (the source, or a dead end)
        path.append(v)            # path is collected backwards: target first
        v = prev[v]
    reverse(path)                 # now source ... target
    if path is empty or path[0] != source:   # chain did not end at source: target unreachable
        return EMPTY                 # unreachable
    return path
```

### Depth-first search (recursive) (`dfs-recursive`)

Aliases: DFS, depth first search, dybde først søgning, dybde-først, recursive graph traversal, rekursiv grafsøgning, reachability, nåbarhed

Complexity: O(V + E) with adjacency list; space O(V) (recursion depth up to V)

Notes: Use for reachability, components, cycle detection, topological sort. NOT shortest paths. Deep graphs can overflow the call stack -> use iterative version.

```text
# Depth-first search from source: visits every vertex reachable from it, going deep first.
# Input: G = graph, source = start vertex. No return value; visit(u) runs once per reached vertex.
# Data flow: the recursion (call stack) is the stack of vertices currently being explored.
function DFS(G, source):
    for each vertex v: visited[v] = false     # nothing discovered yet
    explore(source)

function explore(u):
    visited[u] = true             # mark on entry so cycles cannot cause infinite recursion
    visit(u)                              # preorder action
    for each v adjacent to u:
        if not visited[v]:        # only follow edges to undiscovered vertices
            explore(v)            # go deeper before trying u's next neighbour
    # postorder action here (finish time)
```

### Depth-first search (iterative, explicit stack) (`dfs-iterative`)

Aliases: iterative dfs, dfs with stack, dfs stak, iterativ dybde først, non-recursive dfs

Complexity: O(V + E); space O(V + E) worst case (vertices can be pushed several times)

Notes: Mark visited when POPPED so a vertex pushed twice is handled once. Visit order can differ from the recursive version (neighbours come out reversed). Replace stack by queue and you get BFS-like behaviour.

```text
# Depth-first search with an explicit stack S (avoids deep recursion).
# Input: G = graph, source = start vertex. No return value; visit(u) runs once per reached vertex.
# Data flow: S holds vertices waiting to be explored; a vertex may be pushed several times,
# so visited is checked again when it is popped.
function DFSiter(G, source):
    for each vertex v: visited[v] = false     # nothing explored yet
    S = stack containing source
    while S is not empty:
        u = S.pop()               # most recently pushed = deepest candidate
        if visited[u]: continue   # stale duplicate: u was already explored via another path
        visited[u] = true         # mark when POPPED (not when pushed)
        visit(u)
        for each v adjacent to u:
            if not visited[v]:
                S.push(v)         # explore later; the last neighbour pushed is explored first
```

### Connected components (undirected graph) (`connected-components`)

Aliases: components, connected, sammenhængskomponenter, sammenhængende, is graph connected, er grafen sammenhængende, number of components, islands

Complexity: O(V + E)

Notes: Graph is connected iff the count is 1 (one BFS/DFS from any vertex reaches all V). For DIRECTED graphs this gives weak components only; strongly connected components need Kosaraju/Tarjan. needs: dfs-recursive.

```text
# Label the connected components of an undirected graph.
# Input: G = undirected graph. Returns (count, comp): count = number of components,
# comp[v] = component number 0..count-1 of vertex v. Connected iff count == 1.
# Data flow: scan all vertices; each unlabelled one starts a DFS that labels its whole component.
function components(G):
    for each vertex v: comp[v] = -1       # -1 = not labelled yet
    count = 0                     # next free component number
    for each vertex v in G.V:
        if comp[v] == -1:         # v is in a component we have not seen: start a new one
            label(v, count)       # flood-fill the entire component with this number
            count = count + 1
    return (count, comp)

function label(u, c):             # DFS that stamps component number c on everything reachable
    comp[u] = c                   # also serves as the visited mark
    for each v adjacent to u:
        if comp[v] == -1: label(v, c)     # unlabelled neighbour: same component
```

### Cycle detection in an undirected graph (`cycle-undirected`)

Aliases: detect cycle undirected, find cycle, har grafen en cyklus, cyklus uorienteret, is a tree, er et træ, forest check, acyclic

Complexity: O(V + E) (a graph with >= V edges in one component must have a cycle)

Notes: DFS: a visited neighbour that is not the parent => cycle. Compare edges, not vertices, if multi-edges exist (assume simple graph). Tree check: connected AND E == V - 1. Alternative: union-find, edge joining same set => cycle.

```text
# Does an undirected (simple) graph contain a cycle?
# Input: G = undirected graph. Returns true if some cycle exists, else false.
# Data flow: DFS from every unvisited vertex; meeting an already visited vertex that is not
# the one we just came from means there are two different routes to it = a cycle.
function hasCycle(G):
    for each vertex v: visited[v] = false
    for each vertex s in G.V:     # loop over all vertices: graph may be disconnected
        if not visited[s] and dfs(s, null): return true    # s has no parent
    return false

function dfs(u, parent):          # parent = vertex we arrived from (its edge is not a cycle)
    visited[u] = true
    for each v adjacent to u:
        if not visited[v]:
            if dfs(v, u): return true     # cycle found deeper: propagate
        else if v != parent:      # visited and not the edge we came by: back edge
            return true
    return false                  # no cycle through u
```

### Cycle detection in a directed graph (recursion stack / colours) (`cycle-directed`)

Aliases: directed cycle, isCyclic, recStack, cyklus orienteret, DAG check, is dag, back edge, tilbagekant, deadlock detection

Complexity: O(V + E) with adjacency list (O(V^2) with matrix as in exam 2024)

Notes: A cycle exists iff DFS finds a BACK edge: an edge to a vertex still on the recursion stack (grey). Visited-but-finished (black) is fine (cross/forward edge). Loop over ALL start vertices for disconnected graphs (exam 2024 Q2.4). Meaning of a cycle in a follower graph: a post can circulate forever.

```text
# Does a directed graph contain a cycle? (false = it is a DAG)
# Input: G = directed graph. Returns true if a cycle exists, else false.
# Data flow: DFS with three colours. WHITE = unseen, GREY = on the current recursion stack,
# BLACK = finished. An edge to a GREY vertex is a back edge, which closes a cycle.
function isCyclic(G):
    for each vertex v: state[v] = WHITE
    for each vertex v in G.V:     # all start vertices: graph may be disconnected
        if state[v] == WHITE and visit(v): return true
    return false

function visit(u):
    state[u] = GREY                      # on recursion stack
    for each v adjacent to u:
        if state[v] == GREY: return true      # edge back to an ancestor: cycle
        if state[v] == WHITE and visit(v): return true   # cycle found deeper
        # BLACK: already fully explored, cannot reach u again, ignore
    state[u] = BLACK                     # finished
    return false
```

### Topological sort (DFS, reverse postorder) (`topological-sort-dfs`)

Aliases: topological sort, topologisk sortering, toposort, topo sort, DAG ordering, dependency order, build order, afhængighedsrækkefølge, reverse postorder

Complexity: O(V + E)

Notes: Only for DAGs (directed acyclic). Push vertex AFTER all its descendants are done; reverse the list. If a back edge is found there is a cycle and no topological order exists. Order is not unique.

```text
# Topological order of a DAG via DFS: every edge u -> v puts u before v in the result.
# Input: G = directed graph. Returns the ordered vertex list, or CYCLE if G has a cycle.
# Data flow: a vertex is appended when it FINISHES (all descendants already appended),
# so the list is a reverse topological order; reversing it gives the answer.
function topoSort(G):
    for each vertex v: state[v] = WHITE   # WHITE = unseen, GREY = on stack, BLACK = done
    order = empty list            # vertices in finishing order
    for each vertex v in G.V:     # all start vertices: graph may be disconnected
        if state[v] == WHITE:
            if not dfs(v, order): return CYCLE   # back edge found: no order exists
    reverse(order)                # last finished = first in topological order
    return order

function dfs(u, order):           # returns false if a cycle is found
    state[u] = GREY               # u is on the recursion stack
    for each v adjacent to u:
        if state[v] == GREY: return false     # back edge: cycle
        if state[v] == WHITE and not dfs(v, order): return false   # cycle found deeper
    state[u] = BLACK              # all vertices reachable from u are finished
    order.append(u)                      # postorder
    return true
```

### Topological sort (Kahn, in-degree queue) (`topological-sort-kahn`)

Aliases: kahn, kahn's algorithm, in-degree topological sort, indgrad, topological order queue, course prerequisites, task scheduling

Complexity: O(V + E)

Notes: Repeatedly remove vertices with in-degree 0. If fewer than V vertices were output, the graph has a cycle. Using a priority queue instead of a queue gives the lexicographically smallest order (then O((V+E) log V)).

```text
# Topological order of a DAG with Kahn's algorithm (repeatedly remove sources).
# Input: G = directed graph. Returns the ordered vertex list, or CYCLE if G has a cycle.
# Data flow: indeg[v] = number of unprocessed edges into v; Q holds vertices with indeg 0
# (no remaining prerequisite). Removing u lowers its neighbours' in-degrees.
function kahn(G):
    for each vertex v: indeg[v] = 0
    for each edge (u, v): indeg[v] = indeg[v] + 1     # count incoming edges
    Q = queue of all v with indeg[v] == 0     # start: vertices with no prerequisites
    order = empty list
    while Q is not empty:
        u = Q.dequeue()           # u has no unprocessed prerequisites left
        order.append(u)           # so it can be placed next
        for each v adjacent to u:
            indeg[v] = indeg[v] - 1       # edge u -> v is now satisfied
            if indeg[v] == 0: Q.enqueue(v)    # v's last prerequisite is done
    if length(order) < V: return CYCLE    # vertices on a cycle never reach indeg 0
    return order
```

### Dijkstra's algorithm (priority queue) (`dijkstra`)

Aliases: dijkstra, shortest path weighted, korteste vej, single source shortest path, SSSP, priority queue shortest path, prioritetskø, vægtet korteste vej

Complexity: O((V + E) log V) with binary heap; O(V^2) with array; O(E + V log V) with Fibonacci heap; space O(V)

Notes: REQUIRES non-negative weights: a finalised vertex is never improved; a negative edge could lower it later (use Bellman-Ford). Greedy: extract smallest tentative dist. Lazy-deletion version below skips stale entries instead of decrease_priority.

```text
# Dijkstra: shortest paths from source in a graph with NON-NEGATIVE edge weights.
# Input: G = weighted graph, source. Returns (dist, prev): dist[v] = length of the shortest
# path source -> v (INF if unreachable), prev[v] = predecessor on it (see buildPath).
# Data flow: Q holds (tentative distance, vertex) entries; the smallest is final when
# extracted, then its outgoing edges are relaxed (lazy deletion: stale entries are skipped).
function Dijkstra(G, source):
    for each vertex v: dist[v] = INF; prev[v] = null   # dist[v] = best distance known so far
    dist[source] = 0
    Q = priority queue with (0, source)
    while Q is not empty:
        (d, u) = Q.extract_min()          # closest unfinalised vertex: d == dist[u] is final
        if d > dist[u]: continue              # stale entry
        for each arc (u, v) with weight w:
            alt = dist[u] + w             # candidate: reach v through u
            if alt < dist[v]:             # better than anything known: relax the edge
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
# Dijkstra without a heap, for a dense graph given as a weight matrix: O(V^2).
# Input: W[u][v] = edge weight or INF if no edge (weights >= 0), source, n = vertex count.
# Returns (dist, prev) like Dijkstra. Data flow: n rounds, each finalises the closest
# unfinished vertex (found by a linear scan) and relaxes its edges.
function DijkstraArray(W, source, n):     # W[u][v] = weight or INF
    for v = 0 to n - 1: dist[v] = INF; prev[v] = null; done[v] = false   # done = distance is final
    dist[source] = 0
    for k = 1 to n:               # at most one vertex is finalised per round
        u = unfinished vertex with smallest dist[u]    # linear scan O(V)
        if u does not exist or dist[u] == INF: break   # rest is unreachable
        done[u] = true            # dist[u] is final (non-negative weights)
        for v = 0 to n - 1:
            if not done[v] and W[u][v] != INF and dist[u] + W[u][v] < dist[v]:   # edge exists, shorter via u
                dist[v] = dist[u] + W[u][v]
                prev[v] = u
    return (dist, prev)
```

### Bellman-Ford (negative weights, negative cycle detection) (`bellman-ford`)

Aliases: bellman ford, negative edges, negative weights, negative cycle, negative kanter, negativ cyklus, relaxation, edge relaxation, shortest path negative

Complexity: O(V * E); space O(V)

Notes: Relax every edge V-1 times; a V-th pass that still improves something proves a reachable negative cycle (shortest path undefined). Early exit if a pass changes nothing. Undirected negative edge = negative cycle.

```text
# Bellman-Ford: shortest paths from source, negative edge weights allowed.
# Input: G = weighted directed graph (edge list), source. Returns (dist, prev) or
# NEGATIVE_CYCLE if a negative cycle is reachable from source.
# Data flow: relax every edge V-1 times; a shortest path has at most V-1 edges, so after
# pass i all paths of <= i edges are correct. dist[v] = best distance known so far.
function BellmanFord(G, source):
    for each vertex v: dist[v] = INF; prev[v] = null
    dist[source] = 0
    for i = 1 to V - 1:           # V-1 passes are enough without negative cycles
        changed = false
        for each edge (u, v, w):
            if dist[u] != INF and dist[u] + w < dist[v]:   # u reached, going via u is shorter
                dist[v] = dist[u] + w
                prev[v] = u
                changed = true
        if not changed: break     # nothing improved: distances are final, stop early
    for each edge (u, v, w):      # extra pass: any further improvement proves a negative cycle
        if dist[u] != INF and dist[u] + w < dist[v]:
            return NEGATIVE_CYCLE
    return (dist, prev)
```

### A* search (open/closed set, f = g + h) (`astar`)

Aliases: a star, a-star, A*, astar, heuristic search, heuristisk søgning, best first, informed search, pathfinding, open set, closed set, f g h

Complexity: worst O(E log V) like Dijkstra (exponential in depth with a bad heuristic: O(b^d)); with a good heuristic far fewer vertices expanded; space O(V)

Notes: f(n) = g(n) + h(n): cost so far + estimate to goal. h admissible (never overestimates) => optimal path. h consistent (h(u) <= w(u,v) + h(v)) => each vertex expanded once (closed set safe). h = 0 gives Dijkstra; h perfect gives a straight line. Needs a goal and a meaningful heuristic (coordinates).

```text
# A* search: cheapest path start -> goal, guided by a heuristic h(v) = estimate of the
# remaining cost from v to goal (admissible: never too high, so the result is optimal).
# Input: G = weighted graph (weights >= 0), start, goal, h. Returns (path, cost) or FAILURE.
# Data flow: g[v] = cheapest cost found from start to v; open holds (f, g, v) entries and
# the smallest f = g + h is expanded first. Like Dijkstra but with a goal and a heuristic.
function AStar(G, start, goal, h):
    for each vertex v: g[v] = INF; prev[v] = null     # g[v] = best known cost start -> v
    g[start] = 0
    open = priority queue with (h(start), 0, start)     # ordered by f = g + h
    while open is not empty:
        (f, gu, u) = open.extract_min()       # most promising vertex (smallest f)
        if gu > g[u]: continue                          # stale entry
        if u == goal: return (buildPath(prev, start, goal), g[goal])   # goal popped: path is optimal
        for each arc (u, v) with weight w:
            alt = g[u] + w                    # cost of reaching v through u
            if alt < g[v]:                              # better route (re-open if needed)
                g[v] = alt
                prev[v] = u
                open.insert((alt + h(v), alt, v))       # priority f = g + h
    return FAILURE                                      # goal unreachable
```

### A* on a grid: neighbours (4/8) and heuristics (Manhattan, Euclid, Chebyshev) (`astar-grid-heuristics`)

Aliases: manhattan distance, euclidean distance, chebyshev distance, octile, grid heuristic, heuristik gitter, 4-connected, 8-connected, diagonal movement, grid neighbours, gitter naboer

Complexity: heuristic O(1); grid with R x C cells: V = RC, E <= 8V

Notes: Pick h that never overestimates for YOUR movement rules: 4-neighbour, cost 1 -> Manhattan. 8-neighbour, all moves cost 1 -> Chebyshev; diagonal cost sqrt2 -> octile (or Euclid, weaker but admissible). Euclid is admissible for any movement but expands more. Obstacles only make real cost larger, so all stay admissible.

```text
# Heuristics and neighbour rules for A* on a grid (cells (x, y), W columns, H rows).
# Each formula gives h = estimated cost between cell (x1,y1) and the goal (x2,y2);
# pick the one that never overestimates for YOUR movement rules (admissible).
dx = |x1 - x2|;  dy = |y1 - y2|          # distance in columns / rows
Manhattan (4 dirs, cost 1):          h = dx + dy
Euclid    (any direction):           h = sqrt(dx^2 + dy^2)
Chebyshev (8 dirs, all cost 1):      h = max(dx, dy)
Octile    (8 dirs, diag = sqrt2):    h = (dx + dy) + (sqrt2 - 2) * min(dx, dy)

4 neighbours: (x+1,y) (x-1,y) (x,y+1) (x,y-1)
8 neighbours: all (x+i, y+j), i,j in {-1,0,1}, not both 0
valid(nx, ny): 0 <= nx < W and 0 <= ny < H and grid[ny][nx] is not a wall    # check bounds before indexing
step cost: 1 for straight, sqrt2 for diagonal (or 1 if Chebyshev model)
```

### Shortest path on a grid with BFS (`grid-bfs`)

Aliases: grid pathfinding, maze solver, labyrint, gitter korteste vej, grid bfs, flood fill, 2d grid, robot grid, shortest path in maze

Complexity: O(R * C) time and space

Notes: Every free cell is a vertex, each of the 4 (or 8) neighbours an edge of weight 1; the graph is implicit, no adjacency list needed. Weighted terrain -> Dijkstra / A*. Check bounds BEFORE indexing.

```text
# Shortest path length on a grid with BFS (4-neighbour moves, each cost 1).
# Input: grid R x C of free/blocked cells, start and goal cells. Returns the number of steps
# from start to goal, or -1 if the goal is unreachable.
# Data flow: dist[r][c] = steps from start (-1 = not reached, doubles as visited); queue Q
# holds reached cells whose neighbours are not yet explored.
function gridBFS(grid, R, C, start, goal):
    dist[r][c] = -1 for all cells         # nothing reached yet
    dist[start] = 0
    Q = queue containing start
    while Q is not empty:
        (r, c) = Q.dequeue()              # closest unexplored cell
        if (r, c) == goal: return dist[r][c]  # BFS: first arrival is a shortest path
        for (dr, dc) in [(1,0), (-1,0), (0,1), (0,-1)]:   # down, up, right, left
            nr = r + dr;  nc = c + dc     # neighbour cell
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] is free and dist[nr][nc] == -1:   # in bounds, open, unvisited
                dist[nr][nc] = dist[r][c] + 1
                Q.enqueue((nr, nc))
    return -1                                    # unreachable
```

### Floyd-Warshall (all-pairs shortest paths) (`floyd-warshall`)

Aliases: floyd warshall, all pairs shortest path, APSP, alle par korteste veje, distance matrix, transitive closure, afstandsmatrix

Complexity: time O(V^3); space O(V^2)

Notes: k must be the OUTER loop. dist initialised from the weight matrix (0 on diagonal, INF if no edge). Handles negative edges (not negative cycles: dist[i][i] < 0 reveals one). Alternative: Dijkstra from every vertex, O(V (V+E) log V), better for sparse graphs. Exam 2024 Jan: meter data-loss matrix -> best collection point = row with smallest sum.

```text
# Floyd-Warshall: shortest distances between ALL pairs of vertices.
# Input: W = n x n weight matrix (W[i][i] = 0, W[i][j] = INF if no edge). Returns d, where
# d[i][j] = length of the shortest path i -> j (INF if none).
# Data flow: after round k, d[i][j] is the best path using only vertices 0..k as
# intermediate stops; round k asks "is it shorter to go i -> k -> j?".
function FloydWarshall(W, n):
    d = copy of W                # d[i][i] = 0, d[i][j] = INF if no edge
    for k = 0 to n - 1:          # k must be the OUTER loop (allowed intermediate vertex)
        for i = 0 to n - 1:
            for j = 0 to n - 1:
                if d[i][k] + d[k][j] < d[i][j]:   # detour through k is shorter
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
# Bidirectional BFS: shortest path (in edges) by searching from both ends until they meet.
# Input: G = unweighted graph, source, target. Returns the vertex path source -> target,
# or EMPTY if unreachable.
# Data flow: one full BFS level from the source side, then one from the target side; after
# each round, vertices reached by BOTH searches are meeting candidates, pick the best.
function BidirectionalBFS(G, source, target):
    if source == target: return [source]      # edge case: trivial path
    distS[all] = INF;  distT[all] = INF;  prevS[all] = null;  prevT[all] = null   # S = from source, T = from target
    distS[source] = 0;  distT[target] = 0
    QS = queue with source;  QT = queue with target     # frontier of each search
    while QS is not empty and QT is not empty:    # a side with an empty frontier cannot grow: no path
        expandLevel(QS, distS, prevS)         # one whole level from the source side
        expandLevel(QT, distT, prevT)         # one whole level from the target side
        best = null
        for each vertex v:            # meeting vertex = reached by both searches
            if distS[v] < INF and distT[v] < INF:
                if best == null or distS[v] + distT[v] < distS[best] + distT[best]:   # shortest total path
                    best = v
        if best != null: return JoinPaths(best, prevS, prevT)   # source->best plus best->target
    return EMPTY

function expandLevel(Q, dist, prev):  # process exactly the vertices currently in Q
    for i = 1 to Q.size():                # exactly the current level
        u = Q.dequeue()
        for each v adjacent to u:
            if dist[v] == INF:            # undiscovered from this side
                dist[v] = dist[u] + 1
                prev[v] = u
                Q.enqueue(v)              # becomes part of the NEXT level
```

### Visit several goals: nearest-goal greedy with Dijkstra (exam 2026 Q4d) (`multi-goal-dijkstra`)

Aliases: multiple goals, delivery robot, traveling salesman heuristic, TSP nearest neighbour, nearest neighbour heuristic, flere mål, visit all goals, DeliverToMultipleGoals, approximate tsp, travelling salesman

Complexity: g Dijkstra runs: O(g (V + E) log V); result not optimal (NP-hard problem, nearest neighbour is a heuristic)

Notes: Exam allows an approximate answer. From the current position repeatedly Dijkstra to every remaining goal (or one run from current node, read all dist), go to the closest, append path, repeat. Better: precompute pairwise goal distances then 2-opt, or exact DP over subsets O(2^g g^2) for tiny g. Handle unreachable goals (skip/report).

```text
# Visit several goals greedily: always travel to the nearest remaining goal (nearest-neighbour
# heuristic; NOT guaranteed optimal because the problem is TSP-like and NP-hard).
# Input: G = weighted graph, start node, goals = set of target nodes. Returns (fullPath,
# totalCost) covering all reachable goals in the chosen order.
# Data flow: from current, run Dijkstra to each remaining goal, take the cheapest, move there.
function DeliverToMultipleGoals(Graph G, Node start, Set goals):
    current = start               # where the robot is now
    remaining = copy of goals     # goals not yet visited
    fullPath = [start]
    totalCost = 0
    while remaining is not empty:
        best = null; bestPath = null; bestCost = INF    # nearest goal found this round
        for each g in remaining:
            (path, cost) = Dijkstra(G, current, g)      # shortest path current -> g
            if cost < bestCost:
                best = g; bestPath = path; bestCost = cost
        if best == null: break                      # remaining goals unreachable
        fullPath.append(bestPath without its first node)   # first node = current, already in fullPath
        totalCost = totalCost + bestCost
        current = best            # continue from the goal just reached
        remaining.remove(best)    # progress: one goal fewer each round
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
# Prim with a priority queue: grows ONE tree from start, always adding the cheapest edge leaving it.
# Input: G = undirected weighted graph (adjacency lists), start = vertex to grow from.
# Output: (M, total) = list of MST edges and their total weight; G is not changed.
# Data flow: PQ holds candidate edges (w, u, v) with u in the tree; pop the cheapest, add v if new.
function Prim(G, start):
    for each vertex v: inTree[v] = false          # no vertex is in the tree yet
    inTree[start] = true                          # the tree starts as the single vertex start
    M = empty edge set;  total = 0                # chosen edges and their weight sum
    PQ = priority queue of edges (w, u, v)        # ordered by w (min first)
    for each arc (start, v, w): PQ.insert((w, start, v))   # first candidate edges leave start
    while PQ is not empty and |M| < V - 1:        # stop when tree is complete (V - 1 edges) or no candidates
        (w, u, v) = PQ.extract_min()              # cheapest candidate edge crossing tree / non-tree cut
        if inTree[v]: continue                    # stale edge: v was reached earlier by a cheaper edge
        inTree[v] = true                          # v joins the tree (u is already in it)
        M.add((u, v));  total = total + w         # edge (u, v) is in the MST (cut property)
        for each arc (v, x, w2):                  # new candidate edges leaving the tree through v
            if not inTree[x]: PQ.insert((w2, v, x))   # skip edges back into the tree (would make a cycle)
    return (M, total)          # |M| < V - 1  =>  graph not connected
```

### Prim's algorithm O(V^2) (key[] array, adjacency matrix) (`prim-array`)

Aliases: prim simple, prim matrix, prim array, prim key parent, prim O(V^2), prim uden heap, prim dense graph, exam prim

Complexity: O(V^2); space O(V) (+ matrix O(V^2)); best for dense graphs

Notes: key[v] = cheapest edge weight connecting v to the tree, parent[v] = the tree vertex it comes from. Each round: pick non-tree vertex with smallest key (linear scan), add it, update keys of its neighbours. Order of picking vertices = 'order added to MST' (exam 2026 Q3a). Ties: pick smallest index/alphabetical.

```text
# Prim, O(V^2) version without heap: key[] array plus linear scan for the minimum.
# Input: W = n x n weight matrix (INF if no edge), n = #vertices, start = root vertex.
# Output: parent[] describing the MST (edge (parent[v], v) for every v except start).
# Invariant: for a non-tree vertex v, key[v] = cheapest edge weight connecting v to the tree.
function PrimArray(W, n, start):              # W[u][v] = weight, INF if no edge
    for v = 0 to n - 1: key[v] = INF; parent[v] = null; inTree[v] = false   # nothing reached yet
    key[start] = 0                            # start is picked first (smallest key)
    for k = 1 to n:                           # each round adds exactly one vertex to the tree
        u = non-tree vertex with smallest key[u]          # linear scan: the cheapest connection
        if u does not exist or key[u] == INF: break      # disconnected
        inTree[u] = true                      # u is now final (its key edge is in the MST)
        for v = 0 to n - 1:                   # u may offer cheaper connections to its neighbours
            if not inTree[v] and W[u][v] < key[v]:
                key[v] = W[u][v]              # new cheapest edge from the tree to v
                parent[v] = u                 # remember which tree vertex it comes from
    return parent                              # edges (parent[v], v) for v != start
```

### Kruskal's algorithm (sort edges + union-find) (`kruskal`)

Aliases: kruskal, kruskals algorithm, mst kruskal, sort edges, mindste udspændende træ kruskal, cheapest edge first, spanning forest

Complexity: O(E log E) = O(E log V) (sorting dominates); union-find ~O(E alpha(V)); space O(V + E)

Notes: Take edges in increasing weight; keep an edge iff its endpoints are in DIFFERENT components (else it closes a cycle). Stop after V-1 edges. On a disconnected graph it yields a minimum spanning FOREST. Good for sparse graphs / edge lists. needs: union-find.

```text
# Kruskal: take edges in increasing weight order, keep an edge if it joins two different components.
# Input: V = vertices, edges = list of (u, v, w). Output: (M, total) = MST (or forest) and its weight.
# Data flow: union-find tells whether u and v are already connected; if not, the edge is safe.
function Kruskal(V, edges):
    sort edges by weight ascending            # cheapest first (greedy); this sort dominates the cost
    for each vertex v: makeSet(v)             # every vertex starts as its own component
    M = empty list;  total = 0                # chosen edges and their weight sum
    for each edge (u, v, w) in edges:
        if find(u) != find(v):                # different components: edge cannot close a cycle
            union(u, v)                       # merge the two components
            M.append((u, v, w));  total = total + w     # edge is in the MST
            if |M| == V - 1: break            # tree complete, remaining edges would only make cycles
    return (M, total)                         # |M| < V - 1 means graph disconnected (a forest)
```

### Union-find / disjoint sets (path compression + union by rank) (`union-find`)

Aliases: disjoint set, disjoint sets, DSU, union find, unionfind, find union, path compression, unionering, rank, disjunkte mængder, equivalence classes

Complexity: find/union amortised O(alpha(n)) ~ O(1) with both optimisations (inverse Ackermann); only compression or only rank: O(log n); naive: O(n); space O(n)

Notes: Representative = root of the tree. find compresses the path (all nodes on it point to root). union attaches the shorter tree under the taller (rank ~ height). Always union the ROOTS, not the arguments. Used by Kruskal, connected components, cycle detection.

```text
# Union-find (disjoint sets): maintains a partition of elements into sets, supports find and union.
# Each set is a tree; parent[x] = parent of x (a root has parent[x] == x and is the set representative).
# rank[x] = upper bound on the height of the tree rooted at x (only meaningful for roots).
function makeSet(x):                         # create the singleton set {x}
    parent[x] = x                            # x is its own root
    rank[x] = 0                              # single node: height 0

function find(x):                            # returns the representative (root) of x's set
    if parent[x] != x:                       # x is not a root: climb up
        parent[x] = find(parent[x])          # path compression: point x straight at the root
    return parent[x]                         # root reached (base case: parent[x] == x)

function union(a, b):                        # returns false if already same set
    ra = find(a);  rb = find(b)              # always link ROOTS, never the arguments themselves
    if ra == rb: return false                # same root = same set: nothing to merge
    if rank[ra] < rank[rb]: swap(ra, rb)     # make ra the root with the larger rank
    parent[rb] = ra                          # attach lower rank under higher (keeps trees shallow)
    if rank[ra] == rank[rb]: rank[ra] = rank[ra] + 1   # equal heights: result is one level taller
    return true                              # two sets were merged into one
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
# Degree-constrained Prim (heuristic): like Prim, but no tree vertex may get more than k tree edges.
# Input: G, start, k = max degree. Output: edge set M, or FAILURE if the heuristic gets stuck.
# Change vs plain Prim: deg[] counts tree edges per vertex; marked (NEW).
function PrimDegree(G, start, k):
    for each vertex v: inTree[v] = false; deg[v] = 0     # deg[v] = number of tree edges at v
    inTree[start] = true
    M = empty edge set
    PQ = priority queue of (w, u, v);  insert all arcs of start   # candidates (w, u in tree, v)
    while PQ is not empty and |M| < V - 1:
        (w, u, v) = PQ.extract_min()        # cheapest candidate edge
        if inTree[v]: continue              # stale edge: v already in the tree
        if deg[u] >= k: continue            # u is saturated: skip this edge  (NEW)
        inTree[v] = true                    # v joins the tree
        deg[u] = deg[u] + 1                 # (NEW) u gets one more tree edge
        deg[v] = deg[v] + 1                 # (NEW) v starts with its edge to u
        M.add((u, v))                       # accept edge (u, v)
        for each arc (v, x, w2):            # new candidates leaving through v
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
# Brute force: allSubsets visits every subset of A via bitmasks; bruteForceTSP tries every tour.
# allSubsets input: array A of n elements; calls process(subset) for each of the 2^n subsets.
# bruteForceTSP input: dist = n x n distance matrix; returns the cost of the cheapest round trip.
function allSubsets(A, n):
    for mask = 0 to 2^n - 1:                         # each n-bit number encodes one subset
        subset = { A[i] : bit i of mask is 1 }       # bit i set = A[i] is included
        process(subset)                              # user-defined work on this subset

function bruteForceTSP(dist, n):            # fix city 0 as start
    best = INF                                       # cheapest tour found so far
    for each permutation p of cities 1..n-1:         # (n-1)! orders; fixing city 0 removes rotations
        cost = dist[0][p[0]] + sum dist[p[i]][p[i+1]] + dist[p[n-2]][0]   # 0 -> p ... -> back to 0
        best = min(best, cost)                       # keep the cheapest
    return best
```

### Divide and conquer template (`divide-and-conquer-template`)

Aliases: divide and conquer, del og hersk, divide conquer combine, D&C, split and merge, recursive divide

Complexity: T(n) = a T(n/b) + f(n): see master theorem. merge sort: O(n log n); binary search: O(log n)

Notes: Three steps: divide, conquer (recurse on subproblems, base case = trivial size), combine. State the recurrence and solve it. Subproblems must be independent (else DP).

```text
# Divide and conquer template: split into independent subproblems, solve each recursively, combine.
# Input: a problem instance; output: its solution. Cost: T(n) = a*T(n/b) + f(n), f = divide + combine work.
function solve(problem):
    if size(problem) <= BASE:
        return solveDirectly(problem)         # base case: small enough to solve at once (stops recursion)
    (p1, p2) = divide(problem)                # e.g. halves
    r1 = solve(p1)                            # conquer: solve each part recursively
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
# Maximum subarray sum (non-empty, contiguous). maxSub = divide and conquer, kadane = linear scan.
# Input: array A (maxSub on range lo..hi). Output: the largest sum of any contiguous part. A is unchanged.
# D&C idea: best is fully in the left half, fully in the right half, or crosses the midpoint.
function maxSub(A, lo, hi):
    if lo == hi: return A[lo]                # base case: one element is its own best subarray
    mid = (lo + hi) / 2                      # split point
    left  = maxSub(A, lo, mid)               # best entirely in the left half
    right = maxSub(A, mid + 1, hi)           # best entirely in the right half
    s = 0;  bl = -INF                        # bl = best sum of a suffix of the left half (ends at mid)
    for i = mid down to lo:  s = s + A[i];  bl = max(bl, s)      # extend leftwards, remember the max
    s = 0;  br = -INF                        # br = best sum of a prefix of the right half (starts at mid+1)
    for j = mid + 1 to hi:   s = s + A[j];  br = max(br, s)      # extend rightwards, remember the max
    return max(left, right, bl + br)         # bl + br = best subarray crossing the midpoint

# Kadane: cur = best sum of a subarray ENDING at index i; best = max over all i.
function kadane(A):                       # O(n)
    best = A[0];  cur = A[0]                 # first element is the only subarray ending at index 0
    for i = 1 to n - 1:
        cur = max(A[i], cur + A[i])          # extend the previous subarray, or start fresh at A[i]
        best = max(best, cur)                # answer = best end-point over all positions
    return best
```

### Count inversions (merge sort) + closest pair idea (`count-inversions`)

Aliases: inversions, inversioner, count inversions, merge sort count, closest pair of points, tætteste par, closest pair, divide and conquer examples

Complexity: inversions O(n log n) time, O(n) space (brute force O(n^2)); closest pair O(n log n)

Notes: Inversion = pair i < j with A[i] > A[j]. While merging, if the right element goes first, it forms an inversion with ALL remaining left elements (mid - i + 1). Closest pair idea: sort by x, split in halves, d = min(dLeft, dRight), then check only points within d of the dividing line, sorted by y, each against its next <= 7 neighbours -> O(n log n).

```text
# Count inversions (pairs i < j with A[i] > A[j]) while merge sorting A.
# Input: A, helper buffer tmp (same size), range lo..hi. Output: returns the inversion count of the range;
# A[lo..hi] ends up sorted (side effect). Data flow: inversions = left + right + those across the merge.
function sortCount(A, tmp, lo, hi):
    if lo >= hi: return 0                          # 0 or 1 element: sorted, no inversions
    mid = (lo + hi) / 2
    c = sortCount(A, tmp, lo, mid) + sortCount(A, tmp, mid + 1, hi)   # inversions inside each half
    i = lo;  j = mid + 1;  k = lo                  # i: left half, j: right half, k: write position in tmp
    while i <= mid and j <= hi:                    # merge the two sorted halves
        if A[i] <= A[j]:
            tmp[k] = A[i];  i = i + 1              # left element is not larger: no inversion
        else:
            tmp[k] = A[j];  j = j + 1              # right element goes first
            c = c + (mid - i + 1)                  # A[i..mid] all > A[j]
        k = k + 1
    while i <= mid: tmp[k] = A[i]; i = i + 1; k = k + 1    # copy leftovers of the left half
    while j <= hi:  tmp[k] = A[j]; j = j + 1; k = k + 1    # copy leftovers of the right half
    copy tmp[lo..hi] back into A[lo..hi]           # the range is now sorted
    return c
```

### Greedy algorithm template (and when it is correct) (`greedy-template`)

Aliases: greedy, grådig algoritme, grådige algoritmer, greedy choice property, exchange argument, greedy strategy, local optimum

Complexity: usually dominated by the sort: O(n log n)

Notes: Correct only if (1) greedy-choice property (a locally best choice is part of SOME optimal solution) and (2) optimal substructure. Prove by exchange argument; disprove with a counterexample (e.g. coin change {1,3,4}). Greedy is a good fast approximation when not optimal.

```text
# Generic greedy algorithm: order the items by a criterion, then take each item that still fits.
# Input: set of items. Output: the chosen solution (optimal only if greedy-choice property holds).
# Choices are never undone; the criterion (sort key) is what makes it correct or not.
function greedy(items):
    sort items by the greedy criterion        # e.g. finish time, value/weight, edge weight
    solution = empty                          # the partial answer built so far
    for each item in sorted order:
        if item is feasible together with solution:   # constraint check (no overlap, fits, no cycle ...)
            add item to solution              # commit: this choice is final
    return solution

# Greedy = optimal:   activity selection (earliest finish), Huffman, Kruskal, Prim, Dijkstra, fractional knapsack
# Greedy != optimal:  0/1 knapsack, coin change with arbitrary coins, TSP nearest neighbour, graph colouring
```

### Activity selection / interval scheduling (greedy) (`activity-selection`)

Aliases: interval scheduling, activity selection problem, aktivitetsvalg, schedule meetings, meeting rooms, maximum non-overlapping intervals, earliest finish time, intervalplanlægning

Complexity: O(n log n) for the sort + O(n) scan; space O(n)

Notes: Sort by FINISH time, take every activity that starts at or after the last chosen finish. Sorting by start time or by duration is NOT optimal. Maximises the NUMBER of activities.

```text
# Activity selection: choose the maximum number of pairwise non-overlapping activities.
# Input: acts = list of (start, finish). Output: list of chosen activities in time order.
# Greedy rule: always take the compatible activity that finishes earliest (leaves most room).
function selectActivities(acts):              # acts = list of (start, finish)
    sort acts by finish ascending             # earliest finish first
    chosen = empty list
    lastFinish = -INF                         # finish time of the last chosen activity (none yet)
    for each (s, f) in acts:
        if s >= lastFinish:                   # starts after (or when) the last chosen one ends: no overlap
            chosen.append((s, f))             # take it
            lastFinish = f                    # next activity must start at or after f
    return chosen
```

### Coin change: greedy and its pitfall (`coin-change-greedy`)

Aliases: greedy coin change, making change, vekselpenge, mønter, coin problem, greedy counterexample, canonical coin system

Complexity: O(k) after coins sorted descending (k = number of denominations); O(amount / smallest coin) steps

Notes: Greedy is optimal for canonical systems (e.g. 1,2,5,10,20,50) but NOT in general: coins {1,3,4}, amount 6 -> greedy 4+1+1 = 3 coins, optimal 3+3 = 2 coins. Use the DP (coin-change-dp) when optimality is needed. Greedy may fail to find any solution (coins {5,4}, amount 8 needs 4+4, greedy takes 5 then stuck).

```text
# Greedy coin change: use as many of the largest coin as possible, then the next, and so on.
# Input: coins sorted descending, amount to pay. Output: number of coins, or FAIL if amount is left over.
# Not always optimal (coins {1,3,4}, amount 6 gives 4+1+1 instead of 3+3).
function greedyChange(coins, amount):         # coins sorted descending
    count = 0                                 # coins used so far
    for each c in coins:
        count = count + amount / c            # integer division: how many coins of value c fit
        amount = amount mod c                 # what is still unpaid
    if amount != 0: return FAIL               # remainder cannot be paid with the smaller coins
    return count
```

### Fractional knapsack (greedy by value/weight) (`fractional-knapsack`)

Aliases: knapsack greedy, fractional knapsack, brøk rygsæk, rygsækproblem greedy, value per weight, continuous knapsack

Complexity: O(n log n) time (sort), O(n) space

Notes: Items may be split, so take highest value/weight first and a fraction of the last. Greedy is NOT optimal for the 0/1 knapsack (items indivisible) - use DP there.

```text
# Fractional knapsack: items may be split; maximise total value within capacity W.
# Input: items = (value, weight), capacity W. Output: maximum total value (items not changed).
# Greedy rule: best value per unit weight first; the last item taken may be only partly used.
function fractionalKnapsack(items, W):       # items = (value, weight)
    sort items by value / weight descending  # most valuable per kilo first
    total = 0                                # value collected so far
    for each (v, w) in items:
        if W == 0: break                     # knapsack full
        take = min(w, W)                     # whole item if it fits, else the fraction that still fits
        total = total + v * (take / w)       # value is proportional to the amount taken
        W = W - take                         # remaining capacity
    return total
```

### Huffman coding (greedy, priority queue) (`huffman`)

Aliases: huffman, huffman tree, huffman kode, prefix code, optimal prefix code, compression, komprimering, huffmantræ

Complexity: O(n log n) for n distinct symbols; space O(n)

Notes: Repeatedly merge the two least frequent trees into one whose frequency is the sum; frequent symbols end up near the root = short codes. Codes: left edge 0, right edge 1; symbols are LEAVES so no code is a prefix of another. Total bits = sum freq * depth.

```text
# Huffman coding: builds an optimal prefix code (tree) from symbol frequencies, then reads off the codes.
# Input: symbols with frequencies freq. Output: root of the code tree; assignCodes fills codeOf[symbol].
# Greedy: repeatedly merge the two rarest trees, so rare symbols end up deep (long codes).
function Huffman(symbols, freq):
    PQ = min-priority queue of leaf nodes (freq[s], s)    # one leaf tree per symbol, ordered by frequency
    while PQ.size() > 1:                     # until only one tree remains
        a = PQ.extract_min()                 # rarest tree
        b = PQ.extract_min()                 # second rarest tree
        PQ.insert(new Node(freq = a.freq + b.freq, left = a, right = b))   # merge: frequency = sum
    return PQ.extract_min()              # root

# assignCodes: walk the tree; the path from the root (0 = left, 1 = right) is the code of a leaf.
function assignCodes(t, code):               # code = path from the root to t so far
    if t is leaf: codeOf[t.symbol] = code (use "0" if the tree is a single leaf)   # symbols only in leaves: prefix-free
    else:
        assignCodes(t.left,  code + "0")     # left edge appends 0
        assignCodes(t.right, code + "1")     # right edge appends 1
```

### Dynamic programming: top-down (memoisation) template (`dp-memoization-template`)

Aliases: memoization, memoisation, memo, top-down dp, dynamic programming, dynamisk programmering, caching recursion, overlapping subproblems, memoiseret rekursion

Complexity: time = (#distinct states) x (work per state); space = #states (+ recursion depth)

Notes: Recipe: 1) define state (what do the parameters mean?) 2) recurrence 3) base cases 4) answer = which state 5) cache. Needs optimal substructure AND overlapping subproblems. Use a sentinel (-1) for 'not computed'.

```text
# Top-down dynamic programming: plain recursion plus a cache so each state is computed only once.
# State = the parameters of f (decide what they mean first). memo[state] = answer for that state.
# Data flow: f asks smaller states (recursion), stores its result, later calls just look it up.
memo = table filled with UNKNOWN              # nothing computed yet

function f(state):
    if state is a base case: return base value          # smallest states have known answers
    if memo[state] != UNKNOWN: return memo[state]       # already solved: reuse (this is the speed-up)
    result = combine( f(smaller state 1), f(smaller state 2), ... )     # recurrence
    memo[state] = result                      # save before returning
    return result
```

### Dynamic programming: bottom-up (tabulation) template + Fibonacci (`dp-tabulation-template`)

Aliases: tabulation, bottom-up dp, dp table, fibonacci, fibonacci dynamic programming, dp tabel, iterative dp, fib

Complexity: Fibonacci: naive recursion O(2^n), memo/table O(n) time, O(n) space, rolling variables O(1) space

Notes: Fill the table in an order where every dependency is already computed. If row i only needs row i-1, keep two rows (space optimisation). Bottom-up avoids recursion depth limits.

```text
# Bottom-up dynamic programming, shown on Fibonacci: fill states in dependency order, no recursion.
# Input: n >= 0. Output: the n-th Fibonacci number. prev/cur = last two table entries (rolling, O(1) space).
function fibTable(n):
    if n <= 1: return n                       # base cases: fib(0) = 0, fib(1) = 1
    prev = 0;  cur = 1                        # fib(i-2) and fib(i-1) for i = 2
    for i = 2 to n:                           # each fib(i) depends only on the two before it
        next = prev + cur                     # fib(i) = fib(i-2) + fib(i-1)
        prev = cur                            # slide the window one step right
        cur = next
    return cur                                # cur = fib(n)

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
# 0/1 knapsack: each item is taken at most once; maximise total value within capacity W.
# Input: value[], weight[] of n items, capacity W. Output: best total value (which items: needs 2-D table).
# dp[w] = best value achievable with capacity w using the items processed so far; dp[0..W] = 0 is the base.
# Fill order: item by item; capacity DOWNWARDS so dp[w - weight[i]] still excludes item i. Answer: dp[W].
function knapsack(value, weight, n, W):
    dp[0..W] = 0                              # with no items every capacity holds value 0
    for i = 0 to n - 1:                       # consider item i
        for w = W down to weight[i]:          # downwards: item i is counted at most once
            dp[w] = max(dp[w], dp[w - weight[i]] + value[i])   # skip item i, or take it and fill the rest
    return dp[W]                              # best value with full capacity W

# 2-D recurrence: dp[i][w] = dp[i-1][w]                                  if weight[i] > w
#                          = max(dp[i-1][w], dp[i-1][w-weight[i]] + value[i])  otherwise
```

### Longest common subsequence (LCS) (`lcs`)

Aliases: longest common subsequence, længste fælles delsekvens, LCS, common subsequence, diff, sequence alignment

Complexity: O(m * n) time and space (O(min(m,n)) space if only the length is needed)

Notes: Subsequence (not necessarily contiguous) - NOT the same as longest common substring (reset to 0 on mismatch). dp[i][j] = LCS length of X[0..i-1], Y[0..j-1]. Recover the string by walking back from dp[m][n].

```text
# Longest common subsequence of strings X and Y (characters in order, not necessarily contiguous).
# dp[i][j] = LCS length of the prefixes X[0..i-1] and Y[0..j-1]. Row 0 / column 0 = 0 (empty prefix).
# Fill order: row by row (needs dp[i-1][j-1], dp[i-1][j], dp[i][j-1]). Answer: dp[m][n]. Returns the length.
function LCS(X, Y):
    m = length(X);  n = length(Y)
    dp[0..m][0..n] = 0                        # base row and column: an empty prefix has no common part
    for i = 1 to m:
        for j = 1 to n:
            if X[i-1] == Y[j-1]:              # last characters match: they extend the LCS of both shorter prefixes
                dp[i][j] = dp[i-1][j-1] + 1
            else:                             # mismatch: drop the last char of X or of Y, keep the better
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]                           # whole X against whole Y
```

### Edit distance (Levenshtein) (`edit-distance`)

Aliases: levenshtein, levenshtein distance, edit distance, redigeringsafstand, string distance, spell checker, stavekontrol, minimum edits

Complexity: O(m * n) time and space (O(n) space with two rows)

Notes: Operations: insert, delete, substitute (each cost 1). dp[i][j] = distance between X[0..i-1] and Y[0..j-1]; first row/column = i or j (all inserts / deletes). Edit distance of empty strings = 0.

```text
# Edit distance (Levenshtein): fewest insert / delete / substitute operations turning X into Y.
# dp[i][j] = distance between the prefixes X[0..i-1] and Y[0..j-1].
# Base row/column: dp[i][0] = i (delete i chars), dp[0][j] = j (insert j chars). Fill row by row.
# Answer: dp[m][n]. Returns the number of operations.
function editDistance(X, Y):
    m = length(X);  n = length(Y)
    for i = 0 to m: dp[i][0] = i              # X prefix to empty string: i deletions
    for j = 0 to n: dp[0][j] = j              # empty string to Y prefix: j insertions
    for i = 1 to m:
        for j = 1 to n:
            cost = 0 if X[i-1] == Y[j-1] else 1       # equal chars match for free, else substitute
            dp[i][j] = min(dp[i-1][j] + 1,            # delete
                           dp[i][j-1] + 1,            # insert
                           dp[i-1][j-1] + cost)       # substitute / match
    return dp[m][n]                           # whole X to whole Y
```

### Coin change: minimum number of coins (dynamic programming) (`coin-change-dp`)

Aliases: min coins, minimum coins, coin change dp, mønt problem dp, fewest coins, mindste antal mønter, change making

Complexity: O(amount * k) time, O(amount) space (k = number of denominations)

Notes: dp[a] = fewest coins making amount a; dp[0] = 0; INF = impossible. Correct for ANY coin system (unlike greedy). To count the NUMBER OF WAYS use dp[a] += dp[a - c] with the coin loop OUTSIDE.

```text
# Minimum number of coins that sum exactly to amount (unlimited supply of each coin; any coin system).
# dp[a] = fewest coins making amount a; dp[0] = 0 (base), INF = not payable. Fill a = 1 up to amount.
# Answer: dp[amount]. Returns the coin count, or -1 if impossible.
function minCoins(coins, amount):
    dp[0] = 0                                 # zero coins pay amount 0
    dp[1..amount] = INF                       # unknown / impossible until a coin is found
    for a = 1 to amount:
        for each c in coins:                  # try c as the last coin paid
            if c <= a and dp[a - c] != INF:   # c fits and the remainder a - c is payable
                dp[a] = min(dp[a], dp[a - c] + 1)   # one more coin than the best for a - c
    if dp[amount] == INF: return -1           # no combination works
    return dp[amount]
```

### Longest increasing subsequence (LIS) (`lis`)

Aliases: longest increasing subsequence, længste voksende delsekvens, LIS, increasing subsequence, patience sorting

Complexity: DP: O(n^2) time, O(n) space; binary-search (tails) version: O(n log n)

Notes: dp[i] = length of the longest strictly increasing subsequence ENDING at i. Answer = max over i (not dp[n-1]). Empty array -> 0. For non-strict use upper_bound.

```text
# Longest strictly increasing subsequence of A (elements in order, not necessarily adjacent).
# dp[i] = length of the longest increasing subsequence ENDING at index i (base: 1, just A[i] itself).
# Fill order: i left to right, each i looks at all earlier j. Answer: max over all dp[i], returned as best.
function LIS(A):
    n = length(A)
    if n == 0: return 0                       # empty array: no subsequence
    dp[0..n-1] = 1                            # every element alone is an increasing subsequence
    best = 1                                  # best length seen so far
    for i = 1 to n - 1:
        for j = 0 to i - 1:                   # try each earlier element as predecessor
            if A[j] < A[i] and dp[j] + 1 > dp[i]:    # A[i] can extend the sequence ending at j
                dp[i] = dp[j] + 1
        best = max(best, dp[i])               # the sequence may end anywhere, not only at n-1
    return best

# O(n log n): tails[k] = smallest tail of an increasing subsequence of length k+1;
#             for x in A: binary search first tails[k] >= x, replace it (or append if none)
```

### Backtracking template (choose, explore, un-choose) (`backtracking-template`)

Aliases: backtracking, tilbagesporing, recursive search, pruning, beskæring, constraint satisfaction, choose explore unchoose, depth first search solution space, sudoku

Complexity: worst case exponential in the number of decisions (e.g. O(2^n) subsets, O(n!) permutations); pruning cuts it in practice

Notes: Build the solution one decision at a time; the moment a partial solution violates a constraint, stop and undo (prune). Always UNDO state after the recursive call. Counting vs finding one solution: return bool / counter.

```text
# Backtracking: build a solution one decision at a time (DFS over the solution space), undo dead ends.
# Input: partial = the decisions made so far. Output: true if a complete valid solution was found
# (it is then stored in partial); false if every choice from here fails.
function solve(partial):
    if isComplete(partial):                   # base case: all decisions made
        report(partial);  return true         # or collect and continue
    for each candidate c in candidates(partial):     # possible next decisions
        if isValid(partial, c):                # prune here: skip choices that already break a constraint
            apply(partial, c)                  # choose
            if solve(partial): return true     # explore
            undo(partial, c)                   # un-choose (backtrack): restore state exactly as before
    return false                              # no candidate worked: caller must try something else
```

### N-queens (backtracking) (`n-queens`)

Aliases: n queens, eight queens, 8 queens, dronningeproblemet, queens problem, n dronninger, place queens

Complexity: worst case O(n!) (far fewer nodes in practice thanks to pruning); space O(n)

Notes: One queen per row; try each column; conflicts via column and the two diagonals (r + c and r - c + n - 1). Returns the number of solutions (n = 8: 92; n = 1: 1; n = 2,3: 0).

```text
# N-queens: count the ways to put n queens on an n x n board so none attack each other.
# Input: r = next row to fill (start with 0), n = board size. Output: number of complete solutions.
# One queen per row, so only columns and diagonals can clash:
#   col[c] = column c used; diag1[r + c] = "/" diagonal used; diag2[r - c + n - 1] = "\" diagonal used.
function queens(r, n):                       # place row r
    if r == n: return 1                      # all rows filled: one valid solution
    count = 0
    for c = 0 to n - 1:                      # try every column in row r
        if not col[c] and not diag1[r + c] and not diag2[r - c + n - 1]:    # square is not attacked
            col[c] = diag1[r + c] = diag2[r - c + n - 1] = true      # choose
            count = count + queens(r + 1, n)                         # explore the next row
            col[c] = diag1[r + c] = diag2[r - c + n - 1] = false     # undo
    return count
```

### Subset sum (backtracking, non-negative numbers) (`subset-sum-backtracking`)

Aliases: subset sum, delmængde sum, subset sum problem, sum of subset, partition problem, include exclude recursion

Complexity: O(2^n) time, O(n) recursion depth; DP alternative O(n * target) pseudo-polynomial; NP-complete

Notes: Per element two choices: include or exclude. Pruning target < 0 is only valid for NON-NEGATIVE numbers. target == 0 returns true at once (empty subset), so ask for non-empty if needed.

```text
# Subset sum: is there a subset of A (non-negative numbers) whose elements add up to target?
# Input: A, i = index of the element being decided (start 0), target = sum still needed.
# Output: true / false. Each element is either included or excluded (binary decision tree).
function subsetSum(A, i, target):
    if target == 0: return true                    # exactly reached: success (empty subset counts when target starts at 0)
    if i == length(A) or target < 0: return false  # no elements left, or overshot (valid prune: numbers are non-negative)
    return subsetSum(A, i + 1, target - A[i])      # include A[i]
        or subsetSum(A, i + 1, target)             # exclude A[i]
```

### Branch and bound (notes) (`branch-and-bound`)

Aliases: branch and bound, B&B, grenbegrænsning, bounding, lower bound, upper bound, pruning optimisation, best first search tree

Complexity: worst case still exponential; quality depends on the bound

Notes: Backtracking for OPTIMISATION: keep the best complete solution found so far; abandon (prune) a partial solution if its optimistic bound (lower bound for min, upper bound for max) is no better. Good initial solution (greedy/heuristic) prunes more. Typical: TSP, knapsack, job assignment.

```text
# Branch and bound (minimisation): backtracking that prunes branches which cannot beat the best solution.
# best = cost of the best complete solution found so far (start with a heuristic one or INF).
# search extends partial (cost so far = cost); lowerBound(partial) = optimistic cost of finishing it.
best = INF                                   # e.g. cost of a greedy solution
function search(partial, cost):
    if cost + lowerBound(partial) >= best: return        # prune: even the optimistic estimate is not better
    if isComplete(partial):
        best = cost;  bestSolution = copy(partial);  return    # new best (it passed the bound test)
    for each choice c (cheapest bound first):            # branch; promising choices first prune more later
        search(partial + c, cost + cost(c))
```

### Approximation / heuristic: nearest-neighbour TSP (`approx-tsp-nearest-neighbour`)

Aliases: nearest neighbour, nearest neighbor, TSP, travelling salesman, traveling salesman problem, den handelsrejsendes problem, approximation algorithm, approksimation, heuristic, heuristik, approximate solution

Complexity: O(n^2) time; tour up to O(log n) times optimal (no constant bound); MST-doubling gives 2-approximation for METRIC TSP; exact TSP is NP-hard (O(n!) or O(2^n n^2) DP)

Notes: Exam rule: an approximate answer is better than no algorithm. For optimisation problems say: 'this is a heuristic, not optimal, because ...'. Improve with 2-opt. Nearest neighbour = greedy.

```text
# Nearest-neighbour TSP heuristic: from the current city always go to the closest unvisited city.
# Input: dist = n x n distance matrix, n cities, start city. Output: (tour, total length), not optimal.
# Data flow: tour grows one city per round; cur = last city of the tour; visited marks used cities.
function nearestNeighbourTour(dist, n, start):
    visited[0..n-1] = false                   # no city visited yet
    tour = [start];  visited[start] = true;  cur = start;  total = 0
    for k = 1 to n - 1:                       # n - 1 more cities to visit
        next = unvisited city with minimum dist[cur][next]    # greedy choice: closest unvisited
        visited[next] = true
        tour.append(next);  total = total + dist[cur][next]   # travel there
        cur = next                            # continue from the new city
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
# KMP prefix (failure) function, exam convention with -1.
# Input: pattern P of length m. Output: pi[0..m]; pi[i] = length of the longest proper prefix of
# P[0..i-1] that is also a suffix of it (a "border"); pi[0] = -1 marks "nothing to fall back to".
# Data flow: pi[i] is built from pi[i-1] by trying to extend the previous border, else shorten it.
function computePrefix(P):               # m = length(P), pi[0..m]
    pi[0] = -1                           # base: empty prefix has no border; -1 stops the while loop
    for i = 1 to m:                      # compute the border of P[0..i-1]
        k = pi[i - 1]                    # border length of the previous prefix: candidate to extend
        while k != -1 and P[k] != P[i - 1]:     # next char of the border differs from the new char
            k = pi[k]                    # fall back
        pi[i] = k + 1                    # border extended by the matching char (k = -1 gives 0)
    return pi
```

### KMP string search (`kmp-search`)

Aliases: KMP search, knuth morris pratt search, pattern matching, string matching, strengsøgning, mønstergenkendelse, substring search, find pattern in text, find alle forekomster

Complexity: O(n + m) time (preprocessing O(m) + scan O(n)), O(m) extra space; naive worst O(n * m)

Notes: Text pointer s NEVER moves back; on mismatch the pattern pointer k falls back via pi. After a full match (k == m) fall back too, so overlapping matches are found. Returns 0-based start indices. Empty pattern: handle separately. needs: kmp-prefix. Exam 2024: show k/s steps in a table.

```text
# KMP search: find all occurrences of pattern P in text T in O(n + m).
# Input: text T (length n), pattern P (length m). Output: list of 0-based start positions of matches.
# Data flow: s scans T left to right and never goes back; k = number of pattern chars currently matched.
# On a mismatch k falls back via pi instead of restarting the comparison.
function KMP(T, P):                      # n = length(T), m = length(P)
    pi = computePrefix(P)                # failure table of the pattern (see kmp-prefix)
    matches = empty list
    k = 0                                # chars of P matched
    for s = 0 to n - 1:                  # s = index of the current text char
        while k != -1 and (k == m or P[k] != T[s]):    # full match already, or mismatch
            k = pi[k]                    # shorten the match (k == m: allows overlapping matches)
        k = k + 1                        # T[s] matches P[k] now (or k restarted from -1 to 0)
        if k == m:                       # whole pattern matched
            matches.append(s - m + 1)    # match ends at s
    return matches
```

### Naive (brute force) string search (`naive-string-search`)

Aliases: naive string matching, brute force string search, naiv strengsøgning, simple pattern matching, sliding window pattern, naiive search

Complexity: worst O((n - m + 1) * m) = O(n m) (e.g. T = aaaa...a, P = aaab); best O(n) / O(m) if first char mismatches or match at front; space O(1)

Notes: Slide the pattern over the text one step at a time, compare left to right. On random text it is nearly linear; KMP/Rabin-Karp guarantee O(n + m) / expected O(n + m).

```text
# Naive string search: try every alignment of the pattern against the text.
# Input: text T (length n), pattern P (length m). Output: reports every start index i where P occurs.
# Data flow: i = alignment (start in T); j = number of pattern chars matched at this alignment.
function naiveSearch(T, P):
    for i = 0 to n - m:                      # last alignment where P still fits inside T
        j = 0                                # nothing matched yet at this alignment
        while j < m and T[i + j] == P[j]:    # compare left to right, stop at first mismatch
            j = j + 1
        if j == m: report match at i         # all m chars matched
```

### Rabin-Karp (rolling hash string search) (`rabin-karp`)

Aliases: rabin karp, rolling hash, rullende hash, hash string search, karp rabin, polynomial hash, multiple pattern search

Complexity: expected O(n + m); worst O(n * m) (many hash collisions / spurious hits); space O(1)

Notes: Compare hash of the pattern with the hash of each text window; on equal hashes VERIFY character by character (collisions). Rolling update: drop leading char, shift, add new char, all mod Q. Good for many patterns of equal length (2-D matching, plagiarism).

```text
# Rabin-Karp: compare a hash of the pattern with the hash of each text window, verify on equal hashes.
# Input: text T (length n), pattern P (length m), base B, prime modulus Q. Output: reports match positions.
# Data flow: t = hash of the window T[i..i+m-1]; moving the window one step updates t in O(1) (rolling).
function RabinKarp(T, P):                # base B, prime modulus Q
    h = B^(m-1) mod Q                    # weight of the leading char, needed to remove it from the hash
    p = hash(P);  t = hash(T[0..m-1])    # hash(S) = (S[0]*B^(m-1) + ... + S[m-1]) mod Q
    for i = 0 to n - m:                  # i = start of the current window
        if p == t and T[i..i+m-1] == P:  # verify!
            report match at i            # equal hashes may be a collision, so compare the characters
        if i < n - m:                    # a next window exists
            t = ((t - T[i] * h) * B + T[i + m]) mod Q      # keep t non-negative
            # remove leading char T[i], shift by B, append T[i+m]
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
# Dynamic array push_back: append x; when the array is full, double its capacity first.
# Input: value x. Side effect: arr / size / capacity updated. One push is O(n) worst case but O(1) amortised.
function push_back(x):
    if size == capacity:                          # array full: resize needed (rare)
        newArr = new array of 2 * capacity       # O(size) copy
        copy all elements to newArr              # costs size steps; paid for by earlier cheap pushes
        arr = newArr;  capacity = 2 * capacity   # doubling makes the next resize twice as far away
    arr[size] = x                                # normal push: O(1) write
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

### Big-O cheat sheet (massive table: growth ranking, code shapes, data structures, sorting, graphs, trees, DP) (`big-o-cheat-sheet`)

Aliases: big o cheat sheet, big-o cheatsheet, big o table, big o oversigt, complexity table, complexity cheat sheet, cheat sheet, cheatsheet, time complexity table, tidskompleksitet, tidskompleksitet tabel, kompleksitet oversigt, o notation, o-notation, ordo, algorithm complexities, runtime table, oversigt over algoritmer

Notes: Find your code's SHAPE in section 2, then compare with the tables. Trap: visiting ALL nodes is O(n); one root-to-leaf path is O(h).

```text
# --- 0  HOW TO USE ---
# Step 1: find what the code COUNTS (loop iterations, recursive calls, nodes visited, comparisons). Step 2: how many times?
# Step 3: match the shape in section 2, compare with the neighbours in the tables, then state best / average / worst + space.
# Always write: the Big-O, WHAT you counted, HOW MANY times, WHY. A bare "O(n)" without reasoning loses points.
#
# --- 1  GROWTH RANKING  (slowest growth first; each is strictly smaller than the next as n grows) ---
# O(1) < O(log n) < O(sqrt n) < O(n) < O(n log n) < O(n^2) < O(n^3) < O(2^n) < O(n!) < O(n^n)
# Log base does not matter: O(log2 n) = O(log10 n) = O(ln n). Drop constants and lower terms: 3n^2 + 5n + 7 = O(n^2).
# Note: (log n)/n is NOT an algorithm cost class (it tends to 0). If you computed that, you probably mean O(n) or O(log n).
#
#   n          | log2 n | n log2 n    | n^2        | n^3         | 2^n
#   -----------+--------+-------------+------------+-------------+--------------------
#   10         | 3.3    | 33          | 100        | 1,000       | 1,024
#   100        | 6.6    | 664         | 10,000     | 10^6        | 1.3 * 10^30
#   1,000      | 10     | 10,000      | 10^6       | 10^9        | unimaginable
#   1,000,000  | 20     | 2 * 10^7    | 10^12      | 10^18       | -
# Rough rule: ~10^8 simple operations per second. n = 10^5 needs <= n log n; n = 10^4 allows n^2; n <= 25 allows 2^n.
#
# --- 2  RECOGNISE THE CODE SHAPE -> BIG-O  (this is the key table) ---
#   code shape                                                          | time          | why
#   --------------------------------------------------------------------+---------------+--------------------------------------
#   single statement, arithmetic, array index, push/pop on stack        | O(1)          | constant work
#   for i in 0..n-1  { O(1) }                                           | O(n)          | n iterations
#   for i in 0..n-1 then for j in 0..n-1 (two loops one after another)  | O(n)          | n + n = 2n, constants dropped
#   for i in 0..n-1 { for j in 0..n-1 { O(1) } }                        | O(n^2)        | n * n
#   for i in 0..n-1 { for j in i..n-1 }   (triangular)                  | O(n^2)        | n + (n-1) + ... + 1 = n(n+1)/2
#   for i { for j in 0..i-1 }                                           | O(n^2)        | 0 + 1 + ... + (n-1) = n(n-1)/2
#   three nested loops over n                                           | O(n^3)        | n * n * n
#   while k > 1 { k = k / 2 }   or   for (i = 1; i < n; i = i * 2)      | O(log n)      | halving/doubling: log2 n steps
#   for i in 0..n-1 { for (j = 1; j < n; j = j * 2) }                   | O(n log n)    | n * log n
#   for (i = 1; i < n; i = i * 2) { for j in 0..i-1 }                   | O(n)          | 1 + 2 + 4 + ... + n = 2n - 1
#   for i in 0..n-1 { for j in 0..i step doubling } (j *= 2)            | O(n log n)    | n * log n (inner is log i <= log n)
#   for i in 0..n-1 { call O(n) function }  (e.g. getNodeAt(i) inside) | O(n^2)        | n * O(n)  <- hidden cost in helper
#   for i in 0..n-1 { list.insert/erase(middle) }                       | O(n^2)        | n * O(n) shifting
#   for i in 0..n-1 { s = s + "x" }  (string concat copies)             | O(n^2)        | copy grows each time
#   loop that stops early (found / break)                               | best O(1)     | best case differs from worst: SAY BOTH
#   recursion  T(n) = T(n-1) + O(1)     (factorial, list length, sum)   | O(n)          | n calls, constant work each
#   recursion  T(n) = T(n-1) + O(n)     (selection-sort style)          | O(n^2)        | n + (n-1) + ... = n^2 / 2
#   recursion  T(n) = T(n/2) + O(1)     (binary search)                 | O(log n)      | log n levels, constant per level
#   recursion  T(n) = T(n/2) + O(n)                                     | O(n)          | n + n/2 + n/4 + ... = 2n
#   recursion  T(n) = 2T(n/2) + O(1)    (visit all nodes of a tree)     | O(n)          | n leaves, tree with ~2n calls
#   recursion  T(n) = 2T(n/2) + O(n)    (merge sort, quicksort best)    | O(n log n)    | log n levels * n work per level
#   recursion  T(n) = 2T(n-1) + O(1)    (hanoi, subsets)                | O(2^n)        | calls double every level
#   recursion  T(n) = T(n-1) + T(n-2)   (naive Fibonacci)               | O(2^n)  (tight Theta(phi^n), phi = 1.618) | exponential
#   same Fibonacci with memoisation / bottom-up table                   | O(n)          | each value computed once
#   recursion  T(n) = T(n-1) + T(0) + O(n)  (quicksort, worst pivot)    | O(n^2)        | unbalanced partitions
#   recursion  T(n) = T(n/2) + T(n/2) + O(1) on a TREE with n nodes     | O(n)          | every node visited exactly once
#   Master theorem  T(n) = a T(n/b) + O(n^d):  d > log_b a -> O(n^d);  d = log_b a -> O(n^d log n);  d < log_b a -> O(n^(log_b a))
#
# --- 3  TREE CODE  (the common trap: ALL nodes versus ONE path) ---
#   what the code does                                                    | time            | space (stack)   | note
#   ----------------------------------------------------------------------+-----------------+-----------------+----------------------------
#   height(node) = 1 + max(height(left), height(right)), computed freshly | Theta(n)        | O(h)            | visits EVERY node once -> O(n), not O(log n)!
#   size / count nodes / sum of keys / count leaves / print all (any order) | Theta(n)      | O(h)            | every node exactly once
#   pre / in / post-order traversal (recursive or with stack)             | Theta(n)        | O(h)            | n nodes, constant work each
#   level-order traversal (queue)                                         | Theta(n)        | O(width) <= O(n)| queue holds one level
#   read a height / size FIELD stored in the node (AVL keeps it updated)  | O(1)            | O(1)            | no traversal needed
#   BST search / insert / min / max / successor / predecessor             | O(h)            | O(1) iterative  | follows ONE root-to-leaf path
#   BST delete (find node, then successor)                                | O(h)            | O(h) recursive  | one path down, plus one path to the successor
#   h of a BST: random keys / perfectly balanced                          | O(log n)        |                 | balanced: h = log2(n+1) - 1
#   h of a BST: sorted insertion order (every node has one child)         | n - 1 = O(n)    |                 | degenerate = linked list
#   AVL search / insert / delete                                          | O(log n) worst  | O(log n)        | height <= 1.44 log2(n + 2); rotations are O(1)
#   is-BST check: pass (min, max) bounds down the recursion               | Theta(n)        | O(h)            | correct and linear
#   is-BST check: for every node compute max(left) / min(right) afresh    | O(n^2) worst    | O(h)            | repeated subtree scans
#   build BST by inserting n random keys one by one                       | O(n log n) avg  |                 | worst O(n^2) for sorted input
#   build balanced BST from a SORTED array (middle = root, recurse)       | Theta(n)        | O(log n)        | each element placed once
#   lowest common ancestor in a BST                                       | O(h)            | O(1)            | walk down one path
#   number of nodes of a perfect binary tree of height h                  | 2^(h+1) - 1     |                 | so h = log2(n+1) - 1
#   RULE: whole tree visited -> Theta(n).  One path down -> O(h) = O(log n) if balanced, O(n) if degenerate.  Stored field -> O(1).
#
# --- 4  DATA STRUCTURE OPERATIONS  (n = number of elements) ---
#   structure                 | access [i] | search     | insert                     | delete                     | notes
#   --------------------------+------------+------------+----------------------------+----------------------------+--------------------------------
#   array (fixed)             | O(1)       | O(n)       | O(n) shift                 | O(n) shift                 | contiguous, cache friendly
#   dynamic array (vector)    | O(1)       | O(n)       | end: O(1) amortised, worst O(n); front/middle O(n) | end O(1); middle O(n) | doubling -> amortised O(1)
#   sorted array              | O(1)       | O(log n) binary search | O(n) (shift)   | O(n) (shift)               | min/max O(1)
#   singly linked list (head) | O(n)       | O(n)       | front O(1); back O(n); after known node O(1) | front O(1); given node O(n) (needs predecessor) | find last = O(n)
#   singly linked + tail ptr  | O(n)       | O(n)       | front O(1); back O(1)      | front O(1); back O(n)      | pop back needs predecessor -> O(n)
#   doubly linked + head/tail | O(n)       | O(n)       | front O(1); back O(1)      | any given node O(1); front/back O(1) | find last = O(1) with tail
#   stack (array or list)     | -          | O(n)       | push O(1)                  | pop O(1)                   | peek O(1)
#   queue (circular / list)   | -          | O(n)       | enqueue O(1)               | dequeue O(1)               | array queue needs wrap-around
#   deque                     | O(1) (array-based) | O(n) | both ends O(1)           | both ends O(1)             |
#   hash table (chaining)     | -          | avg O(1), worst O(n) | avg O(1), worst O(n) | avg O(1), worst O(n)  | load factor alpha = n/m; rehash O(n), amortised O(1)
#   hash table (open addr.)   | -          | avg O(1), worst O(n) | same            | same (tombstones)          | needs alpha < 1; clustering
#   BST (not balanced)        | -          | avg O(log n), worst O(n) | same           | same                       | sorted input = degenerate
#   AVL / red-black tree      | -          | O(log n)   | O(log n)                   | O(log n)                   | std::set, std::map are balanced trees
#   binary heap (array)       | -          | O(n)       | O(log n)                   | extract-min O(log n)       | peek O(1); build-heap O(n); decrease-key O(log n)
#   unsorted array as PQ      | -          | O(n)       | O(1)                       | extract-min O(n)           |
#   sorted array as PQ        | -          | O(log n)   | O(n)                       | extract-min O(1) / O(n)    |
#   C++ STL                   | vector[i] O(1); deque[i] O(1); list O(n) | std::find O(n); binary_search O(log n); set/map find O(log n); unordered_* avg O(1)
#                             | vector push_back amortised O(1), insert/erase middle O(n); list insert/erase at iterator O(1); priority_queue push/pop O(log n), top O(1)
#   sets / dictionaries       | set via BST O(log n); via hash avg O(1); union / intersection of sizes n, m: O(n + m) merged sorted or hashed
#
# --- 5  SORTING  (comparison sorts cannot beat Omega(n log n) in the worst case) ---
#   algorithm        | best          | average       | worst         | extra space   | stable | notes
#   -----------------+---------------+---------------+---------------+---------------+--------+---------------------------------------
#   bubble sort      | O(n) (early exit) | O(n^2)    | O(n^2)        | O(1)          | yes    | swaps adjacent; n(n-1)/2 comparisons
#   cocktail shaker  | O(n)          | O(n^2)        | O(n^2)        | O(1)          | yes    | bubble sort in both directions
#   selection sort   | O(n^2)        | O(n^2)        | O(n^2)        | O(1)          | no (swap version) | only n-1 swaps
#   insertion sort   | O(n) sorted   | O(n^2)        | O(n^2) reversed | O(1)        | yes    | great for small / almost sorted input
#   shell sort       | ~O(n log n)   | depends on gaps | O(n^2) simple gaps | O(1)     | no     |
#   merge sort       | O(n log n)    | O(n log n)    | O(n log n)    | O(n)          | yes    | merge step O(n); arrays need a buffer
#   quicksort        | O(n log n)    | O(n log n)    | O(n^2)        | O(log n) avg stack (O(n) worst) | no | bad pivot on sorted input; random / median-of-3
#   heapsort         | O(n log n)    | O(n log n)    | O(n log n)    | O(1)          | no     | build-heap O(n) + n extractions O(log n)
#   counting sort    | O(n + k)      | O(n + k)      | O(n + k)      | O(n + k)      | yes    | integer keys 0..k-1; not comparison based
#   radix sort       | O(d (n + k))  | O(d (n + k))  | O(d (n + k))  | O(n + k)      | yes    | d digits, base k; needs a stable inner sort
#   bucket sort      | O(n + k)      | O(n + k) uniform | O(n^2)     | O(n + k)      | yes    | needs evenly distributed input
#   std::sort        | O(n log n)    | O(n log n)    | O(n log n) (introsort) | O(log n) | no | std::stable_sort O(n log n), needs memory
#   merge two sorted lists / arrays of size n, m: O(n + m).  Check if sorted: O(n).  Reverse an array: O(n).
#
# --- 6  SEARCHING ---
#   linear search                     | best O(1), avg O(n), worst O(n)      | any list, no ordering needed
#   binary search (sorted ARRAY)      | O(log n), best O(1)                  | needs random access: on a linked list it is O(n)
#   interpolation search              | avg O(log log n) uniform, worst O(n) | sorted, evenly spread values
#   hash lookup                       | avg O(1), worst O(n)                 |
#   BST / AVL lookup                  | avg O(log n) / worst O(n) / O(log n) |
#   string search naive               | O(n m), best O(n)                    | n text length, m pattern length
#   KMP                               | O(n + m): prefix table O(m), scan O(n) | never moves back in the text
#   Rabin-Karp                        | expected O(n + m), worst O(n m)      | rolling hash; many collisions = worst
#
# --- 7  GRAPHS  (V vertices, E edges; undirected max E = V(V-1)/2, directed max E = V(V-1), so E = O(V^2) and log E = O(log V)) ---
#   representation / algorithm                 | time                               | space        | requires / notes
#   -------------------------------------------+------------------------------------+--------------+---------------------------------------
#   adjacency list                             | edge test O(deg(v)); neighbours O(deg(v)) | O(V + E) | best for SPARSE graphs
#   adjacency matrix                           | edge test O(1); neighbours O(V)    | O(V^2)       | best for DENSE graphs
#   edge list                                  | edge test O(E)                     | O(E)         | simple, used by Kruskal
#   BFS  /  DFS (list)                         | O(V + E)                           | O(V)         | BFS finds fewest edges in unweighted graph
#   BFS  /  DFS (matrix)                       | O(V^2)                             | O(V)         | every row scanned
#   connected components / cycle detection / bipartite | O(V + E)                   | O(V)         |
#   topological sort (DFS or Kahn)             | O(V + E)                           | O(V)         | DAG only
#   Dijkstra, binary heap + adjacency list     | O((V + E) log V)                   | O(V)         | NON-NEGATIVE weights only
#   Dijkstra, array / simple scan              | O(V^2)                             | O(V)         | better than heap when dense
#   Dijkstra, Fibonacci heap                   | O(E + V log V)                     | O(V)         | theory
#   Bellman-Ford                               | O(V E)                             | O(V)         | negative weights ok; detects negative cycles
#   Floyd-Warshall (all pairs)                 | O(V^3)                             | O(V^2)       | negative weights ok, no negative cycles
#   A*                                         | worst case like Dijkstra, depends on heuristic | O(V) | admissible (consistent) heuristic -> optimal
#   Prim, binary heap + list                   | O(E log V)                         | O(V)         | connected graph; MST, not shortest paths
#   Prim, array / matrix                       | O(V^2)                             | O(V)         | dense graphs
#   Kruskal                                    | O(E log E) = O(E log V)            | O(V + E)     | sorting dominates; union-find nearly O(1)
#   union-find (path compression + by rank)    | amortised O(alpha(n)) per op, practically constant | O(n) |
#   grid with R x C cells as graph             | V = R C, E <= 4 R C -> BFS O(R C); Dijkstra O(R C log(R C)) | | sparse: constant degree
#
# --- 8  ALGORITHM DESIGN PROBLEMS (typical exam ones) ---
#   problem                                  | time                                   | note
#   -----------------------------------------+----------------------------------------+---------------------------------------
#   max subarray: brute force / D&C / Kadane | O(n^2) / O(n log n) / O(n)             |
#   power x^n: loop / repeated squaring      | O(n) / O(log n)                        |
#   gcd (Euclid)                             | O(log min(a, b))                       |
#   Fibonacci: naive / memo / bottom-up      | O(2^n) / O(n) / O(n) (O(1) space)      |
#   count inversions (merge-sort based)      | O(n log n)                             | brute force O(n^2)
#   quickselect (k-th smallest)              | avg O(n), worst O(n^2)                 | median of medians: worst O(n)
#   top-k with a heap of size k              | O(n log k)                             |
#   closest pair of points (D&C)             | O(n log n)                             | brute force O(n^2)
#   activity selection (greedy)              | O(n log n) (sorting)                   | O(n) if already sorted
#   Huffman coding                           | O(n log n)                             |
#   fractional knapsack (greedy)             | O(n log n)                             |
#   0/1 knapsack (DP, capacity W)            | O(n W) time and space (pseudo-polynomial) | brute force O(2^n)
#   LCS of lengths n, m                      | O(n m)                                 | space O(n m), O(min) with rolling row
#   edit distance                            | O(n m)                                 |
#   longest increasing subsequence           | O(n^2) DP / O(n log n) with binary search |
#   coin change (min coins) amount A, k coins | O(k A)                                |
#   matrix chain multiplication              | O(n^3)                                 |
#   generate all subsets / all permutations  | O(2^n * n) / O(n! * n)                 | output size alone is that big
#   n-queens, sudoku (backtracking)          | exponential (pruning helps in practice) | state worst case honestly
#   Tower of Hanoi                           | O(2^n) moves                           | 2^n - 1 moves exactly
#   travelling salesman: brute force / DP (Held-Karp) | O(n!) / O(n^2 2^n)            | NP-hard; heuristics give approximations
#
# --- 9  EXAM EXAMPLES  (answers worked out) ---
#   getNodeAt(index) / deleteNodeAt(index) in a singly linked list     | O(n) each (walk from head)
#   removeAll_A: loop index with getNodeAt + deleteNodeAt each iteration | O(n^2): n iterations * O(n) per call
#   removeAll_B: one pass with current / current.next pointers         | O(n): each node visited once
#   find last element: singly linked (head only) vs doubly linked with tail | O(n) vs O(1)
#   BST of 7 keys built from [42, 15, 68, 8, 30, 20, 25]               | height 4 edges (42 > 15 > 30 > 20 > 25); worst case n - 1
#
# --- 10  TRAPS ---
# [ ] "visits every node" = O(n). "walks one path" = O(h). Do not answer O(log n) just because the data is a tree.
# [ ] O(log n) needs repeated HALVING (or one path in a BALANCED tree); say what is halved.
# [ ] A helper call inside a loop multiplies: loop n times * O(n) helper = O(n^2). Look inside every call.
# [ ] Dependent inner loop is still O(n^2): n(n+1)/2 has leading term n^2 / 2.
# [ ] Amortised O(1) (dynamic array push_back) is not worst case O(1). Say which you mean.
# [ ] Best / average / worst can differ (insertion sort, quicksort, hash tables, BST). Name the case you analyse.
# [ ] Graph algorithms: give the answer in V AND E, and say list vs matrix. Sparse: E = O(V). Dense: E close to V^2.
# [ ] Numbers as input (knapsack W, factorial argument): n W is pseudo-polynomial, not polynomial in the input size.
# [ ] Recursion uses stack space O(depth): O(h) for trees, O(n) for a degenerate tree or list recursion.
# [ ] Strings: concatenation and substring copy cost O(length). Vector insert / erase in the middle cost O(n).
# [ ] Drop constants and lower-order terms only AFTER you have counted exactly; show the sum (e.g. n(n+1)/2).
# [ ] O is an upper bound, Omega a lower bound, Theta tight: if best = worst say Theta (e.g. visiting all nodes is Theta(n)).
```

## checklist

### Checklist: Complexity answer (`check-complexity-answer`)

Aliases: checklist complexity, tjekliste kompleksitet, check complexity, kompleksitetsanalyse tjek, running time answer, tidskompleksitet

Notes: Use after any 'what is the complexity' question. Examiners want the number AND the justification.

```text
# --- Define before counting ---
# [ ] name the input size: n = number of elements / |V| and |E| / string length n and pattern length m
# [ ] say what is counted: comparisons, assignments, node visits, recursive calls (the dominant operation)
# [ ] state the cost model: each basic operation (compare, assign, array access) is O(1)
# --- Cases ---
# [ ] give best case, average case AND worst case separately if they differ
# [ ] say WHICH input triggers best and worst (e.g. already sorted, reverse sorted, all equal, key missing)
# [ ] if only worst case is asked, still say "worst case" explicitly in the answer
# --- Analysis steps ---
# [ ] single loop: iterations x cost per iteration; write the exact count first (e.g. n-1), then simplify
# [ ] nested loops: multiply when independent; sum when inner bound depends on outer (1+2+...+n = n(n+1)/2)
# [ ] loop where the variable is halved/doubled each round: log2(n) iterations, not n
# [ ] sequential blocks: add the costs, keep the dominant term (O(n) + O(n^2) = O(n^2))
# [ ] recursion: write the recurrence T(n) = ..., then solve it (master theorem / recursion tree / unrolling)
# [ ] cost of called library/helper functions counts too (e.g. vector insert at front O(n), string copy O(n))
# --- Simplify ---
# [ ] drop constants and lower-order terms: 3n^2 + 5n + 7 = O(n^2); show the exact expression first
# [ ] logarithm base does not matter in O(), differs only by a constant factor
# [ ] use Theta when the bound is tight, O only as an upper bound; do not say O(n^2) if you know it is Theta(n)
# [ ] a proper upper bound is not automatically tight: say whether your bound is tight
# --- Space ---
# [ ] state extra space separately from the input: O(1) in place, O(n) for a copy, O(depth) for recursion stack
# [ ] recursion: stack depth counts as space (e.g. quicksort O(log n) best, O(n) worst; DFS O(|V|))
# --- Special ---
# [ ] amortised cost? say it is an average over a sequence of operations, not over random inputs
# [ ] parameters: with two inputs give both (O(|V|+|E|), O(n*m)), not a single n
# [ ] final sentence: "Worst case time is Theta(...), extra space is O(...)" plus the one-line reason
```

### Checklist: Pseudocode answer (`check-pseudocode-answer`)

Aliases: checklist pseudocode, tjekliste pseudokode, check pseudocode, check algorithm answer, pseudokode tjek, algoritme tjek

Notes: Use after writing an algorithm in pseudocode or C++. Strict graders only give points for what is written.

```text
# --- Specification ---
# [ ] one-line goal: what the function computes, what it returns, whether it modifies the input in place
# [ ] signature with parameter types/meaning (A = array of n ints, lo/hi inclusive or exclusive? state which)
# [ ] preconditions stated (sorted input? non-negative weights? connected graph? n >= 1?)
# [ ] data structure used and why (array, list, stack, queue, hash table, priority queue) incl. its operation costs
# --- Code ---
# [ ] base case(s) written explicitly (empty, one element, null, lo >= hi, target found / not found)
# [ ] every variable initialised before use; counters and indices start at the right value (0 or 1)
# [ ] loop bounds checked: off-by-one at both ends (< n vs <= n, n-1 as last index)
# [ ] return value on EVERY path, including not found (-1, null, false, infinity) and empty input
# [ ] helper functions used are either written out or named with their purpose and cost
# [ ] comments on non-obvious lines; names meaningful (visited, parent, dist, not x1, x2)
# --- Reasoning ---
# [ ] loop invariant: what is true at the start of each iteration (one sentence)
# [ ] termination: what shrinks / increases every step, so the loop or recursion ends
# [ ] edge cases: empty input, one element, duplicates, all equal, negative values, disconnected graph
# [ ] complexity: time best/avg/worst and extra space, with a one-line reason
# --- Show it works ---
# [ ] run a small example by hand (trace table of variables per step) - cheap and often asked for
# [ ] state if the algorithm is stable / in place / exact or approximate (when relevant)
# [ ] if asked for C++: includes, std:: types, passing by reference where it must modify, no undefined access
```

### Checklist: Drawing answer (`check-drawing-answer`)

Aliases: checklist drawing, tjekliste tegning, check drawing, check diagram, tegning tjek, diagram tjek, illustration

Notes: Use after drawing a tree, list, hash table, heap, graph or an algorithm trace. The final picture alone is often not enough.

```text
# --- Content ---
# [ ] every node/cell drawn with its key/value; every edge/pointer drawn with direction (arrowheads)
# [ ] weights written on weighted edges; indices written under array cells (0..n-1)
# [ ] mark special positions: root, head, tail, null, top of stack, front/back of queue, current node
# [ ] state the ordering convention: smaller keys left (BST), min-heap vs max-heap, ascending/descending
# [ ] hash table: show index, hash function (e.g. key mod m), table size m and how collisions are handled
# [ ] AVL/balance questions: write the balance factor (height left - height right) or the heights at the nodes
# [ ] heap: draw BOTH the tree and the array form if the question allows; array index i -> children 2i+1, 2i+2
# --- Process ---
# [ ] show the order of operations (1., 2., 3. or numbered figures), one picture per insertion/deletion/step
# [ ] show intermediate steps, not only the final result (each rotation, each swap, each relaxation)
# [ ] name each rotation (left, right, left-right, right-left) and the node it happens at
# [ ] algorithms on graphs: show the table (dist, parent, visited, queue/stack contents) after every step
# [ ] cross out removed elements instead of silently erasing them; keep earlier states visible
# --- Final check ---
# [ ] last picture is clearly marked "final result"; count the nodes: same number as inserted minus deleted
# [ ] structural property re-verified (BST order, heap property, balance factor in -1..1, no duplicate keys)
# [ ] tie-breaking rule stated when several choices are valid (alphabetical order, smallest index first)
# [ ] add 1-2 sentences of text next to the drawing explaining what happened and why
```

### Checklist: Modify / optimise an algorithm (`check-algorithm-modification`)

Aliases: checklist modify algorithm, tjekliste modificer algoritme, check modification, check optimisation, optimize algorithm, forbedre algoritme, ændre algoritme

Notes: For questions like 'how would you change the algorithm so that ...' or 'can you optimise it?'. Idea first, then code, then proof.

```text
# --- Idea ---
# [ ] state the idea in 1-2 sentences BEFORE any code (what extra information is kept or what is skipped)
# [ ] say what the unmodified algorithm does and which part is the problem (redundant work, wrong case)
# --- Change ---
# [ ] point to the exact lines that change (rewrite only those, or the whole function if short)
# [ ] new variables/data structures: what they store, initial value, when updated
# [ ] show the modified pseudocode complete enough to be run by hand
# --- Argument ---
# [ ] why it is still correct: invariant still holds, or why skipped work was unnecessary
# [ ] complexity BEFORE and AFTER (time and space), and say explicitly if the big-O class does NOT change
# [ ] best / worst case after the change (e.g. early exit makes best case O(n) but worst case stays O(n^2))
# [ ] extra cost of the change itself (bookkeeping, extra memory) mentioned
# --- Edge cases ---
# [ ] empty input, one element, duplicates, ties, negative values, already-optimal input
# [ ] what happens when NO solution exists: return value (null, -1, false, empty list) or detection of the failure
# [ ] what happens if there are several solutions: all, first found, or best? state which
# [ ] optimisation problems: an approximate answer is better than none - say how good it is, if you can
# --- Example ---
# [ ] run the modified version on the exam's example input and compare with the original steps
```

### Checklist: Compare data structures (`check-compare-structures`)

Aliases: checklist compare structures, tjekliste sammenlign datastrukturer, check compare, compare data structures, sammenlign, which data structure, hvilken datastruktur

Notes: For 'which structure would you choose / what are the trade-offs'. A table of operation costs wins points.

```text
# --- Table ---
# [ ] list the operations that matter for the task: insert, delete, search/find, min/max, iterate, access by index
# [ ] give the cost of each operation for each structure, as best/average/worst when they differ
# [ ] state the memory use: O(n) elements + overhead (pointers per node, unused capacity, load factor)
# [ ] state which operations are amortised (dynamic array push_back) vs worst case (hash table with rehash)
# --- Properties ---
# [ ] ordering: is the data kept sorted, can you get in-order traversal or range queries? (hash table cannot)
# [ ] duplicates allowed? keys unique? stable order of insertion kept?
# [ ] cache/locality: arrays are contiguous, linked structures are pointer-chasing (constant factor, not big-O)
# [ ] guarantees: worst case guaranteed (balanced tree, heap) vs only expected (hash table, quicksort)
# --- Decision ---
# [ ] state the workload assumption: many reads vs many writes, sorted or random input, n small or huge
# [ ] say when each option wins ("hash table when only find/insert by exact key; BST when order matters")
# [ ] give a recommendation for the given scenario with a one-sentence reason, not just a list of facts
# [ ] mention implementation effort/risk if relevant (balancing code, collision handling, resizing)
# [ ] name the ADT you need first (set, map, priority queue, list), then the structure implementing it
```

### Checklist: Explain an algorithm (`check-explain-algorithm`)

Aliases: checklist explain algorithm, tjekliste forklar algoritme, check explain, explain algorithm, forklar algoritme, describe algorithm, beskriv algoritme

Notes: For 'explain how X works / what does this code do'. Write the idea in words, then steps, then a trace, then complexity.

```text
# --- What and why ---
# [ ] name the algorithm/technique (greedy, divide and conquer, DP, BFS, ...) and the problem it solves
# [ ] input and output in one sentence (what goes in, what comes out, in place or new structure?)
# [ ] assumptions/preconditions (sorted, non-negative weights, connected, distinct keys)
# --- How ---
# [ ] the core idea in plain words, 2-3 sentences, no code
# [ ] the steps in order (numbered), including initialisation and the stop condition
# [ ] the invariant that the loop/recursion maintains
# [ ] which data structure is used inside and why (queue for BFS, stack for DFS, priority queue for Dijkstra/Prim)
# --- Evidence ---
# [ ] a small worked example with intermediate states (table or numbered list)
# [ ] why it is correct, one or two sentences (invariant, exchange argument, induction)
# [ ] time complexity best/avg/worst and space, with the reason
# --- Limits ---
# [ ] when NOT to use it (negative weights, huge n, needs stability, memory limit) and a better alternative
# [ ] special behaviour: stable? in place? exact or heuristic? deterministic?
# [ ] if asked "what does this code do": also say what it returns for an example input and for the edge case
```

### Checklist: ADT vs implementation (`check-adt-vs-implementation`)

Aliases: checklist adt, tjekliste adt, check adt, abstract data type, abstrakt datatype, adt vs implementation, interface vs implementation

Notes: An ADT says WHAT operations do; the implementation decides HOW and at what cost. Keep them apart in the answer.

```text
# --- ADT (what) ---
# [ ] name the ADT: list, stack (LIFO), queue (FIFO), deque, set, map/dictionary, priority queue
# [ ] list its operations with meaning: e.g. stack push, pop, top/peek, empty; queue enqueue, dequeue, front
# [ ] state the behaviour contract: order rules, duplicates, what happens on empty (error, null, exception)
# [ ] an ADT has no complexity of its own - say that costs depend on the implementation
# --- Implementation (how) ---
# [ ] name the concrete structure: array, dynamic array, singly/doubly linked list, circular buffer, BST, heap, hash table
# [ ] describe the representation: fields (data, size, capacity, head, tail, next), invariants of those fields
# [ ] cost per operation in that implementation (e.g. stack on dynamic array: push amortised O(1), pop O(1))
# [ ] memory use: O(n) plus overhead; fixed capacity vs growing; pointer overhead per node
# --- Choice ---
# [ ] why this implementation fits the required operations (e.g. heap gives O(log n) insert and extract-min)
# [ ] alternative implementation and its trade-off (e.g. sorted array: insert O(n) but find-min O(1))
# [ ] same ADT, different implementations give identical results but different running time
# [ ] edge cases of the implementation: full array, resize, empty list, single node, null head/tail updates
```

### Checklist: Correctness argument (`check-correctness-argument`)

Aliases: checklist correctness, tjekliste korrekthed, check correctness, prove correct, bevis korrekthed, loop invariant proof, korrekthedsbevis

Notes: A short argument is enough: state the invariant and show the three parts. 'It works on the example' is not a proof.

```text
# --- Loop invariant ---
# [ ] write the invariant as a sentence about the variables (e.g. A[0..i-1] is sorted and holds the i smallest)
# [ ] initialisation: it is true before the first iteration (often trivially: empty prefix, i = 0)
# [ ] maintenance: if true before an iteration, it is true after it (argue using the loop body)
# [ ] termination: when the loop ends the invariant plus the exit condition give the wanted result
# [ ] show progress: a quantity (n - i, hi - lo, queue size) strictly changes towards the exit condition
# --- Recursion / induction ---
# [ ] base case: result is correct for the smallest input (n = 0 or 1, empty tree, null)
# [ ] induction hypothesis: assume the function is correct for all smaller inputs (size < n)
# [ ] inductive step: show that combining the sub-results gives the correct result for size n
# [ ] every recursive call is on a strictly smaller input, so the recursion reaches the base case
# --- Specific techniques ---
# [ ] greedy: greedy-choice property + optimal substructure, or an exchange argument
# [ ] graph search: say what the visited/finished set guarantees (e.g. Dijkstra: popped vertex has final distance)
# [ ] DP: recurrence covers all choices, base cases correct, subproblems solved before they are used
# --- Wrap up ---
# [ ] partial correctness (right if it stops) AND termination (it does stop) - mention both
# [ ] preconditions used in the proof are named (non-negative weights, sorted input)
# [ ] counterexample if asked "is it correct?" and it is not: give a concrete small input where it fails
```

### Checklist: Exam strategy (1 hour) (`check-exam-strategy`)

Aliases: checklist exam, tjekliste eksamen, check exam strategy, exam strategy, eksamensstrategi, time plan, tidsplan, exam tips

Notes: Pace for a 1-hour written exam; the exam text itself says move on if stuck and that an approximate algorithm beats none.

```text
# --- Start (first 5 minutes) ---
# [ ] read ALL questions first; note the percentage weights and which are cheap points
# [ ] check the language rule (Danish or English both fine) and what aids are allowed
# [ ] time plan roughly 20 / 30 / 20 / 30 minutes by question weight; keep ~5 min at the end for the checklist
# [ ] begin with the question you are most sure about, to bank points
# --- While answering ---
# [ ] every sub-question gets SOMETHING written; blank answers earn zero
# [ ] stuck for more than ~5 min: write a partial answer, mark it, move on, come back later
# [ ] optimisation problem: an approximate/greedy/brute-force answer is better than no algorithm - say it is approximate
# [ ] state assumptions explicitly (n, sorted, distinct keys, weights >= 0, 0-based indices) - examiners grade what is written
# [ ] write explicit statements: do not rely on the examiner inferring "so it is O(n log n)" from a recurrence
# [ ] give units/definitions: what n is, what is counted, 0- or 1-based, inclusive/exclusive bounds
# [ ] sub-questions build on each other: if you lack an earlier result, say "assuming X" and continue
# [ ] show intermediate steps in traces and drawings; one wrong final number with correct steps still earns points
# --- End (last 5-10 minutes) ---
# [ ] run the matching checklist (complexity, pseudocode, drawing) on each answer and add what is missing
# [ ] every question number answered; names/ids on the paper as required; answers readable
# [ ] complexities have Theta/O and a reason; algorithms have base cases and a return on every path
```

### Checklist: Big-O / asymptotic notation (`check-big-o`)

Aliases: checklist big-o, checklist big o, tjekliste big-o, check big-o, asymptotic notation, asymptotisk notation, ordo, stor o

Notes: Definitions with constants c and n0 are what strict graders want when asked to define or prove a bound.

```text
# --- Definitions (write with quantifiers) ---
# [ ] f(n) = O(g(n)) if there exist c > 0 and n0 such that f(n) <= c*g(n) for all n >= n0  (upper bound)
# [ ] f(n) = Omega(g(n)) if there exist c > 0 and n0 such that f(n) >= c*g(n) for all n >= n0  (lower bound)
# [ ] f(n) = Theta(g(n)) iff f = O(g) AND f = Omega(g)  (tight bound)
# [ ] to prove a bound: give concrete c and n0 and verify the inequality (e.g. 3n+5 <= 4n for n >= 5)
# [ ] "=" in f(n) = O(g(n)) means "is a member of the set"; O is an upper bound, not an exact statement
# --- Rules ---
# [ ] drop constant factors and lower-order terms: 5n^2 + 3n + 9 = Theta(n^2)
# [ ] sum: O(f) + O(g) = O(max(f, g)); product of nested independent loops: O(f) * O(g)
# [ ] logarithm base is irrelevant: log2(n) = Theta(log10(n)); but n^2 and 2^n are different classes
# [ ] 2^(n+1) = O(2^n) but 2^(2n) is NOT O(2^n); n! grows faster than 2^n
# --- Ordering of common classes ---
# [ ] 1 < log n < sqrt(n) < n < n log n < n^2 < n^3 < 2^n < n!
# [ ] name them: constant, logarithmic, linear, linearithmic (n log n), quadratic, cubic, exponential, factorial
# --- Use in answers ---
# [ ] best/average/worst are about the INPUT, O/Omega/Theta are about the FUNCTION - do not mix them up
# [ ] "worst case is O(n^2)" is an upper bound; say Theta(n^2) if you know it is tight
# [ ] nested loops with dependent bounds: sum 1..n = n(n+1)/2 = Theta(n^2); halving loops give log n
# [ ] two different input sizes: keep both terms, O(n + m) or O(|V| + |E|), do not merge them
# [ ] polynomial vs exponential: n^k is tractable, 2^n is not - mention if the question is about feasibility
```

### Checklist: Amortised analysis (`check-amortised`)

Aliases: checklist amortised, checklist amortized, tjekliste amortiseret, check amortised, amortiseret analyse, amortized analysis, dynamic array doubling

Notes: Amortised = average cost per operation over a worst-case SEQUENCE of operations. No randomness, no probabilities.

```text
# --- What it means ---
# [ ] amortised cost = total cost of a sequence of n operations divided by n (worst-case sequence)
# [ ] it is NOT the average over random inputs (that is average-case) and not a probabilistic guarantee
# [ ] single operations can still be expensive (one resize costs O(n)); only the average over the sequence is small
# --- Dynamic array (vector) with doubling ---
# [ ] rule: when size == capacity, allocate 2*capacity, copy all elements, free the old array
# [ ] a normal push_back costs O(1); a resizing push_back costs O(n) (copy n elements)
# [ ] resizes happen at sizes 1, 2, 4, 8, ... so total copy cost <= 1 + 2 + 4 + ... + n < 2n
# [ ] total for n pushes < n + 2n = 3n = O(n), so amortised O(1) per push_back
# [ ] growing by a constant (+10) instead of doubling gives O(n^2) total, O(n) amortised - doubling (factor > 1) is key
# [ ] pop_back is O(1); shrinking at 1/4 full (not 1/2) avoids thrashing - mention if shrinking is asked about
# --- Methods (name the one you use) ---
# [ ] aggregate: bound the total cost of n operations, divide by n
# [ ] accounting: charge each operation a fixed amount (e.g. 3 per push); savings pay for later copies
# [ ] potential: define Phi >= 0 (e.g. Phi = 2*size - capacity); amortised = actual + change in Phi
# --- Also state ---
# [ ] worst-case per single operation is still O(n); amortised O(1) is a statement about sequences
# [ ] space: capacity up to 2x the number of elements, O(n) overall
# [ ] other examples: hash table rehashing, binary counter increment, stack with multipop
```

### Checklist: Recursion (`check-recursion`)

Aliases: checklist recursion, tjekliste rekursion, check recursion, rekursion tjek, recursive function, rekursiv funktion

Notes: Recursion questions in prior exams ask for base case, call tree, recurrence and complexity; write all four.

```text
# --- Structure ---
# [ ] base case(s) stated and correct, covering every smallest input (n = 0, 1, empty list, null node)
# [ ] recursive case: each call works on a strictly SMALLER problem (n-1, n/2, a subtree) - say what shrinks
# [ ] combine step: how results of the sub-calls form the result (sum, max, merge, concatenate)
# [ ] trust the recursive call (induction): assume it returns the right answer for the smaller input
# [ ] return value used and returned on every path
# --- Analysis ---
# [ ] write the recurrence T(n) = (number of calls) * T(size of each) + cost outside the calls
# [ ] solve it: unroll, recursion tree or master theorem; give the closed form (Theta)
# [ ] number of calls vs depth: draw or describe the call tree for a small n (e.g. fib(4))
# [ ] overlapping subproblems? (fib(n) calls the same values again: T(n) is exponential) -> memoisation / DP
# [ ] space: call stack depth is extra memory O(depth): O(n) for linear recursion, O(log n) for halving, O(height) in trees
# [ ] stack overflow risk for deep recursion (e.g. n = 10^6 or an unbalanced tree)
# --- Variants ---
# [ ] memoisation: store results in a table keyed by the arguments; each subproblem computed once, time = number of states x work per state
# [ ] tail recursion: recursive call is the last action; can be turned into a loop (O(1) stack)
# [ ] mutual/indirect recursion and recursion on data structures: say which part is the "smaller" input
# [ ] iterative alternative with an explicit stack if depth is a problem
# [ ] trace a small example by hand (call, arguments, return value) to show the order of calls
```

### Checklist: Recurrences / master theorem (`check-recurrences`)

Aliases: checklist recurrences, checklist recurrence, tjekliste rekursionsligning, check master theorem, master theorem, mastersætning, recurrence relation, rekursionsligning

Notes: Master theorem form T(n) = a T(n/b) + Theta(n^d) with a >= 1, b > 1. Write a, b, d explicitly.

```text
# --- Set up ---
# [ ] write the recurrence with base case: T(n) = a*T(n/b) + f(n), T(1) = Theta(1)
# [ ] identify a = number of recursive calls, b = factor the input shrinks by, f(n) = work outside the calls (split + combine)
# [ ] check that the sub-problem sizes really are n/b (halving) and not n-1 (that is a different shape)
# --- Master theorem (f(n) = Theta(n^d)) ---
# [ ] compare a with b^d (equivalently d with log_b a)
# [ ] case a < b^d: work at the root dominates -> T(n) = Theta(n^d)
# [ ] case a = b^d: every level costs the same -> T(n) = Theta(n^d * log n)
# [ ] case a > b^d: leaves dominate -> T(n) = Theta(n^(log_b a))
# [ ] state which case applies and why, with the numbers a, b, d plugged in
# [ ] standard results: merge sort 2T(n/2)+n = Theta(n log n); binary search T(n/2)+1 = Theta(log n); T(n/2)+n = Theta(n)
# --- Recursion tree (always works as a check) ---
# [ ] depth = log_b(n) levels; level i has a^i nodes, each of size n/b^i, so cost per level = a^i * f(n/b^i)
# [ ] sum the levels: total = sum over i = 0..log_b(n) of the level cost; name the dominating level
# --- Other methods ---
# [ ] unrolling for T(n) = T(n-1) + f(n): T(n) = T(0) + sum of f(k); e.g. T(n-1)+n = Theta(n^2), T(n-1)+1 = Theta(n)
# [ ] T(n) = 2T(n-1) + 1 = Theta(2^n) (master theorem does NOT apply: subproblems are n-1, not n/b)
# [ ] substitution: guess the bound, prove by induction (base case, hypothesis, step) - state the guess first
# --- Finish ---
# [ ] answer as Theta(...) (or O if only an upper bound is shown), plus one line of reasoning
# [ ] mention space if recursive: stack depth, e.g. O(log n) for halving, O(n) for n-1
```

### Checklist: Divide and conquer (`check-divide-and-conquer`)

Aliases: checklist divide and conquer, tjekliste del og hersk, check divide and conquer, del og hersk, divide conquer, d&c

Notes: Three steps: divide, conquer (recurse), combine. Complexity follows from the recurrence.

```text
# --- Structure ---
# [ ] divide: how the problem is split (halves, around a pivot), and the sizes of the parts
# [ ] conquer: recursive calls on the parts; base case for size 0/1 solved directly
# [ ] combine: how sub-solutions are merged (merge in O(n), concatenate, pick max) and its cost
# [ ] sub-problems are independent (no overlap); overlap means use DP / memoisation instead
# --- Analysis ---
# [ ] recurrence T(n) = a*T(n/b) + f(n) written with the concrete a, b, f(n)
# [ ] solved by master theorem / recursion tree, answer as Theta(...) (see the recurrences checklist)
# [ ] balanced vs unbalanced split: quicksort best/avg O(n log n), worst O(n^2) when pivot is min or max
# [ ] space: recursion depth (O(log n) for balanced) plus any temporary arrays (merge sort O(n))
# --- Details ---
# [ ] mid index: mid = lo + (hi - lo) / 2 (avoids overflow); say if bounds are inclusive or exclusive
# [ ] both halves non-empty and strictly smaller, otherwise infinite recursion
# [ ] example and correctness: base case + induction that merging correct halves gives a correct whole
# [ ] compare with the iterative/brute-force alternative (why the split saves work: n log n vs n^2)
```

### Checklist: Greedy algorithms (`check-greedy`)

Aliases: checklist greedy, tjekliste grådig, check greedy, greedy algorithm, grådig algoritme, greedy choice

Notes: Greedy is only correct if you can argue it. If you cannot prove it, say it is a heuristic and give the quality.

```text
# --- Describe ---
# [ ] the greedy rule in one sentence: what is chosen at each step and by which criterion (smallest weight, earliest finish)
# [ ] sorting/priority queue needed to make the choice quickly, and its cost (sorting O(n log n))
# [ ] algorithm: repeat the choice, discard what became infeasible, stop when done
# --- Why it is correct ---
# [ ] greedy-choice property: some optimal solution contains the greedy first choice
# [ ] optimal substructure: after the choice, the rest is a smaller instance of the same problem and its optimum fits
# [ ] exchange argument: take an optimal solution, swap in the greedy choice, show it is no worse
# [ ] known correct examples: Kruskal, Prim, Dijkstra (non-negative weights), Huffman, interval scheduling by earliest finish
# --- When it fails ---
# [ ] give a small counterexample if the greedy is not optimal (coin change with coins 1, 3, 4 and amount 6: greedy 4+1+1, optimal 3+3)
# [ ] 0/1 knapsack: greedy by value/weight is NOT optimal (fractional knapsack: it is)
# [ ] if no proof is available: state that it gives a feasible but maybe non-optimal answer (approximation/heuristic)
# --- Complexity ---
# [ ] time: sorting/priority-queue cost plus one pass, typically O(n log n); space O(n) or O(1)
# [ ] compare with DP or brute force for the same problem (exact but slower)
# [ ] edge cases: ties (which one is chosen), empty input, no feasible solution
```

### Checklist: Dynamic programming (`check-dynamic-programming`)

Aliases: checklist dynamic programming, checklist dp, tjekliste dynamisk programmering, check dp, dynamisk programmering, memoization table

Notes: DP = recurrence + table. Write all six items: state, recurrence, base cases, order, answer, complexity.

```text
# --- Is DP applicable ---
# [ ] optimal substructure: the optimum is built from optima of smaller subproblems
# [ ] overlapping subproblems: the same subproblem is needed many times (otherwise plain divide and conquer)
# --- Define ---
# [ ] state: dp[i][j] = exactly what it means in words (e.g. best value using the first i items and capacity j)
# [ ] recurrence: dp[state] as a min/max/sum over the choices, one case per choice (take / skip, match / mismatch)
# [ ] base cases: dp[0][*], dp[*][0] values and why; array sizes (n+1) x (W+1) so index 0 exists
# [ ] fill order: dependencies already computed (increasing i, then j); or top-down recursion with memo table
# [ ] answer location: dp[n][W] (or max over the table) - say which cell
# --- Cost ---
# [ ] time = number of states x work per state (e.g. n*W for knapsack, n*m for LCS / edit distance)
# [ ] space = table size; can reduce to O(W) or O(m) if only the previous row is needed (but then no reconstruction)
# [ ] pseudo-polynomial: knapsack O(n*W) is polynomial in the value W, not in its bit length
# --- Solution and checks ---
# [ ] reconstruct the solution: backtrack from the answer cell, or store parent/choice pointers
# [ ] small example: fill the table by hand, show the numbers, mark the path of the answer
# [ ] compare: memoised recursion (top-down, only needed states) vs bottom-up table (loops, no recursion depth)
# [ ] compare with the naive recursion: exponential without the table (e.g. fib is O(2^n) vs O(n))
# [ ] edge cases: empty input, item heavier than capacity, impossible target (infinity as sentinel, check it)
```

### Checklist: Backtracking (`check-backtracking`)

Aliases: checklist backtracking, tjekliste backtracking, check backtracking, backtrack, systematic search, udtømmende søgning

Notes: Backtracking = depth-first search of the choice tree with undo; worst case is still exponential.

```text
# --- Structure ---
# [ ] what a partial solution is (positions placed so far, path so far) and what a complete solution is
# [ ] the choices at each step (which candidates are tried) and in what order
# [ ] choose: extend the partial solution; explore: recurse; undo: remove the choice again (restore the state)
# [ ] base case: solution complete -> record/return it; no choices left -> return (dead end)
# [ ] is-valid check BEFORE recursing, so invalid branches are cut early (pruning)
# --- Answer details ---
# [ ] one solution, all solutions, or the best? how it is returned (bool + output parameter, vector of solutions)
# [ ] undo restores EXACT state: visited flags, board cells, running sums, path vector pop_back
# [ ] pass by reference or copy? copying every call adds O(n) per node - state it
# --- Complexity ---
# [ ] size of the search tree: e.g. n! permutations, 2^n subsets, up to k^n for k choices over n steps
# [ ] worst case exponential/factorial (state it); pruning helps in practice, not in the worst-case bound
# [ ] recursion depth = number of steps n, so stack space O(n) plus the stored solution
# [ ] cost per node (validity check) multiplied by the number of nodes
# --- Improvements ---
# [ ] stronger pruning: constraint checks, bounds (branch and bound), good ordering of choices
# [ ] if subproblems repeat: memoise / use DP instead
# [ ] example run on a tiny instance showing a dead end and the backtrack step
```

### Checklist: Brute force, approximation, heuristics (`check-brute-force-and-heuristics`)

Aliases: checklist heuristic, checklist brute force, tjekliste heuristik, check approximation, brute force, approximation algorithm, heuristik, tilnærmet løsning

Notes: The exams explicitly say an approximate algorithm is better than none. Say clearly that it is approximate.

```text
# --- Brute force ---
# [ ] idea: try ALL candidate solutions, check each, keep the best (exhaustive search)
# [ ] always correct/optimal (if the candidate space is complete), simple to argue
# [ ] cost = number of candidates x cost of checking one (e.g. 2^n subsets, n! orderings) - state it
# [ ] usable only for small n; say roughly how large n can be
# --- Heuristic / approximation ---
# [ ] state plainly: "this is a heuristic / approximation, it does not guarantee the optimal solution"
# [ ] the rule used (nearest neighbour, greedy by ratio, local improvement) and why it is sensible
# [ ] it returns a VALID (feasible) solution - check that all constraints hold
# [ ] quality: give a concrete example where it is optimal and one where it is not, or a guarantee (within factor 2) if known
# [ ] running time is polynomial (give it) - the reason for using the heuristic
# --- Compare ---
# [ ] relation to exact methods: DP (pseudo-polynomial), backtracking/branch and bound (exponential worst case)
# [ ] trade-off table: exact = slow and optimal, heuristic = fast and maybe suboptimal
# [ ] when it is acceptable: huge inputs, NP-hard problems, good-enough answers
# [ ] mention randomised restarts / local search only if used, with their cost
```

### Checklist: String searching (`check-string-search`)

Aliases: checklist string search, checklist string matching, tjekliste strengsøgning, check string search, tekstsøgning, pattern matching, kmp, rabin-karp, naive string search

Notes: n = text length, m = pattern length. State both and the output (first match or all matches).

```text
# --- Definitions ---
# [ ] text T of length n, pattern P of length m; what is returned (first index, all indices, -1 if none)
# [ ] match at shift s means T[s..s+m-1] == P; shifts s = 0..n-m
# --- Naive ---
# [ ] try every shift, compare left to right, stop at first mismatch
# [ ] worst case O(n*m): about (n-m+1)*m comparisons, e.g. T = aaaa...a, P = aaab; best case O(n) when the first character mismatches
# [ ] extra space O(1); no preprocessing
# --- KMP (Knuth-Morris-Pratt) ---
# [ ] prefix table (lps/failure function): lps[i] = length of the longest PROPER prefix of P[0..i] that is also a suffix of P[0..i]
# [ ] build the table by hand for the given pattern and show it (e.g. ababc: 0 0 1 2 0)
# [ ] on mismatch the pattern shifts using lps and the text pointer never moves back
# [ ] time O(n + m): table O(m), search O(n); space O(m); worst case equal to best, no bad input
# --- Rabin-Karp ---
# [ ] compare hash of the pattern with a rolling hash of each text window; on equal hashes verify character by character
# [ ] rolling hash updates in O(1): remove the leading character, shift, add the new one (modulo a prime q)
# [ ] expected/average O(n + m); worst case O(n*m) when many hash collisions (spurious hits)
# [ ] good for multiple patterns of equal length (compare against a set of hashes)
# --- Compare ---
# [ ] naive simple, KMP guaranteed linear, Rabin-Karp simple + fast on average; say which you choose and why
# [ ] edge cases: m > n (no match), empty pattern, overlapping matches, repeated characters
```

### Checklist: NP and hardness (brief) (`check-np-and-hardness`)

Aliases: checklist np, tjekliste np, check np, np-complete, np-hard, p vs np, np-komplet, intractable

Notes: Keep it short: definitions, consequence for algorithm choice, what to offer instead of an exact algorithm.

```text
# --- Definitions ---
# [ ] P: decision problems solvable in polynomial time O(n^k) by a deterministic algorithm
# [ ] NP: decision problems where a proposed solution (certificate) can be VERIFIED in polynomial time
# [ ] P is a subset of NP; whether P = NP is open (it is NOT known that NP means "not polynomial")
# [ ] NP-hard: at least as hard as every problem in NP; NP-complete: in NP AND NP-hard
# [ ] reduction: if problem A reduces to B in polynomial time and B is easy, then A is easy (and the reverse for hardness)
# --- Examples ---
# [ ] NP-complete: SAT, travelling salesman (decision version), Hamiltonian cycle, subset sum, 0/1 knapsack (decision), graph colouring
# [ ] in P: shortest path (Dijkstra), MST, sorting, matching in text
# --- Consequences for your answer ---
# [ ] no known polynomial algorithm for NP-complete problems; best exact algorithms are exponential in the worst case
# [ ] exact options: brute force, backtracking / branch and bound, DP (e.g. TSP in O(n^2 * 2^n), knapsack O(n*W) pseudo-polynomial)
# [ ] practical options: heuristic/approximation - say it is not guaranteed optimal and how good it is
# [ ] state the input size n and the exponential cost (2^n, n!) when you give a brute-force complexity
# [ ] do not claim a polynomial algorithm unless you can prove it; a wrong claim costs more than an honest heuristic
```

### Checklist: Array and dynamic array (`check-array-dynamic-array`)

Aliases: checklist array, tjekliste array, check array, checklist dynamic array, tjekliste dynamisk array, vector, std::vector, tabel, dynamisk tabel

Notes: After answering about arrays / std::vector: costs, capacity vs size, amortised push_back.

```text
# --- Definition ---
# [ ] array: contiguous block of memory, fixed capacity; elements of the same type; 0-based index
# [ ] dynamic array (std::vector): array + size + capacity; grows when size == capacity
# --- Operation costs (state each) ---
# [ ] access/assign a[i]: O(1) (address = base + i * element size)
# [ ] search unsorted: O(n); search sorted with binary search: O(log n)
# [ ] insert/erase at index i: shift n - i elements: O(n) worst, O(1) at the end
# [ ] insert/erase at the front: O(n) (everything shifts)
# [ ] push_back / pop_back: O(1) amortised, O(n) worst for the single push that triggers a resize
# --- Growth (dynamic array) ---
# [ ] size = used elements, capacity = allocated slots; size <= capacity
# [ ] resize: allocate new array, copy all n elements, free the old one: O(n)
# [ ] doubling capacity => n pushes cost O(n) in total (copies 1+2+4+...+n < 2n) => amortised O(1)
# [ ] growing by a constant (+10) instead of doubling gives O(n) amortised per push: say why doubling is used
# [ ] iterators/pointers into the vector are invalidated by a resize
# --- Memory ---
# [ ] contiguous memory => cache friendly, fast sequential scans
# [ ] space O(n); up to O(n) unused capacity (wasted slots)
# [ ] fixed array: size must be known in advance, overflow if exceeded; check index bounds (0..n-1)
# --- Edge cases ---
# [ ] empty array (size 0), one element, insert into a full array, erase from an empty array
```

### Checklist: Linked list (`check-linked-list`)

Aliases: checklist linked list, tjekliste linked list, check linked list, tjekliste haegtet liste, hægtet liste, enkeltlinket liste, dobbeltlinket liste, linked list, singly linked, doubly linked

Notes: After answering about linked lists: type, head/tail, op costs, pointer order, edge cases, leaks.

```text
# --- Type and structure ---
# [ ] state: singly linked (next only) or doubly linked (next and prev)? circular?
# [ ] node = value + next (+ prev); list keeps head, optionally tail and size
# [ ] last node has next == null (and head.prev == null for doubly)
# --- Operation costs (singly, head only / with tail / doubly with tail) ---
# [ ] insert at front: O(1)
# [ ] insert at back: O(n) with head only, O(1) with tail pointer
# [ ] delete at front: O(1)
# [ ] delete at back: O(n) singly (need the predecessor), O(1) doubly with tail
# [ ] find / access element i: O(n); no random access, no O(1) index
# [ ] find last element: O(n) without tail pointer, O(1) with tail
# [ ] insert/delete in the middle: O(1) once the node is located, but locating it is O(n)
# [ ] space O(n): one extra pointer per node (two for doubly), nodes scattered in memory (poor cache use)
# --- Pointer updates ---
# [ ] order matters: set new.next first, then redirect the old pointer, else the rest of the list is lost
# [ ] delete: keep a pointer to the removed node, relink neighbours, then free/delete it
# [ ] update head when inserting/deleting at the front, update tail when inserting/deleting at the back
# [ ] doubly: update BOTH next and prev of both neighbours
# --- Edge cases ---
# [ ] empty list (head == null), one node (head == tail), delete the only node, delete a missing value
# [ ] size bookkeeping: size++ on insert, size-- on delete (or say size is computed in O(n))
# --- C++ ---
# [ ] memory: every new needs a delete; destructor frees all nodes; no dangling pointer after delete
```

### Checklist: Stack, queue and deque (`check-stack-queue-deque`)

Aliases: checklist stack, checklist queue, tjekliste stak, tjekliste koe, check stack queue, stak, kø, dobbeltkø, deque, lifo, fifo, circular buffer, cirkulær buffer

Notes: After answering about stack/queue/deque: ordering, O(1) ops, implementation, wrap-around, errors.

```text
# --- Definition ---
# [ ] stack = LIFO: push, pop, top/peek, isEmpty (last in, first out)
# [ ] queue = FIFO: enqueue (at back), dequeue (from front), front/peek, isEmpty (first in, first out)
# [ ] deque = insert/remove at BOTH ends in O(1)
# --- Complexity ---
# [ ] all main operations O(1) (push/pop/top, enqueue/dequeue/front); say worst case or amortised
# [ ] space O(n) for n stored elements
# [ ] dynamic array based: amortised O(1) when it must grow (resize O(n) occasionally)
# --- Implementation ---
# [ ] stack: array with top index, or linked list with push/pop at the head
# [ ] queue with linked list: head = front (dequeue), tail = back (enqueue); both O(1) only with a tail pointer
# [ ] queue with plain array: dequeue by shifting is O(n): avoid, use a circular buffer
# --- Circular buffer ---
# [ ] indices wrap: next = (i + 1) mod capacity
# [ ] full vs empty look the same (front == back): keep a count, or leave one slot unused
# [ ] state which you use; full when count == capacity, empty when count == 0
# --- Errors and edge cases ---
# [ ] underflow: pop/dequeue/top on an empty structure; handle it (error/exception/return false)
# [ ] overflow: push/enqueue into a full fixed-size array
# [ ] one element: front and back are the same element
# --- Use ---
# [ ] mention a use fitting the task: call stack, undo, DFS, parenthesis matching (stack); BFS, scheduling (queue)
```

### Checklist: ADT: list, set, map (`check-adt-list-set-map`)

Aliases: checklist adt, tjekliste adt, check adt, abstract data type, abstrakt datatype, list set map, checklist list, tjekliste liste

Notes: After answering ADT questions: separate interface from implementation and give a cost table.

```text
# --- ADT vs implementation ---
# [ ] ADT = set of operations and their behaviour (interface), not how they are stored
# [ ] implementation = the concrete data structure chosen (array, linked list, hash table, BST) and its costs
# [ ] say which implementation you assume, since the costs depend on it
# --- List (sequence, order and duplicates matter) ---
# [ ] ops: get(i), set(i), insert(i, x), remove(i), size, add at end
# [ ] array-based: get O(1), insert/remove in the middle O(n), add at end amortised O(1)
# [ ] linked-based: get(i) O(n), insert/remove at a known node O(1), front O(1)
# --- Set (no duplicates, no index) ---
# [ ] ops: insert, erase, contains, size; inserting an existing element changes nothing
# [ ] hash table: expected O(1), worst O(n), unordered
# [ ] balanced BST (AVL/red-black): O(log n) worst, keeps sorted order, supports min/max/range
# --- Map / dictionary (unique key -> value) ---
# [ ] ops: put(key, value), get(key), erase(key), contains(key); put on an existing key overwrites the value
# [ ] keys unique, values may repeat; same costs as set (hash: expected O(1); balanced tree: O(log n))
# --- Cost table ---
# [ ] give a table: structure x operation (search, insert, delete, min, iterate sorted) with O(...) per cell
# [ ] space O(n) for all of them
# [ ] justify the choice for the problem in the task (needs order? needs fast lookup only?)
```

### Checklist: Hash table (`check-hash-table`)

Aliases: checklist hash table, tjekliste hashtabel, check hashing, check hash, hash tabel, hashtabel, hashing, hashfunktion, hash function, load factor, fyldningsgrad

Notes: After answering about hash tables: hash function, load factor, rehash, expected vs worst case.

```text
# --- Structure ---
# [ ] table of m buckets/slots, hash function h(key) -> 0..m-1 (e.g. h(k) = k mod m)
# [ ] state key type and how it is turned into an integer first (string: polynomial/sum of characters)
# --- Hash function properties ---
# [ ] deterministic: equal keys ALWAYS give the same hash
# [ ] fast to compute, O(1) for small keys (O(length) for strings)
# [ ] spreads keys uniformly over the slots (simple uniform hashing assumption) to avoid collisions
# [ ] table size m: prime (or not a power of 2 with k mod m) to avoid patterns in the keys
# --- Keys ---
# [ ] key equality (==) must be consistent with the hash: a == b implies h(a) == h(b)
# [ ] reverse does not hold: different keys may collide, so always compare the keys after hashing
# [ ] keys must not change while stored in the table
# --- Load factor and rehashing ---
# [ ] load factor alpha = n / m (stored elements / slots)
# [ ] when alpha passes a limit, rehash: allocate bigger table (about 2m), reinsert every element with the new h
# [ ] rehash costs O(n) but is rare, so insert stays O(1) amortised
# [ ] you cannot just copy the old array: the hash depends on m
# --- Complexity ---
# [ ] insert, find, erase: O(1) expected/average, with good hash and constant load factor
# [ ] worst case O(n): all keys collide in one slot (bad hash or adversarial keys)
# [ ] space O(m + n), no useful ordering (no sorted iteration, min/max O(n))
# [ ] collision handling stated (chaining or open addressing) - see check-hash-collisions
```

### Checklist: Hash collisions (`check-hash-collisions`)

Aliases: checklist collisions, tjekliste kollisioner, check collisions, check hash collisions, kollision, kollisionshaandtering, chaining, open addressing, linear probing, tombstone, double hashing

Notes: After answering about collisions: chaining vs open addressing, probe sequences, deletion, load limits.

```text
# --- Collision ---
# [ ] collision = two different keys with the same h(key); unavoidable when n > m (pigeonhole)
# --- Separate chaining ---
# [ ] each slot holds a list (linked list) of the keys with that hash
# [ ] insert O(1) at the front; find/erase walk the chain: expected O(1 + alpha), worst O(n)
# [ ] alpha = n/m may exceed 1; table never becomes full
# [ ] erase: simply remove the node from the list
# --- Open addressing (all elements in the table itself) ---
# [ ] probe sequence h(k, 0), h(k, 1), ...: until an empty slot (insert) or the key (find) is found
# [ ] linear: (h(k) + i) mod m; primary clustering = long runs of filled slots grow
# [ ] quadratic: (h(k) + c1*i + c2*i^2) mod m; no primary clustering, but secondary clustering (same start = same sequence)
# [ ] double hashing: (h1(k) + i*h2(k)) mod m; h2(k) never 0 and coprime to m (e.g. m prime); least clustering
# [ ] requires n <= m, so alpha < 1; keep alpha below about 0.5-0.7, otherwise probes get long and rehash
# [ ] quadratic may miss slots: it needs m prime and alpha < 0.5 to guarantee an empty slot is found
# --- Deletion in open addressing ---
# [ ] never just empty the slot: it would break the probe sequence of other keys
# [ ] mark it as deleted (tombstone): find continues past it, insert may reuse it
# [ ] many tombstones slow find: rehash to clean up
# --- Complexity ---
# [ ] expected O(1) for insert/find/erase at constant alpha; worst case O(n)
# [ ] compare: chaining = simple deletion, extra pointers; open addressing = cache friendly, needs low alpha
```

### Checklist: Set and dictionary (`check-set-dictionary`)

Aliases: checklist set, checklist dictionary, tjekliste mængde, tjekliste ordbog, check set, check map, dictionary, ordbog, unordered_map, unordered_set, std::map

Notes: After answering about set/dictionary: uniqueness, operations, hash vs tree implementation.

```text
# --- Definition ---
# [ ] set: collection of UNIQUE elements, no order/index; dictionary (map): unique KEY -> value
# [ ] operations: insert/put, find/get, erase, contains/exists, size (and iteration)
# --- Behaviour (state it) ---
# [ ] inserting an existing element/key: set unchanged / map overwrites the value (or rejects: say which)
# [ ] get of a missing key: error, null, or default value (say which)
# [ ] keys must be comparable (tree) or hashable with consistent equality (hash)
# --- Implementation choice ---
# [ ] hash table (unordered_set/unordered_map): expected O(1) insert/find/erase, worst O(n), no order
# [ ] balanced BST (set/map in C++): O(log n) worst case for all operations, sorted iteration, min/max, range queries
# [ ] unsorted array/list: O(n) find; sorted array: O(log n) find but O(n) insert
# [ ] space O(n)
# --- Use in answers ---
# [ ] counting frequencies, removing duplicates, fast membership tests: mention why the structure fits
# [ ] set operations (union, intersection) on hash sets: O(n + m) expected
```

### Checklist: Sorting in general (`check-sorting-general`)

Aliases: checklist sorting, tjekliste sortering, check sorting, check sort, sortering, sorteringsalgoritme, stable sort, stabil sortering, in place, comparison sort lower bound

Notes: After answering about sorting algorithms: complexities, stability, in-place, lower bound.

```text
# --- Problem and assumptions ---
# [ ] input/output: rearrange n elements so that a[0] <= a[1] <= ... <= a[n-1] (state key type, order)
# [ ] state whether duplicates may occur
# --- Complexity (give best / average / worst, time AND extra space) ---
# [ ] time for each case, not just one; justify with comparisons or a recurrence
# [ ] extra space: O(1) in place, O(log n) recursion stack, O(n) auxiliary array
# --- Properties ---
# [ ] stable: equal keys keep their original relative order (needed when sorting by several keys)
# [ ] in place: only O(1) (or O(log n) stack) extra memory besides the input
# [ ] adaptive: faster on nearly sorted input (insertion sort O(n) when sorted)
# [ ] comparison-based: only compares elements with <; does not use key values as indices
# --- Lower bound ---
# [ ] every comparison sort needs Omega(n log n) comparisons in the worst case (decision tree has n! leaves, height >= log2(n!))
# [ ] so merge sort and heap sort are asymptotically optimal; counting/radix escape the bound by not comparing
# --- Choice ---
# [ ] justify the algorithm against the task: size n, nearly sorted?, memory limit, stability needed?
# [ ] check edge cases: empty array, one element, all equal, already sorted, reverse sorted
```

### Checklist: Quicksort (`check-quicksort`)

Aliases: checklist quicksort, tjekliste quicksort, check quicksort, hurtigsortering, quick sort, partition, pivot, check quick sort

Notes: After answering about quicksort: pivot, partition scheme, worst case, recursion depth, duplicates.

```text
# --- Idea ---
# [ ] divide and conquer: choose pivot, partition so left <= pivot <= right, recurse on both parts
# [ ] after partition the pivot is in its FINAL position; there is no merge step
# [ ] base case: lo >= hi (empty or one element)
# --- Partition ---
# [ ] state the scheme (Lomuto: one scan, pivot last; Hoare: two pointers from the ends) and what it returns
# [ ] partition is O(n) comparisons and in place; invariant: elements before i are <= pivot
# --- Pivot choice ---
# [ ] first/last element: simple, but O(n^2) on sorted/reverse sorted input (one part is empty each time)
# [ ] median-of-three, random pivot, or true median: avoids the sorted-input worst case
# --- Complexity ---
# [ ] best/average O(n log n): balanced split, recurrence T(n) = 2T(n/2) + O(n)
# [ ] worst O(n^2): T(n) = T(n-1) + O(n); occurs with a bad pivot every time (sorted input and first/last pivot)
# [ ] random pivot: expected O(n log n) for every input
# --- Space and stability ---
# [ ] extra space = recursion stack: O(log n) average, O(n) worst; O(log n) guaranteed if recursing on the smaller part first
# [ ] in place (no auxiliary array); NOT stable (partition swaps distant elements)
# --- Duplicates ---
# [ ] many equal keys: Lomuto with <= pivot gives O(n^2) on all-equal input; use 3-way partition (<, ==, >)
# [ ] edge cases: empty, one element, all equal, sorted
```

### Checklist: Mergesort (`check-mergesort`)

Aliases: checklist mergesort, tjekliste mergesort, check mergesort, flettesortering, merge sort, merge, fletning, check merge sort

Notes: After answering about merge sort: merge step, extra space, stability, recurrence, depth.

```text
# --- Idea ---
# [ ] divide and conquer: split in two halves, sort each recursively, merge the sorted halves
# [ ] base case: size 0 or 1 is already sorted (lo >= hi)
# --- Merge step ---
# [ ] merges two sorted sequences with two indices, always taking the smaller front element: O(n) for n elements in total
# [ ] on ties take the element from the LEFT part first: this makes it stable
# [ ] after one part is exhausted, copy the rest of the other part
# [ ] result is copied back into the original array range
# --- Complexity ---
# [ ] recurrence T(n) = 2T(n/2) + O(n) => O(n log n) (log n levels, O(n) work per level)
# [ ] best, average and worst are all O(n log n): not adaptive (the plain version)
# [ ] extra space O(n) for the temporary array (+ O(log n) recursion stack); NOT in place
# [ ] linked list version: merge needs O(1) extra space, no array copying
# --- Properties ---
# [ ] stable (with left-first on ties)
# [ ] good for external sorting (sequential access) and for linked lists
# [ ] compare with quicksort: guaranteed O(n log n) but uses O(n) memory
```

### Checklist: Heapsort (`check-heapsort`)

Aliases: checklist heapsort, tjekliste heapsort, check heapsort, heap sort, bunke sortering, heapsortering

Notes: After answering about heapsort: build-heap O(n), n extractions, in place, not stable.

```text
# --- Algorithm ---
# [ ] 1. build a max-heap from the array in place (bottom-up, sift down from n/2 - 1 to 0)
# [ ] 2. repeat n - 1 times: swap root (max) with the last heap element, shrink heap size by 1, sift down the root
# [ ] max-heap gives ascending order: the maximum is placed at the end of the array
# [ ] state the index formulas used (0-based: children 2i+1 and 2i+2, parent (i-1)/2)
# --- Complexity ---
# [ ] build-heap O(n) (not O(n log n)): most nodes are near the leaves
# [ ] n extractions, each sift-down O(log n) => O(n log n)
# [ ] total O(n log n) in best, average AND worst case
# [ ] extra space O(1): in place, no recursion needed (iterative sift-down)
# --- Properties ---
# [ ] NOT stable (swaps with the root move equal elements across each other)
# [ ] not adaptive; cache unfriendly compared to quicksort in practice
# [ ] edge cases: n <= 1, all equal, sorted input
```

### Checklist: Simple sorts (`check-simple-sorts`)

Aliases: checklist bubble sort, checklist insertion sort, checklist selection sort, tjekliste simple sorteringer, check simple sorts, bubblesort, insertion sort, selection sort, cocktail sort, indsættelsessortering, udvalgssortering, boblesortering

Notes: After answering about bubble/insertion/selection/cocktail sort: O(n^2), best case, swaps, stability.

```text
# --- All four ---
# [ ] worst and average O(n^2) comparisons; extra space O(1) (in place)
# [ ] state number of comparisons AND swaps/moves, not only one
# --- Bubble sort ---
# [ ] repeatedly swaps adjacent out-of-order pairs; after pass k the k largest are in place
# [ ] best case O(n) ONLY with an early exit (flag: no swap in a pass => sorted); otherwise always O(n^2)
# [ ] stable (swap only when strictly greater); up to n(n-1)/2 swaps
# --- Cocktail shaker sort ---
# [ ] bubble sort in both directions alternately (forward pass then backward pass)
# [ ] same O(n^2) worst case, O(n) best with the flag; stable; helps when small elements are at the end
# --- Insertion sort ---
# [ ] insert a[i] into the sorted prefix a[0..i-1] by shifting larger elements right
# [ ] best O(n) (already sorted), worst O(n^2) (reverse sorted); number of shifts = number of inversions
# [ ] stable (stop at element <= key); adaptive; good for small or nearly sorted input
# --- Selection sort ---
# [ ] find the minimum of the unsorted part, swap it to position i
# [ ] always Theta(n^2) comparisons (also on sorted input), but at most n - 1 swaps
# [ ] NOT stable in the swap version; not adaptive
# --- Compare ---
# [ ] all four are too slow for large n; O(n log n) algorithms win from some n on
```

### Checklist: Counting, radix and bucket sort (`check-linear-time-sorts`)

Aliases: checklist counting sort, checklist radix sort, checklist bucket sort, tjekliste taellesortering, check linear time sort, radix sort, bucket sort, counting sort, tællesortering, ciffersortering, linear sorting

Notes: After answering about counting/radix/bucket sort: key assumptions, k and d in the cost, stability.

```text
# --- Why they beat n log n ---
# [ ] they do NOT compare elements, so the Omega(n log n) comparison bound does not apply
# [ ] they need assumptions about the keys: say them explicitly
# --- Counting sort ---
# [ ] assumes integer keys in a known range 0..k-1 (k = number of possible key values)
# [ ] steps: count occurrences, prefix sums (cumulative counts = end positions), place elements in an output array
# [ ] place elements from the BACK of the input to make it stable
# [ ] time O(n + k), extra space O(n + k); good only if k is O(n); not in place
# --- Radix sort (LSD) ---
# [ ] sorts digit by digit from the least significant, using a STABLE sort per digit (counting sort)
# [ ] d = number of digits, base/range per digit = k: time O(d * (n + k)), space O(n + k)
# [ ] correctness depends on the stability of the digit sort
# [ ] fixed-length keys (pad shorter ones); for integers up to n^c use base n: O(c * n)
# --- Bucket sort ---
# [ ] assumes keys roughly uniformly distributed over a known interval (e.g. [0, 1))
# [ ] distribute n elements into n buckets, sort each bucket (insertion sort), concatenate in order
# [ ] expected time O(n), worst case O(n^2) (all in one bucket) or O(n log n) with a better bucket sort
# [ ] stable if the bucket sort is stable and insertion order is kept
# --- State ---
# [ ] when these are NOT applicable: arbitrary comparable objects, huge key range, real numbers without bound
```

### Checklist: Binary heap (`check-heap`)

Aliases: checklist heap, tjekliste heap, check heap, bunke, binær heap, binary heap, min heap, max heap, minheap, maxheap, sift up, sift down

Notes: After answering about heaps: shape + order property, index formulas, sift costs, build-heap O(n).

```text
# --- Definition (both properties) ---
# [ ] shape property: complete binary tree, all levels full except the last, which is filled from the LEFT
# [ ] order property: min-heap: parent <= both children; max-heap: parent >= both children
# [ ] state min or max heap; the root is the minimum (min-heap) / maximum (max-heap)
# [ ] NOT a search tree: no order between siblings or left and right subtree
# --- Array representation ---
# [ ] stored in an array without pointers, level by level
# [ ] 0-based: parent (i-1)/2, left 2i+1, right 2i+2; 1-based: parent i/2, left 2i, right 2i+1
# [ ] n elements: height floor(log2 n) edges; leaves are indices n/2 .. n-1
# --- Operations ---
# [ ] peek min/max: O(1) (root)
# [ ] insert: put at the end (index n), sift up while smaller than parent: O(log n)
# [ ] extract: take the root, move the last element to the root, sift down (swap with the SMALLER child in a min-heap): O(log n)
# [ ] sift down stops when no child is smaller or at a leaf; check that the right child exists
# [ ] build-heap: sift down from n/2 - 1 down to 0: O(n), NOT O(n log n) (sum of h / 2^h converges)
# [ ] searching for an arbitrary value: O(n)
# --- Details to state ---
# [ ] duplicates allowed; ties between equal values are fine for the order property
# [ ] space O(n); heap sort = build-heap + n extractions = O(n log n)
# [ ] draw both the tree and the array if asked; show every swap in sift steps
```

### Checklist: Priority queue (`check-priority-queue`)

Aliases: checklist priority queue, tjekliste prioritetskø, check priority queue, check pq, prioritetskø, prioritetskoe, pq, decrease key, extract min

Notes: After answering about priority queues: ADT ops, implementation cost table, decrease-key.

```text
# --- ADT ---
# [ ] operations: insert(item, priority), peek/find-min, extract-min (remove highest priority), isEmpty, size
# [ ] state min-PQ or max-PQ; what happens on equal priorities (order not guaranteed, not FIFO)
# [ ] optional: decrease-key / change-priority, remove
# --- Implementations compared (insert / extract-min / peek) ---
# [ ] unsorted array/list: insert O(1), extract-min O(n), peek O(n)
# [ ] sorted array: insert O(n), extract-min O(1) if the minimum is at the end (O(n) at the front), peek O(1)
# [ ] sorted linked list: insert O(n), extract-min O(1), peek O(1)
# [ ] binary heap: insert O(log n), extract-min O(log n), peek O(1); build from n items O(n)
# [ ] n inserts + n extractions: unsorted/sorted O(n^2), heap O(n log n)
# --- Decrease-key ---
# [ ] heap: change the priority at a known position, then sift up: O(log n)
# [ ] needs a handle or index map (item -> heap index), otherwise finding the item costs O(n)
# [ ] Fibonacci heap: amortised O(1) decrease-key (mention only if relevant)
# --- Use ---
# [ ] Dijkstra, Prim, scheduling, heap sort, merging sorted lists: name the use and the operations it needs
# [ ] space O(n)
```

### Checklist: Tree terminology (`check-tree-terminology`)

Aliases: checklist tree, tjekliste træ, check tree terms, tree terminology, træ terminologi, height of a tree, højde, dybde, full complete perfect, balanced tree

Notes: After answering with tree terms: exact definitions, height convention, node-count bounds.

```text
# --- Basic terms ---
# [ ] root = node without parent; leaf = node without children; internal node = has at least one child
# [ ] parent, child, sibling, ancestor, descendant; subtree of v = v and all its descendants
# [ ] degree of a node = number of children; binary tree: every node has at most 2 children (left, right)
# --- Measures (state the convention) ---
# [ ] depth of a node = number of EDGES from the root (root depth 0); level = depth (+1 if levels start at 1)
# [ ] height of a node = edges on the longest path down to a leaf (leaf height 0)
# [ ] height of the tree = height of the root; single node = 0; empty tree = -1 (state it)
# [ ] n nodes have n - 1 edges
# --- Shapes of binary trees ---
# [ ] full (proper): every node has 0 or 2 children; leaves = internal nodes + 1
# [ ] perfect: all internal nodes have 2 children and all leaves have the same depth; n = 2^(h+1) - 1
# [ ] complete: all levels full except possibly the last, which is filled from the left (heap shape)
# [ ] balanced: heights of subtrees differ little (AVL: left/right height difference <= 1 at EVERY node)
# [ ] degenerate: every node has one child (like a linked list), height n - 1
# --- Bounds for a binary tree of height h and n nodes ---
# [ ] at most 2^k nodes on level k; at most 2^(h+1) - 1 nodes in total; at most 2^h leaves
# [ ] at least h + 1 nodes (a path)
# [ ] therefore log2(n+1) - 1 <= h <= n - 1; min height floor(log2 n) is reached by a complete tree
# [ ] give a small drawing of each shape if the answer is about differences
```

### Checklist: Binary search tree (`check-binary-search-tree`)

Aliases: checklist bst, checklist binary search tree, tjekliste binært søgetræ, check bst, binært søgetræ, bst, binary search tree, soegetrae, check search tree

Notes: After answering about BSTs: invariant for whole subtrees, duplicates, O(h), degenerate case.

```text
# --- Invariant ---
# [ ] for EVERY node: all keys in the left subtree < key < all keys in the right subtree (the whole subtree, not just the children)
# [ ] state the duplicate policy: not allowed, or equal keys go to the right (or a count in the node)
# [ ] in-order traversal visits the keys in sorted order
# --- Operations (iterative or recursive, say which) ---
# [ ] search: compare, go left if smaller, right if larger, stop at null (not found) or equal: O(h)
# [ ] insert: search down to a null link and attach the new leaf there: O(h); new nodes are always leaves
# [ ] min = leftmost node, max = rightmost node: O(h)
# [ ] successor: min of the right subtree; if none, the lowest ancestor whose left subtree contains the node; predecessor symmetric
# [ ] delete: three cases, see check-bst-delete
# --- Complexity ---
# [ ] all operations O(h), where h = height of the tree
# [ ] balanced (h = O(log n)): O(log n); degenerate (h = n - 1): O(n)
# [ ] degenerate tree arises from inserting already sorted or reverse sorted keys (also nearly sorted)
# [ ] random insertion order gives expected height O(log n)
# [ ] space O(n) (two pointers per node)
# --- Remedy and edge cases ---
# [ ] self-balancing trees (AVL, red-black) keep h = O(log n) with rotations
# [ ] empty tree (root == null), one node, key not found, insert into empty tree changes the root
# [ ] sorting with a BST (insert all, in-order): O(n log n) if balanced, O(n^2) worst
```

### Checklist: BST delete (`check-bst-delete`)

Aliases: checklist bst delete, tjekliste bst slet, check bst delete, delete node in bst, slet knude, fjern knude binært søgetræ, bst remove, tree deletion

Notes: After answering BST deletion: three cases, which replacement you use, parent pointers, redraw.

```text
# --- First ---
# [ ] search for the node first; if the key is not found, nothing is deleted (state it)
# --- The three cases ---
# [ ] case 1, leaf: remove it (set the parent link to null)
# [ ] case 2, one child: replace the node by its child (link the parent directly to the child)
# [ ] case 3, two children: copy the in-order successor (min of right subtree) OR predecessor (max of left) into the node
# [ ] then delete that successor/predecessor node from its old place
# [ ] the successor/predecessor has at most one child, so deleting it is case 1 or 2
# [ ] STATE explicitly whether you use successor or predecessor (the drawn result differs)
# --- Pointer details ---
# [ ] update the parent's left/right pointer (or the root) to the replacement
# [ ] deleting the root: the tree root pointer changes
# [ ] successor is a direct child of the node (right child has no left child): relink the right child's subtree correctly
# [ ] C++: delete/free the removed node; do not use it afterwards
# --- Result and cost ---
# [ ] draw the tree AFTER the deletion; check that the BST invariant still holds
# [ ] state the new height (may decrease or stay the same); the tree is not rebalanced (plain BST)
# [ ] complexity O(h): O(log n) balanced, O(n) worst case
# [ ] AVL: after deleting, rebalance on the path back to the root (see check-avl-tree)
```

### Checklist: Tree traversals (`check-tree-traversals`)

Aliases: checklist traversal, tjekliste gennemløb, check traversal, tree traversal, inorder, preorder, postorder, level order, gennemløb af træ, in-order, pre-order, post-order

Notes: After answering about traversals: orders, the result for the drawn tree, structure used, costs.

```text
# --- Definitions (binary tree) ---
# [ ] preorder: visit node, then left subtree, then right subtree (root first)
# [ ] inorder: left subtree, node, right subtree (in a BST: sorted order)
# [ ] postorder: left subtree, right subtree, node (root last; children before parent)
# [ ] level order: level by level, left to right (breadth-first), uses a queue
# --- Result ---
# [ ] write the actual sequence for the tree in the task, node by node
# [ ] check that the sequence has exactly n nodes and that no node is repeated or missed
# [ ] preorder starts with the root, postorder ends with the root: sanity check
# --- Implementation ---
# [ ] recursive for pre/in/post: base case node == null, then the three steps in the right order
# [ ] iterative: explicit stack (DFS-like orders), queue for level order
# [ ] say what visit does (print, count, collect into a list)
# --- Complexity ---
# [ ] time O(n): every node visited exactly once, O(1) work per node
# [ ] space O(h) for the recursion stack / explicit stack (O(log n) balanced, O(n) degenerate)
# [ ] level order: queue holds up to one level: O(width), up to O(n)
# --- Use ---
# [ ] inorder = sorted output of a BST; postorder = delete a tree / compute heights; preorder = copy a tree
```

### Checklist: AVL tree (`check-avl-tree`)

Aliases: checklist avl, tjekliste avl, check avl, avl tree, avl træ, rotation, rotate, balance factor, balancefaktor, self-balancing, selvbalancerende

Notes: After answering about AVL trees: balance factor, 4 cases, rotations, heights, costs.

```text
# --- Definition ---
# [ ] AVL tree = BST where at EVERY node the heights of the left and right subtree differ by at most 1
# [ ] balance factor = height(left) - height(right) (state the sign convention); allowed values -1, 0, +1
# [ ] height of an empty subtree = -1 (leaf = 0); state your convention
# --- Insertion ---
# [ ] insert like in a BST, then walk back up and update heights / balance factors
# [ ] first node with balance factor +-2 is fixed; the others on the path are fine afterwards
# [ ] insertion needs at most ONE single or double rotation, then the whole tree is balanced
# --- The four cases (z = lowest unbalanced node) ---
# [ ] left-left (BF +2, left child BF +1 or 0): single RIGHT rotation at z
# [ ] right-right (BF -2, right child BF -1 or 0): single LEFT rotation at z
# [ ] left-right (BF +2, left child BF -1): left rotation at the left child, then right rotation at z
# [ ] right-left (BF -2, right child BF +1): right rotation at the right child, then left rotation at z
# --- Rotation ---
# [ ] right rotation at z: left child y becomes the root, z becomes y's right child, y's old right subtree becomes z's left subtree
# [ ] left rotation is the mirror image; O(1) pointer changes; the in-order sequence stays the same
# [ ] update heights bottom-up after rotating (the lower node first); update the parent's pointer to the new subtree root
# --- Deletion ---
# [ ] delete like in a BST, then rebalance from the deleted position up to the root
# [ ] deletion may need a rotation at every level: up to O(log n) rotations
# --- Complexity ---
# [ ] height is O(log n): minimal nodes N(h) = N(h-1) + N(h-2) + 1 (Fibonacci-like), so h < 1.44 log2(n + 2)
# [ ] search, insert, delete: O(log n) worst case; space O(n) (+ height or balance field per node)
# [ ] draw the tree after EVERY insert/rotation and mark the unbalanced node and its balance factor
```

### Checklist: Draw a tree step by step (`check-draw-tree-step-by-step`)

Aliases: checklist draw tree, tjekliste tegn træ, check draw tree, draw tree, tegn træ, tegn trin for trin, step by step tree, draw heap, draw bst, draw avl

Notes: After answering tasks that ask to draw/show a tree or heap after a series of operations.

```text
# --- Before drawing ---
# [ ] state the structure and its rule (BST, AVL, min-heap, max-heap) and the duplicate policy
# [ ] list the operations in the given order and handle them ONE at a time
# --- Each step ---
# [ ] draw one separate tree per operation (or at least per insertion/deletion/rotation), numbered by the key just handled
# [ ] BST insert: show the search path and the new leaf; smaller goes left, larger goes right
# [ ] AVL: write the balance factor (or height) next to every node, circle the unbalanced node, name the case (LL, RR, LR, RL)
# [ ] AVL: draw the tree before and after each rotation
# [ ] heap insert: draw the new leaf at the first free position (left to right), then show each swap in sift up
# [ ] heap extract: move the last leaf to the root, then show each swap in sift down (with the smaller child in a min-heap)
# [ ] delete: say which case (leaf, one child, two children) and which replacement (successor or predecessor)
# --- Check the result ---
# [ ] BST invariant holds at every node (whole subtrees, in-order is sorted)
# [ ] no key lost or duplicated: count the nodes after each step
# [ ] heap: shape is complete (no gap in the last level), order property holds, give the array form too if asked
# [ ] AVL: all balance factors in -1..1 in the final tree
# [ ] label the final answer and state the final height
```

### Checklist: Graph basics and definitions (`check-graph-general`)

Aliases: checklist graph, tjekliste graf, check graph, graf tjek, checklist graph basics, graf definitioner

Notes: Run through this when the question says graph: state type, sizes, sparse/dense and the definitions you rely on.

```text
# --- Type of graph ---
# [ ] directed (edge u->v has a direction) or undirected (edge {u,v} goes both ways)? Say which and why
# [ ] weighted or unweighted? What does a weight mean (distance, time, cost, loss)? Are weights >= 0?
# [ ] simple graph (no self-loops, no parallel edges) or multigraph? State the assumption
# [ ] self-loops allowed? (edge from a vertex to itself; matters for cycles and degree)
# [ ] connected (undirected: path between every pair) / strongly connected (directed: both directions)?
# [ ] cyclic or acyclic? Directed acyclic graph = DAG (needed for topological order)
# --- Sizes and notation ---
# [ ] name the sizes: V = |V| number of vertices, E = |E| number of edges; give complexities in V and E
# [ ] degree: undirected deg(v) = number of incident edges, sum of degrees = 2E
# [ ] directed: in-degree = edges into v, out-degree = edges out of v, sum of in-degrees = sum of out-degrees = E
# [ ] max edges: undirected simple V(V-1)/2, directed simple V(V-1); so E is O(V^2)
# [ ] connected undirected graph has at least V-1 edges
# [ ] sparse = E far below V^2 (typically E in O(V)); dense = E close to V^2. State which one it is
# [ ] justify sparse/dense with the situation (roads, grids and maps are sparse: degree bounded by a constant)
# --- Paths, cycles, trees ---
# [ ] path = sequence of vertices where consecutive vertices are joined by an edge (length = number of edges)
# [ ] simple path = no repeated vertex; reachable = a path exists
# [ ] cycle = path that returns to its start without repeating other vertices; undirected needs >= 3 vertices
# [ ] note A-B-A is NOT a cycle in an undirected graph (going back along the same edge)
# [ ] tree = connected and acyclic, has exactly V-1 edges; adding any edge creates exactly one cycle
# [ ] spanning tree = tree containing all V vertices (needs a connected graph)
# [ ] weighted path length = sum of edge weights, not the number of edges
```

### Checklist: Graph representation (`check-graph-representation`)

Aliases: checklist graph representation, tjekliste graf repræsentation, check adjacency, tjekliste nabomatrix, checklist adjacency list, check naboliste

Notes: Pick and justify list vs matrix; always give space and operation costs in V and E.

```text
# --- State the choice and why ---
# [ ] name the representation (adjacency list / adjacency matrix / edge list) and justify with V and E
# [ ] sparse graph (E about V, roads, maps, grids, social networks) -> adjacency list
# [ ] dense graph (E close to V^2) or many edge-existence queries or all-pairs algorithms -> adjacency matrix
# [ ] state whether the graph is sparse or dense BEFORE choosing; a map or network of stations is sparse
# --- Adjacency list ---
# [ ] space O(V+E): one list per vertex holding (neighbour, weight) pairs
# [ ] iterate the neighbours of u in O(deg(u)); whole traversal O(V+E)
# [ ] test edge (u,v) in O(deg(u)) (O(1) expected with a hash set per vertex)
# [ ] add edge O(1); remove edge O(deg(u))
# --- Adjacency matrix ---
# [ ] space O(V^2) always, even for few edges; M[u][v] = weight, or 0/INF/false if no edge (say which)
# [ ] test edge (u,v) in O(1); iterate the neighbours of u in O(V); whole traversal O(V^2)
# [ ] add/remove edge O(1); undirected matrix is symmetric, M[u][v] == M[v][u]
# [ ] 0 as no-edge marker is wrong if a weight can be 0: use INF or a separate flag
# --- Edge list ---
# [ ] space O(E); edge test and neighbour iteration O(E); good for Kruskal (sort edges) and Bellman-Ford
# --- Details to mention ---
# [ ] undirected edge is stored in BOTH directions (twice in the lists, symmetric in the matrix)
# [ ] weights stored with the edge (pair/struct); vertices numbered 0..V-1 (map names to indices with a hash table)
# [ ] memory example: V = 10^5 vertices -> matrix has 10^10 cells (too big), list with E = 3*10^5 is small
```

### Checklist: Modelling a problem as a graph (`check-graph-modelling`)

Aliases: checklist graph modelling, tjekliste graf modellering, check model graph, model as graph, modellering som graf, check modelling

Notes: Exam pattern (robots, London Underground, influence between cities, meters): vertices, edges, directed?, weights, assumptions.

```text
# --- Vertices and edges ---
# [ ] what is a vertex? (location, junction, station, grid cell, user, city, meter, state of a puzzle)
# [ ] what is an edge? (direct road, track, move between neighbour cells, follows, signal range)
# [ ] give a concrete mini example (e.g. 5 neighbouring vertices with ALL edges between them), as the exam asks
# [ ] directed or undirected? One-way streets and follower relations are directed; two-way roads/tracks undirected
# [ ] could two vertices have parallel edges or self-loops? State that you assume a simple graph if not
# --- Weights ---
# [ ] what does the weight represent (distance, travel time, cost, signal loss, influence strength)?
# [ ] weights must be non-negative for Dijkstra (travel times and distances are); say so
# [ ] unweighted (all weights equal) -> BFS is enough; say it explicitly
# [ ] weight can be a combination (time plus transfer penalty); define it precisely
# --- Special structures ---
# [ ] grid/map: one vertex per walkable cell, edges to 4 (or 8) neighbours, walls = no vertex/edge
# [ ] 8-neighbourhood: diagonal move costs sqrt(2) (about 1.41) if straight costs 1
# [ ] line changes (metro): one vertex per (station, line), transfer edge between copies with the change time
# [ ] social network: vertex = user, edge u->v = v sees u's posts (direction matters); a cycle = possible endless reposting
# [ ] the graph may be disconnected: say what happens when the goal is unreachable
# --- State the consequences ---
# [ ] sparse or dense? -> choose adjacency list or matrix and justify with V and E
# [ ] which algorithm fits (BFS / Dijkstra / A* / MST / topological sort) and which feature of the graph decides it
# [ ] list assumptions explicitly (static map, no moving obstacles, non-negative weights, connected)
```

### Checklist: Breadth-first search (BFS) (`check-bfs`)

Aliases: checklist bfs, tjekliste bfs, check bfs, check breadth first search, tjekliste bredde først, bredde-først tjek

Notes: BFS = queue, level by level; shortest path ONLY in unweighted graphs.

```text
# --- Algorithm parts to write ---
# [ ] queue (FIFO) as the frontier; start vertex enqueued first
# [ ] visited[] array (or dist[] initialised to INFINITY), all false/INF at the start
# [ ] mark visited WHEN ENQUEUEING (not when dequeuing) so a vertex enters the queue at most once
# [ ] dist[source] = 0 and dist[v] = dist[u] + 1 when v is discovered from u
# [ ] prev[] / parent[] array set when v is discovered; path found by walking prev[] back from the target, then reversing
# [ ] the main loop: dequeue u, for each neighbour v not visited: mark, set dist/prev, enqueue
# --- What to state ---
# [ ] vertices are visited in order of increasing distance (number of edges) from the source
# [ ] finds shortest path by NUMBER OF EDGES; it is a weighted shortest path only if all weights are equal
# [ ] time O(V+E) with adjacency list; O(V^2) with adjacency matrix
# [ ] space O(V) for queue, visited, dist, prev (queue holds at most V vertices)
# [ ] unreachable vertices keep dist = INFINITY and are never visited (graph may be disconnected)
# [ ] one BFS from one source only covers its component; loop over all vertices to cover a disconnected graph
# [ ] works for directed and undirected graphs (undirected edges are followed in both directions)
# [ ] early exit for point-to-point: stop when the target is dequeued (or discovered); worst case still O(V+E)
# --- Presentation ---
# [ ] show the queue contents after each step and the visit order; state the neighbour order you use (e.g. alphabetical)
```

### Checklist: Depth-first search (DFS) (`check-dfs`)

Aliases: checklist dfs, tjekliste dfs, check dfs, check depth first search, tjekliste dybde først, dybde-først tjek

Notes: DFS = recursion or explicit stack; goes as deep as possible before backtracking; NOT a shortest-path algorithm.

```text
# --- Algorithm parts to write ---
# [ ] recursive version: dfs(u): mark visited[u], then call dfs(v) for each unvisited neighbour v
# [ ] or iterative version with an explicit stack (LIFO); state which one you use
# [ ] visited[] array, all false at the start; mark visited WHEN ENTERING the vertex (recursive) or when popped (iterative)
# [ ] iterative: marking only when pushing can change the visit order; stay consistent and say so
# [ ] outer loop over ALL vertices (if not visited, start dfs) so disconnected graphs are fully covered
# [ ] parent[] array if the tree/path is needed; start/finish times if needed (topological order, cycles)
# [ ] base case of the recursion: no unvisited neighbours left, return (backtrack)
# --- What to state ---
# [ ] time O(V+E) with adjacency list; O(V^2) with adjacency matrix
# [ ] space O(V): visited array plus recursion stack / explicit stack
# [ ] recursion depth up to V (a long path graph): risk of stack overflow for large V, use the iterative version
# [ ] DFS does NOT give shortest paths, not even in unweighted graphs (BFS does)
# [ ] visit order depends on the neighbour order: state the order you assume
# [ ] edge types in DFS: tree edge, back edge (to an ancestor, means a cycle), forward and cross edges (directed)
# [ ] works for directed and undirected graphs
# --- Presentation ---
# [ ] show visit order and the call stack (or stack contents) step by step, or number the vertices in the drawing
```

### Checklist: Traversal applications (components, cycles, topological sort, bipartite) (`check-graph-traversal-applications`)

Aliases: checklist graph applications, tjekliste graf anvendelser, check cycle detection, check topological sort, tjekliste topologisk sortering, check connected components, tjekliste cykel, check bipartite

Notes: Each application is a DFS/BFS variant: state the modification, the correctness idea and the complexity O(V+E).

```text
# --- Connected components ---
# [ ] loop over all vertices, start a BFS/DFS from each unvisited one; each start = one new component
# [ ] count components or label comp[v]; time O(V+E) in total (each vertex and edge handled once)
# [ ] directed graphs: weakly vs strongly connected are different notions (strong needs SCC algorithms)
# --- Cycle detection, undirected ---
# [ ] DFS: a cycle exists if a neighbour v is already visited and v is NOT the parent of u
# [ ] the edge back to the parent is not a cycle (A-B-A); this needs a simple graph (no parallel edges)
# [ ] alternative: a connected component with E >= V contains a cycle (a tree has exactly V-1 edges)
# [ ] run from every unvisited vertex (disconnected graph); time O(V+E)
# --- Cycle detection, directed ---
# [ ] DFS with a recursion-stack set (on-stack flag recStack[]) next to visited[]
# [ ] a cycle exists iff an edge leads to a vertex currently on the recursion stack (back edge)
# [ ] visited but NOT on the stack is a forward/cross edge, not a cycle; reset recStack[u] = false when leaving u
# [ ] outer loop over all vertices so disconnected parts are covered; time O(V+E) with list, O(V^2) with matrix
# --- Topological sort ---
# [ ] only defined for a DAG (directed acyclic graph); with a cycle there is no valid order, report it
# [ ] DFS version: push vertex on a stack when FINISHED, the reversed finishing order is the order
# [ ] Kahn version: repeatedly remove a vertex with in-degree 0; if fewer than V removed, a cycle exists
# [ ] the order is not unique; every edge u->v has u before v; time O(V+E)
# --- Bipartite check ---
# [ ] BFS/DFS two-colouring: neighbours get the opposite colour; a conflict means an odd cycle, so NOT bipartite
# [ ] bipartite iff no odd cycle; time O(V+E); run from every component
```

### Checklist: Shortest paths (problem and algorithm choice) (`check-shortest-path-general`)

Aliases: checklist shortest path, tjekliste korteste vej, check shortest path, check korteste vej, shortest path tjek, checklist pathfinding

Notes: First fix the problem variant and the weight assumptions, then the algorithm; always show how the path itself is recovered.

```text
# --- Define the problem ---
# [ ] which variant? single-source (one source to all), point-to-point (one source, one target), all-pairs
# [ ] distance = minimum sum of edge weights over all paths (path length in edges if unweighted)
# [ ] directed or undirected? weighted? are all weights non-negative? State it explicitly
# [ ] does a path always exist? Unreachable target: dist = INFINITY, report "no path"
# --- Choose the algorithm (and say why) ---
# [ ] unweighted (or all weights equal) -> BFS, O(V+E)
# [ ] non-negative weights -> Dijkstra, O((V+E) log V) with binary heap
# [ ] negative weights possible -> Bellman-Ford O(VE); Dijkstra is NOT correct with negative edges
# [ ] all pairs -> Floyd-Warshall O(V^3), or Dijkstra from every vertex O(V (V+E) log V)
# [ ] point-to-point with coordinates/heuristic -> A* (fewer expanded vertices)
# [ ] DAG -> relax edges in topological order, O(V+E), also works with negative weights
# --- Negative edges and cycles ---
# [ ] negative cycle (total weight < 0 reachable from source): shortest path is undefined, distances go to minus infinity
# [ ] Bellman-Ford detects it (a V-th round still relaxes); in an undirected graph one negative edge is already a negative cycle
# --- Answer parts ---
# [ ] dist[] array initialised to INFINITY, dist[source] = 0; relaxation: if dist[u]+w < dist[v] then update dist[v], prev[v]
# [ ] path reconstruction: follow prev[] from the target back to the source, then reverse
# [ ] give the path AND its total cost; state complexity in V and E, and space O(V)
# [ ] shortest path by weight is not the same as fewest edges (unless unweighted)
```

### Checklist: Dijkstra's algorithm (`check-dijkstra`)

Aliases: checklist dijkstra, tjekliste dijkstra, check dijkstra, dijkstra tjek, checklist priority queue shortest path

Notes: State non-negative weights, the greedy invariant, the queue type with its complexity, and show a trace table.

```text
# --- Preconditions to state ---
# [ ] ALL edge weights are non-negative (stated explicitly); with a negative edge Dijkstra can be wrong -> Bellman-Ford
# [ ] directed or undirected graph; source named; goal named if point-to-point
# --- Algorithm parts to write ---
# [ ] dist[] = INFINITY except dist[source] = 0; prev[] = UNDEFINED; visited/finalised set empty
# [ ] priority queue (min-heap) keyed by dist; extract the vertex u with the smallest tentative distance
# [ ] relaxation for each edge (u,v,w): if dist[u] + w < dist[v] then dist[v] = dist[u] + w, prev[v] = u, push/decrease v
# [ ] lazy deletion version: push (dist,v) again and skip popped entries with d > dist[v] (stale)
# [ ] or decrease-key version: update the key of v in the queue (needs a heap with positions)
# [ ] early stop for point-to-point: stop when the target is extracted; its dist is then final
# --- Correctness argument ---
# [ ] greedy invariant: when u is extracted, dist[u] is final (shortest), because every other path to u goes through
# [ ]   a vertex not yet finalised with distance >= dist[u] and weights >= 0 cannot make it shorter
# [ ] each vertex is finalised once; relaxing edges to already finalised vertices never improves them
# --- Complexity to state ---
# [ ] binary heap + adjacency list: O((V+E) log V), often written O(E log V); space O(V) (lazy: heap up to O(E))
# [ ] array/linear scan for the minimum + adjacency matrix: O(V^2), better for dense graphs
# [ ] Fibonacci heap O(E + V log V) (only mention as an extra)
# --- Presentation ---
# [ ] trace table: one row per step with the extracted vertex and dist/prev (visited) of every vertex
# [ ] state the tie-breaking rule when two vertices have the same distance (e.g. alphabetical)
# [ ] output the path via prev[] (reversed) and its total cost; unreachable vertices stay INFINITY
```

### Checklist: A* search (`check-a-star`)

Aliases: checklist a star, tjekliste a*, check a*, check astar, tjekliste heuristik, checklist heuristic, a-star tjek

Notes: A* = Dijkstra ordered by f = g + h; its optimality depends on the heuristic, so state its properties.

```text
# --- Definition ---
# [ ] g(n) = cost of the best known path from start to n; h(n) = estimated cost from n to the goal
# [ ] f(n) = g(n) + h(n); always expand the open vertex with the smallest f
# [ ] open set (priority queue of discovered, not yet expanded) and closed set (already expanded)
# [ ] when a better g is found for a vertex in open/closed, update g and parent (reopen if closed and h is inconsistent)
# [ ] stop when the goal is taken from the open set; reconstruct the path with the parent[] array
# --- Heuristic properties (must be stated) ---
# [ ] admissible: h(n) <= true cheapest cost from n to the goal (never overestimates), h(goal) = 0
# [ ] consistent (monotone): h(n) <= w(n,m) + h(m) for every edge; consistent implies admissible
# [ ] admissible -> A* returns an optimal path; consistent -> each vertex is expanded at most once
# [ ] h = 0 gives Dijkstra; a perfect h expands only the vertices on the path
# [ ] an overestimating h is faster but may return a non-optimal path
# --- Grid choices ---
# [ ] 4-neighbourhood, cost 1 per step: Manhattan distance |dx|+|dy| is admissible and consistent
# [ ] 8-neighbourhood, diagonal cost sqrt(2): octile distance; Euclidean also admissible; Manhattan would overestimate
# [ ] 8-neighbourhood, diagonal cost 1: Chebyshev distance max(|dx|,|dy|)
# [ ] heuristic must use the same cost scale as the edge weights (cost per cell, not just cell count)
# --- Complexity and comparison ---
# [ ] worst case as Dijkstra, O((V+E) log V) with a binary heap; can be exponential in the depth for a bad heuristic on trees
# [ ] in practice expands far fewer vertices than Dijkstra when h is informative; extra cost: computing h
# [ ] needs non-negative weights and a known goal (coordinates); no coordinates -> no good heuristic -> Dijkstra
# [ ] memory: the open and closed sets can hold O(V) vertices
```

### Checklist: Bellman-Ford and Floyd-Warshall (`check-bellman-ford-floyd`)

Aliases: checklist bellman ford, tjekliste bellman-ford, check floyd warshall, tjekliste floyd, check negative weights, tjekliste negative vægte, check all pairs

Notes: Use when edge weights may be negative (Bellman-Ford) or when all-pairs distances are needed (Floyd-Warshall).

```text
# --- Bellman-Ford ---
# [ ] single source; allows negative edge weights (directed); undirected negative edge = negative cycle
# [ ] init dist[] = INFINITY, dist[source] = 0, prev[] = UNDEFINED
# [ ] repeat V-1 rounds: relax EVERY edge (u,v,w): if dist[u]+w < dist[v] then update dist[v], prev[v]
# [ ] why V-1 rounds: a shortest simple path has at most V-1 edges; round i fixes paths with i edges
# [ ] negative-cycle check: one more round; if any edge still relaxes, a reachable negative cycle exists
# [ ] time O(V*E), space O(V); works on an edge list; can stop early if a round changes nothing
# [ ] state that Dijkstra is faster (O((V+E) log V)) but needs non-negative weights
# --- Floyd-Warshall ---
# [ ] all-pairs shortest paths; works with negative edges but NOT with negative cycles
# [ ] init D[i][j] = w(i,j), D[i][i] = 0, INFINITY if no edge (matrix representation)
# [ ] triple loop with k OUTERMOST: D[i][j] = min(D[i][j], D[i][k] + D[k][j]); k = allowed intermediate vertices
# [ ] time O(V^3), space O(V^2); negative cycle iff some D[i][i] < 0 afterwards
# [ ] path reconstruction: next[i][j] (or pred) matrix updated together with D
# [ ] alternative for sparse non-negative graphs: Dijkstra from every vertex, O(V (V+E) log V)
# --- Answer parts ---
# [ ] say which one and why (negative weights? single source or all pairs? graph size?)
# [ ] show the table (rows = rounds/k, columns = vertices) and the final path with its cost
```

### Checklist: Pathfinding on a grid / map (robots) (`check-pathfinding-grid`)

Aliases: checklist grid, tjekliste grid, check pathfinding, check robot, tjekliste robot, tjekliste stifinding, checklist robot navigation, check grid map

Notes: Exam 2026 pattern: model map as graph, matrix vs list, BFS vs Dijkstra vs A*, several goals.

```text
# --- Model ---
# [ ] vertex = free cell (or road junction); wall/obstacle cell = no vertex (or no edges to it)
# [ ] edges between neighbouring free cells: 4-neighbourhood (up/down/left/right) or 8 with diagonals; state which
# [ ] edge weight: 1 per step, or real distance/time; diagonal = sqrt(2) times a straight step (about 1.41)
# [ ] undirected unless one-way or slopes make costs differ by direction (then directed)
# [ ] grid is sparse: each vertex has at most 4 (or 8) neighbours, so E <= 4V -> adjacency list or compute neighbours on the fly
# [ ] a grid of n x m cells has V = n*m vertices; a matrix would need (n*m)^2 cells
# --- Algorithm ---
# [ ] uniform cost 1 (or all equal): BFS is already optimal, O(V+E) = O(V)
# [ ] different costs (terrain, roads, time): Dijkstra, non-negative weights
# [ ] known goal and coordinates: A* with a heuristic that matches the movement rule (Manhattan for 4, octile/Euclid for 8)
# [ ] the features of the map decide the choice: weighted?, goal known?, coordinates?, size
# --- Edge cases ---
# [ ] start == goal: path of length 0; start or goal inside a wall: no path
# [ ] goal unreachable (enclosed by walls): the search ends with an empty frontier, report "no path"
# [ ] several goals: run Dijkstra/BFS from the start to all goals (single source) and pick nearest-first;
# [ ]   visiting all goals is a travelling-salesman-like problem: a greedy nearest-goal tour is a heuristic, not optimal
# [ ] moving obstacles / other robots: the graph changes over time, replan or add time as a dimension (assumption!)
# [ ] output: the path as a list of cells and its total cost; draw it on the grid
```

### Checklist: Minimum spanning tree (MST) basics (`check-mst-general`)

Aliases: checklist mst, tjekliste mst, check minimum spanning tree, tjekliste mindste udspændende træ, check spanning tree, mst tjek

Notes: Definition, preconditions and properties that every MST answer should mention; Prim/Kruskal have their own checklists.

```text
# --- Definition and preconditions ---
# [ ] spanning tree = subgraph that contains ALL V vertices, is connected and acyclic, so exactly V-1 edges
# [ ] MST = spanning tree with minimum total edge weight (sum, not the longest path or any single path)
# [ ] graph must be undirected and connected; if disconnected only a minimum spanning FOREST exists (V - components edges)
# [ ] weights may be negative or zero; only their order matters (adding a constant to all weights keeps the MST)
# --- Properties to mention ---
# [ ] unique if all edge weights are distinct; with equal weights several MSTs may exist (same total weight)
# [ ] cut property: the cheapest edge crossing any cut belongs to some MST (justifies both Prim and Kruskal)
# [ ] cycle property: the heaviest edge of a cycle (if unique) is in no MST
# [ ] adding any non-tree edge to the MST creates exactly one cycle; removing a tree edge disconnects it
# [ ] the MST is NOT a shortest-path tree: paths between two vertices in the MST need not be shortest
# --- Algorithm choice ---
# [ ] Prim: grows one tree, O(E log V) with heap and list, O(V^2) with array and matrix (dense graphs)
# [ ] Kruskal: sort edges, union-find, O(E log E) = O(E log V) (sparse graphs, edge list)
# [ ] both are greedy and give the same total weight
# --- Answer parts ---
# [ ] list the chosen edges (V-1 of them), their total weight and the order they were added
# [ ] check: exactly V-1 edges, no cycle, all vertices included
# [ ] state the tie-breaking rule when weights are equal
```

### Checklist: Prim's algorithm (`check-prim`)

Aliases: checklist prim, tjekliste prim, check prim, prim tjek, check prims algorithm, tjekliste degree constrained prim

Notes: Prim: grow one tree from a start vertex, always adding the cheapest edge leaving the tree.

```text
# --- Algorithm parts to write ---
# [ ] start vertex (any vertex; MST weight is the same, the order differs); state it
# [ ] key[v] = cheapest known edge weight connecting v to the tree (INFINITY initially, key[start] = 0)
# [ ] parent[v] = tree vertex that gives key[v]; inTree[v] flag (visited)
# [ ] loop: pick the non-tree vertex u with the smallest key, add it (and edge parent[u]-u) to the tree
# [ ] update: for each edge (u,v,w) with v not in the tree and w < key[v]: key[v] = w, parent[v] = u
# [ ] compare with the edge weight w, NOT with key[u] + w (that would be Dijkstra)
# [ ] repeat until V vertices are in the tree (V-1 edges)
# --- Invariant and correctness ---
# [ ] invariant: the tree is a subset of some MST; the cheapest edge crossing the cut (tree, rest) is safe (cut property)
# --- Complexity ---
# [ ] binary heap + adjacency list: O(E log V); space O(V) (lazy: heap up to O(E))
# [ ] array scan for the minimum + adjacency matrix: O(V^2), preferable for dense graphs
# --- Special cases ---
# [ ] disconnected graph: stops with fewer than V vertices; Prim then spans one component only (restart for a forest)
# [ ] equal weights: tie-break rule stated (alphabetical, lowest index) and result may differ but total weight is equal
# [ ] degree-constrained (max degree k): skip an edge whose tree endpoint already has degree k; heuristic, may fail
# [ ]   keep degree[] counters, update them when an edge is added, and report failure if no vertex can be added
# --- Presentation ---
# [ ] table with one row per step: vertex added, edge used, keys of the remaining vertices
# [ ] give the order vertices were added, the edge list and the total weight
```

### Checklist: Kruskal's algorithm (`check-kruskal`)

Aliases: checklist kruskal, tjekliste kruskal, check kruskal, kruskal tjek, check kruskals algorithm

Notes: Kruskal: sort all edges, add the next cheapest edge unless it closes a cycle (union-find).

```text
# --- Algorithm parts to write ---
# [ ] sort all edges by weight, ascending (edge list representation)
# [ ] union-find / disjoint set with one set per vertex at the start (make-set)
# [ ] for each edge (u,v) in order: if find(u) != find(v) then add the edge to the MST and union(u,v)
# [ ] if find(u) == find(v) the edge would create a cycle: skip it
# [ ] stop when V-1 edges are chosen (early exit), otherwise when the edges run out
# --- Invariant and correctness ---
# [ ] the chosen edges form a forest that is part of some MST; each added edge is the cheapest edge leaving its component
# [ ] correctness by the cut property
# --- Complexity ---
# [ ] sorting O(E log E) = O(E log V) (since E <= V^2); union-find operations nearly O(1) amortised (alpha(V))
# [ ] total O(E log E); space O(V + E) for the edge list and union-find
# [ ] good for sparse graphs; Prim with array is better for dense graphs
# --- Special cases ---
# [ ] disconnected graph: ends with fewer than V-1 edges = minimum spanning forest (V - components edges)
# [ ] equal weights: order among ties stated; the total weight is the same for any tie order
# --- Presentation ---
# [ ] list sorted edges, mark each edge accepted/rejected (cycle) and show the components after each step
# [ ] give the final edge list, number of edges (V-1) and total weight
```

### Checklist: Union-find (disjoint set) (`check-union-find`)

Aliases: checklist union find, tjekliste union-find, check disjoint set, tjekliste disjunkte mængder, check union find, check dsu

Notes: Maintains a partition of vertices into sets; used by Kruskal and for connected components.

```text
# --- Structure ---
# [ ] parent[] array: parent[i] = i initially (every element is its own root/representative)
# [ ] each set is a tree; the root is the representative; rank[] or size[] kept for the roots
# --- Operations ---
# [ ] find(x): follow parent pointers up to the root; returns the representative
# [ ] path compression: after find, set parent of all visited nodes directly to the root (flattens the tree)
# [ ] union(x,y): rx = find(x), ry = find(y); if rx == ry do nothing (already same set)
# [ ] union by rank/size: attach the root of the smaller/lower tree under the other; update rank/size
# [ ] same set test: find(x) == find(y)
# --- Complexity to state ---
# [ ] without optimisations a tree can degenerate to a chain: find O(n)
# [ ] union by rank alone: find O(log n); path compression alone: amortised O(log n)
# [ ] both together: amortised O(alpha(n)) per operation, where alpha is the inverse Ackermann function (practically <= 4)
# [ ] space O(n); n operations in total about O(n * alpha(n))
# --- Use ---
# [ ] Kruskal: cycle test (same set = cycle); connected components; dynamic connectivity (only unions, no splits)
# [ ] cannot split a set (no deletion of edges)
```

### Checklist: Which graph algorithm? (decide and justify) (`check-graph-algorithm-choice`)

Aliases: checklist graph algorithm, tjekliste graf algoritme, check algorithm choice, vælg algoritme tjek, check which algorithm, tjekliste valg af algoritme

Notes: Examiners want the choice justified by properties of the graph, not just a name.

```text
# --- Questions that decide the algorithm ---
# [ ] what is asked: reachability, fewest edges, cheapest path, all pairs, cheapest connection of everything, ordering?
# [ ] weighted? negative weights? (non-negative: Dijkstra; negative: Bellman-Ford)
# [ ] single source, point-to-point or all-pairs?
# [ ] is a goal and a usable heuristic (coordinates) available? (A*)
# [ ] directed? acyclic? connected? sparse or dense? how large are V and E?
# --- Mapping (state the matching line) ---
# [ ] reachability, components, cycle detection -> DFS or BFS, O(V+E)
# [ ] fewest edges / unweighted shortest path -> BFS, O(V+E)
# [ ] cheapest path, weights >= 0 -> Dijkstra, O((V+E) log V)
# [ ] cheapest path with good heuristic and known goal -> A* (same worst case, usually far fewer vertices)
# [ ] negative weights, negative cycle detection -> Bellman-Ford, O(VE)
# [ ] all pairs, small or dense graph -> Floyd-Warshall, O(V^3)
# [ ] dependencies / scheduling on a DAG -> topological sort, O(V+E)
# [ ] cheapest network connecting all vertices (cables, pipes) -> MST with Prim or Kruskal; NOT shortest paths
# [ ] visit several goals cheaply -> Dijkstra repeatedly (nearest goal first), a heuristic for a TSP-like task
# --- Justify ---
# [ ] name the property of the graph that rules other algorithms in or out (e.g. weights are non-negative travel times)
# [ ] give the complexity of the chosen algorithm in V and E with the chosen representation
# [ ] list assumptions made (static graph, simple graph, connected, non-negative weights)
```

### Checklist: Drawing and presenting a graph answer (`check-draw-graph-answer`)

Aliases: checklist draw graph, tjekliste tegn graf, check drawing graph, check graph drawing, tjekliste tegning graf, check trace table, tjekliste sporingstabel

Notes: A strict grader only reads what is on the paper: label everything and show every step.

```text
# --- The drawing ---
# [ ] label every vertex (name or index) and every edge weight; draw arrowheads for directed edges
# [ ] draw ALL edges of the example (the exam asks for every direct connection between the chosen vertices)
# [ ] mark start S and goal G (or source) clearly
# [ ] mark the visit order (numbers next to the vertices) for BFS/DFS/Dijkstra
# [ ] highlight the final result: shortest path, MST edges, tree edges (thick line or colour), and say what it means
# [ ] keep the example small (about 5 vertices) but with a cycle/branch so the point of the algorithm shows
# --- The tables ---
# [ ] trace table per step: current vertex, queue/stack/priority queue contents, dist[] / key[] and prev[] / parent[]
# [ ] mark finalised vertices (visited / in tree) and show which entries changed in each step
# [ ] adjacency list or matrix drawn out if asked (rows/columns = vertices, symmetric for undirected)
# --- State explicitly ---
# [ ] the neighbour order and tie-breaking rule used (alphabetical, lowest index)
# [ ] the start vertex and the data structure used (queue, stack, min-heap)
# [ ] the final answer in words: path and cost, visit order, edge list and total weight
# [ ] complexity of the algorithm in V and E, and one sentence on why it is correct
# [ ] the check of the result: path starts at S and ends at G; MST has V-1 edges and no cycle
```

### Checklist: Cycle detection in a graph (`check-cycle-detection`)

Aliases: checklist cycle, tjekliste cyklus, check cycle detection, tjekliste kreds, check cycle, cyklus tjek

Notes: Different rules for directed and undirected graphs; exam 2024 Q2 and re-exam 2026 Q4d.

```text
# --- Definitions to state ---
# [ ] cycle = path of length >= 1 (undirected: >= 3 distinct vertices) returning to its start, no other vertex repeated
# [ ] assumptions: no self-loops, no parallel edges (else a trivial cycle exists; say how you treat them)
# --- Undirected graph ---
# [ ] DFS(u, parent): for each neighbour v: if v unvisited recurse with parent u; else if v != parent a cycle exists
# [ ] ignoring the parent matters: the edge back to the parent is the same edge, not a cycle
# [ ] shortcut: a component with E >= V has a cycle; a tree/forest has E = V - components
# --- Directed graph ---
# [ ] two arrays: visited[] and onStack[] (vertices of the current recursion path)
# [ ] edge to a vertex with onStack true = back edge = cycle; edge to visited but not onStack = no cycle
# [ ] set onStack[u] = true on entry and false on exit from u (the line that is easy to forget)
# [ ] alternative: Kahn's algorithm; fewer than V vertices removed means a cycle
# --- Coverage and cost ---
# [ ] outer loop over all vertices (disconnected graphs, or not all vertices reachable from vertex 0)
# [ ] time O(V+E) with list, O(V^2) with matrix; space O(V) (recursion depth up to V)
# [ ] what a cycle means in the model (e.g. endless reposting, deadlock, alternative route if a link is closed)
# [ ] test it on the drawing: show the visited/onStack state per step and the vertex where it stops
```

### Checklist: Topological sort (`check-topological-sort`)

Aliases: checklist topological sort, tjekliste topologisk sortering, check topological ordering, topologisk tjek, check kahn, check dag

Notes: Linear order of a DAG where every edge goes forward; two standard algorithms.

```text
# --- Definition and precondition ---
# [ ] topological order = ordering of all vertices so that for every edge u->v, u comes before v
# [ ] exists iff the graph is a DAG (directed and acyclic); undirected graphs have no topological order
# [ ] the order is generally not unique (state the tie-breaking if you list one)
# --- DFS version ---
# [ ] run DFS from every unvisited vertex; when a vertex is FINISHED (all neighbours done) push it on a stack/front of a list
# [ ] output = reverse finishing order (pop the stack); detect a cycle with the onStack flag and report failure
# --- Kahn's version ---
# [ ] compute in-degree[] for all vertices; queue all vertices with in-degree 0
# [ ] pop u, append to the order, decrement in-degree of each out-neighbour, enqueue those reaching 0
# [ ] if the order has fewer than V vertices, the graph has a cycle
# --- Complexity and use ---
# [ ] both O(V+E) with adjacency list; space O(V)
# [ ] uses: build order, course prerequisites, task scheduling; shortest paths on a DAG in O(V+E) afterwards
# [ ] present the result as a list and check every edge points forward
```

