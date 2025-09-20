# Data Structure Visual Diagrams

## Table of Contents
1. [Array Structures](#array-structures)
2. [Linked List Structures](#linked-list-structures)
3. [Stack and Queue Structures](#stack-and-queue-structures)
4. [Tree Structures](#tree-structures)
5. [Graph Structures](#graph-structures)
6. [Hash Table Structures](#hash-table-structures)
7. [Advanced Data Structures](#advanced-data-structures)

---

## Array Structures

### Static Array Layout
```
Memory Layout:
┌─────────────────────────────────────────────────────────┐
│  Array: [10, 20, 30, 40, 50]                          │
├─────┬─────┬─────┬─────┬─────┬─────────────────────────┤
│ 10  │ 20  │ 30  │ 40  │ 50  │   (unused memory)       │
├─────┼─────┼─────┼─────┼─────┼─────────────────────────┤
│  0  │  1  │  2  │  3  │  4  │          ...            │
└─────┴─────┴─────┴─────┴─────┴─────────────────────────┘
Indices:  0     1     2     3     4

Memory Addresses (example):
Base: 1000   1004   1008   1012   1016
Address = Base + (Index × Element_Size)
```

### Dynamic Array (List) Growth
```
Initial Capacity: 4
┌─────┬─────┬─────┬─────┐
│ 10  │ 20  │     │     │
└─────┴─────┴─────┴─────┘
Size: 2, Capacity: 4

After adding 30, 40:
┌─────┬─────┬─────┬─────┐
│ 10  │ 20  │ 30  │ 40  │
└─────┴─────┴─────┴─────┘
Size: 4, Capacity: 4 (Full!)

Adding 50 triggers resize (2x capacity):
┌─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐
│ 10  │ 20  │ 30  │ 40  │ 50  │     │     │     │
└─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘
Size: 5, Capacity: 8

Amortized O(1) insertion cost due to doubling strategy
```

### 2D Array Layout
```
2D Array: matrix[3][4]

Logical View:
      Col 0  Col 1  Col 2  Col 3
Row 0   1     2     3     4
Row 1   5     6     7     8
Row 2   9    10    11    12

Memory Layout (Row-major order):
┌───┬───┬───┬───┬───┬───┬───┬───┬───┬────┬────┬────┐
│ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │ 7 │ 8 │ 9 │ 10 │ 11 │ 12 │
└───┴───┴───┴───┴───┴───┴───┴───┴───┴────┴────┴────┘
Address = Base + (row × num_cols + col) × element_size

Access pattern for matrix[i][j]:
  Address = Base + (i × 4 + j) × sizeof(int)
```

---

## Linked List Structures

### Singly Linked List
```
Head → [Data|Next] → [Data|Next] → [Data|Next] → NULL
       ┌────┬────┐   ┌────┬────┐   ┌────┬────┐
       │ 10 │ •──┼──→│ 20 │ •──┼──→│ 30 │ ∅  │
       └────┴────┘   └────┴────┘   └────┴────┘
       Node 1        Node 2        Node 3

Memory (non-contiguous):
Node 1: Address 0x1000  [10, 0x2000]
Node 2: Address 0x2000  [20, 0x3000]
Node 3: Address 0x3000  [30, NULL]

Advantages: Dynamic size, efficient insertion/deletion at head
Disadvantages: No backward traversal, no random access
```

### Doubly Linked List
```
       NULL ← [Prev|Data|Next] ⇄ [Prev|Data|Next] ⇄ [Prev|Data|Next] → NULL
              ┌────┬────┬────┐   ┌────┬────┬────┐   ┌────┬────┬────┐
Head ────────→ │ ∅  │ 10 │ •──┼──→│ •  │ 20 │ •──┼──→│ •  │ 30 │ ∅  │ ←──── Tail
              └────┴────┴────┘   └─┼──┴────┴────┘   └─┼──┴────┴────┘
                     ↑               │                   │
                     └───────────────┘                   │
                     └───────────────────────────────────┘

Advantages: Bidirectional traversal, efficient insertion/deletion anywhere
Disadvantages: Extra memory for prev pointers
```

### Circular Linked List
```
       ┌─────────────────────────────────────────────┐
       │                                             │
       ▼                                             │
Head → [Data|Next] → [Data|Next] → [Data|Next] ──────┘
       ┌────┬────┐   ┌────┬────┐   ┌────┬────┐
       │ 10 │ •──┼──→│ 20 │ •──┼──→│ 30 │ •──┼─┐
       └────┴────┘   └────┴────┘   └────┴────┘ │
          ↑                                    │
          └────────────────────────────────────┘

Last node points back to first node
Useful for: Round-robin scheduling, circular buffers
```

### Skip List
```
Level 3:  Head ──────────────────────→ [30] ─────────→ NULL
Level 2:  Head ──────→ [10] ─────────→ [30] ─────────→ NULL
Level 1:  Head ──────→ [10] ──→ [20] ─→ [30] ──→ [40] ─→ NULL
Level 0:  Head ─→ [5] ─→ [10] ─→ [20] ─→ [30] ─→ [40] ─→ NULL

Each level is a sorted linked list
Higher levels skip more elements
Search: O(log n) average case
```

---

## Stack and Queue Structures

### Stack (LIFO - Last In, First Out)
```
Push/Pop operations happen at the TOP

Stack State Evolution:
Empty     After        After         After
Stack     push(10)     push(20)      push(30)
┌───┐     ┌───┐        ┌───┐         ┌───┐
│   │     │   │        │ 20│ ←Top    │ 30│ ←Top
│   │ →   │   │   →    ├───┤    →    ├───┤
│   │     │ 10│ ←Top   │ 10│         │ 20│
└───┘     └───┘        └───┘         ├───┤
                                     │ 10│
                                     └───┘

After pop():            After pop():
┌───┐                   ┌───┐
│ 20│ ←Top             │   │
├───┤                   │   │
│ 10│                   │ 10│ ←Top
└───┘                   └───┘

Applications: Function calls, undo operations, expression evaluation
```

### Queue (FIFO - First In, First Out)
```
Enqueue at REAR, Dequeue at FRONT

Queue State Evolution:
Empty      After         After         After
Queue      enqueue(10)   enqueue(20)   enqueue(30)
┌──────┐   ┌──────┐      ┌──────┐      ┌──────┐
│      │   │  10  │      │20│10 │      │30│20│10│
└──────┘   └──────┘      └──────┘      └─────────┘
           F=R=10        F=10,R=20     F=10,R=30

After dequeue():        After dequeue():
┌──────┐               ┌──────┐
│30│20 │               │  30  │
└──────┘               └──────┘
F=20,R=30             F=R=30

F=Front, R=Rear
Applications: Task scheduling, BFS, printer queues
```

### Circular Queue
```
Fixed-size array with wrap-around:

Initial: size=5, front=0, rear=0
┌───┬───┬───┬───┬───┐
│   │   │   │   │   │
└───┴───┴───┴───┴───┘
 0   1   2   3   4
 F,R

After enqueue(A,B,C):
┌───┬───┬───┬───┬───┐
│ A │ B │ C │   │   │
└───┴───┴───┴───┴───┘
 0   1   2   3   4
 F           R

After enqueue(D,E) and dequeue():
┌───┬───┬───┬───┬───┐
│   │ B │ C │ D │ E │
└───┴───┴───┴───┴───┘
 0   1   2   3   4
 R   F

Wrap-around: rear = (rear + 1) % size
```

### Priority Queue (Binary Heap)
```
Min-Heap Implementation:
         [1]
       /     \
     [2]     [3]
    /  \    /  \
  [4]  [5][6]  [7]

Array Representation: [1, 2, 3, 4, 5, 6, 7]
                       0  1  2  3  4  5  6

Parent of index i: (i-1)//2
Left child of i: 2*i + 1
Right child of i: 2*i + 2

Insert 0 (bubble up):
Step 1: Add to end     Step 2: Bubble up      Step 3: Bubble up
       [1]                    [1]                    [0]
      /   \                  /   \                  /   \
    [2]   [3]              [2]   [3]              [1]   [3]
   /  \   / \             /  \   / \             /  \   / \
 [4] [5][6][7]          [4] [5][6][7]          [4] [2][6][7]
 [0]                    [0]                    [5]
```

---

## Tree Structures

### Binary Tree
```
Complete Binary Tree:
           [A]           Level 0 (Root)
          /   \
        [B]   [C]        Level 1
       /  \   /  \
     [D] [E][F] [G]      Level 2

Properties:
- Each node has at most 2 children
- Height = log₂(n) for complete tree
- Can be implemented with arrays or linked nodes

Array Implementation: [A, B, C, D, E, F, G]
Index:                 0  1  2  3  4  5  6
Parent of i: (i-1)//2
Left child: 2*i + 1
Right child: 2*i + 2
```

### Binary Search Tree (BST)
```
BST Property: Left < Root < Right

           [15]
          /    \
        [10]   [20]
       /  \    /  \
     [8] [12][17][25]
    /
  [3]

Search for 12:
15 → 10 → 12 ✓ (3 steps)

Search in sorted array would be: O(log n) with binary search
Search in BST: O(log n) average, O(n) worst case (skewed tree)

Balanced BST (AVL/Red-Black): Guarantees O(log n) height
```

### AVL Tree (Self-Balancing BST)
```
Balance Factor = Height(Left) - Height(Right)
Valid values: -1, 0, 1

Unbalanced Tree (BF = 2):       After Right Rotation:
       [30] (BF=2)                    [20]
      /                              /    \
    [20]                          [10]   [30]
   /
 [10]

Rotation Cases:
1. Left-Left: Right rotation
2. Right-Right: Left rotation
3. Left-Right: Left then right rotation
4. Right-Left: Right then left rotation
```

### Trie (Prefix Tree)
```
Words: "cat", "car", "card", "care", "careful"

       Root
        |
       [c]
        |
       [a]
        |
       [r] ←── (end: "car")
      / \
    [d] [e]
    |    |
  (end: [f] ←── (end: "care")
  "card") |
         [u]
          |
         [l]
          |
        (end: "careful")

Each path from root to end-marker represents a word
Efficient for: autocomplete, spell checkers, word games
```

### B-Tree (Disk-Based Tree)
```
B-Tree of order 3 (min degree = 2):

                    [10│20]
                   /   |   \
               [5]   [15]   [25│30]
              /  \   /  \   /  |  \
           [1,2][7][12][17][22][27][35]

Properties:
- All leaves at same level
- Each node has k keys and k+1 children
- Used in databases and file systems
- Minimizes disk I/O operations
```

---

## Graph Structures

### Graph Representations

#### Adjacency Matrix
```
Graph:     A ── B
           |    |
           C ── D

Adjacency Matrix:
    A  B  C  D
A   0  1  1  0
B   1  0  0  1
C   1  0  0  1
D   0  1  1  0

Space: O(V²)
Edge lookup: O(1)
Good for: Dense graphs
```

#### Adjacency List
```
Same graph as above:

A: [B, C]
B: [A, D]
C: [A, D]
D: [B, C]

Space: O(V + E)
Edge lookup: O(degree)
Good for: Sparse graphs
```

#### Edge List
```
Same graph as above:

Edges: [(A,B), (A,C), (B,D), (C,D)]

Space: O(E)
Good for: Algorithms that process all edges
```

### Directed Graph (Digraph)
```
     A ──→ B
     ↓     ↓
     C ←── D

Adjacency List:
A: [B, C]
B: [D]
C: []
D: [C]

Adjacency Matrix:
    A  B  C  D
A   0  1  1  0
B   0  0  0  1
C   0  0  0  0
D   0  0  1  0
```

### Weighted Graph
```
       2
   A ─────→ B
   │    ╱   │
 4 │  ╱ 1   │ 3
   │╱       │
   C ─────→ D
       5

Adjacency List with weights:
A: [(B,2), (C,4)]
B: [(C,1), (D,3)]
C: [(D,5)]
D: []

Used in: Shortest path algorithms (Dijkstra, Floyd-Warshall)
```

### Graph Traversal Trees

#### BFS Tree
```
Original Graph:    BFS from A:    BFS Levels:
    A ── B             A           Level 0: A
   /│    │            / \          Level 1: B, C
  C │    D           B   C         Level 2: D
    └──── E         /     \       Level 3: E
                   D       E

Queue: A → [B,C] → [C,D] → [D,E] → [E] → []
```

#### DFS Tree
```
Original Graph:    DFS from A:    DFS Path:
    A ── B             A           A → B → D → E ← C
   /│    │             │
  C │    D             B           Stack: A → [A,B] → [A,B,D] →
    └──── E             │                 [A,B,D,E] → [A,C] → []
                        D
                        │
                        E
```

---

## Hash Table Structures

### Hash Table with Separate Chaining
```
Hash Function: h(key) = key % 7

Keys to insert: [10, 22, 31, 4, 15, 28, 17, 88, 59]

Table after all insertions:
┌─────┬────────────────────────┐
│  0  │ [28] → [88] → NULL     │
├─────┼────────────────────────┤
│  1  │ [15] → [22] → NULL     │
├─────┼────────────────────────┤
│  2  │ [31] → NULL            │
├─────┼────────────────────────┤
│  3  │ [10] → [17] → NULL     │
├─────┼────────────────────────┤
│  4  │ [4] → NULL             │
├─────┼────────────────────────┤
│  5  │ [59] → NULL            │
├─────┼────────────────────────┤
│  6  │ NULL                   │
└─────┴────────────────────────┘

Load Factor = 9/7 = 1.29
Average chain length = 1.29
```

### Hash Table with Open Addressing (Linear Probing)
```
Hash Function: h(key) = key % 7
Collision Resolution: Linear probing h'(key) = (h(key) + i) % 7

Inserting: 10, 22, 31, 4, 15, 28

Step-by-step insertion:
10: h(10) = 3 → Table[3] = 10
22: h(22) = 1 → Table[1] = 22
31: h(31) = 3 → collision! Try 4 → Table[4] = 31
4:  h(4) = 4  → collision! Try 5 → Table[5] = 4
15: h(15) = 1 → collision! Try 2 → Table[2] = 15
28: h(28) = 0 → Table[0] = 28

Final Table:
┌─────┬─────┐
│  0  │ 28  │
├─────┼─────┤
│  1  │ 22  │
├─────┼─────┤
│  2  │ 15  │
├─────┼─────┤
│  3  │ 10  │
├─────┼─────┤
│  4  │ 31  │
├─────┼─────┤
│  5  │ 4   │
├─────┼─────┤
│  6  │     │
└─────┴─────┘

Clustering: Keys 15, 22 not in optimal positions
```

### Hash Table with Quadratic Probing
```
Hash Function: h(key) = key % 7
Collision Resolution: h'(key) = (h(key) + i²) % 7

Same keys: 10, 22, 31, 4

10: h(10) = 3 → Table[3] = 10
22: h(22) = 1 → Table[1] = 22
31: h(31) = 3 → collision!
    Try (3 + 1²) % 7 = 4 → Table[4] = 31
4:  h(4) = 4 → collision!
    Try (4 + 1²) % 7 = 5 → Table[5] = 4

Reduces clustering compared to linear probing
```

---

## Advanced Data Structures

### Union-Find (Disjoint Set)
```
Initial sets: {1}, {2}, {3}, {4}, {5}

Array representation:
Index:  0  1  2  3  4  5
Parent: 0  1  2  3  4  5
Rank:   0  0  0  0  0  0

After Union(1,2):
         1
        /
       2

Parent: [0, 1, 1, 3, 4, 5]

After Union(3,4) and Union(1,3):
    1
   / \
  2   3
      |
      4

Parent: [0, 1, 1, 1, 3, 5]

Path compression during Find(4):
4 → 3 → 1, compress to 4 → 1
```

### Segment Tree
```
Array: [1, 3, 5, 7, 9, 11]
Sum Segment Tree:

                [36]
              /      \
          [9]           [27]
        /     \       /      \
     [4]     [5]   [16]     [11]
    /  \            /  \
  [1]  [3]        [7]  [9]

Each node stores sum of its range
Range queries: O(log n)
Updates: O(log n)
```

### Fenwick Tree (Binary Indexed Tree)
```
Array: [1, 3, 5, 7, 9, 11]
BIT:   [0, 1, 4, 5, 16, 9, 20]

BIT[i] = sum of elements from (i - 2^r + 1) to i
where r is position of last set bit in i

        1   3   5   7   9   11
BIT:    1   4   5  16   9   20
       /|  /|\   |  /|   |   /|\
      1 | 1 3|   5 1 3 5 7 9  1 3 5 7 9 11

Prefix sum and updates: O(log n)
```

### Red-Black Tree
```
Properties:
1. Every node is red or black
2. Root is black
3. All leaves (NIL) are black
4. Red nodes have black children
5. All paths from node to leaves have same number of black nodes

Example:
       [15]B
      /     \
   [10]R   [20]R
   /  \    /   \
 [8]B [12]B [17]B [25]B

B = Black, R = Red
Guarantees O(log n) operations
Self-balancing through rotations and recoloring
```

This comprehensive visual guide provides ASCII diagrams and detailed explanations of how different data structures are organized in memory and conceptually. These diagrams help understand the relationships between elements and the efficiency of various operations.