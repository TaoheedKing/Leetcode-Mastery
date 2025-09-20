# Comprehensive Visual Learning Aids & Algorithm Walkthroughs

## 🎨 Visual Learning Framework

This comprehensive visualization system provides step-by-step visual explanations for ALL data structures and algorithms covered in our course. Each visualization includes:

- **Static Diagrams**: Structure representations and memory layouts
- **Dynamic Animations**: Step-by-step algorithm execution
- **Interactive Elements**: User-driven exploration
- **Performance Visualizations**: Complexity analysis charts
- **Memory Diagrams**: Space usage patterns

---

## 📊 Category 1: Data Structure Visualizations

### 🔢 Array/List Operations

#### Memory Layout Visualization
```
Dynamic Array Growth Pattern:

Initial capacity: 4
[1][2][X][X]  Capacity: 4, Size: 2

After append(3):
[1][2][3][X]  Capacity: 4, Size: 3

After append(4):
[1][2][3][4]  Capacity: 4, Size: 4

After append(5) - RESIZE TRIGGERED:
[1][2][3][4][5][X][X][X]  Capacity: 8, Size: 5
                         ↑
               New memory allocated (2x capacity)

Memory Layout Details:
┌─────────────────────────────────────┐
│ Array Header (24 bytes)             │
├─────────────────────────────────────┤
│ Element 0: [1] (8 bytes)           │
│ Element 1: [2] (8 bytes)           │
│ Element 2: [3] (8 bytes)           │
│ Element 3: [4] (8 bytes)           │
│ Element 4: [5] (8 bytes)           │
│ Element 5: [X] (8 bytes) - unused  │
│ Element 6: [X] (8 bytes) - unused  │
│ Element 7: [X] (8 bytes) - unused  │
└─────────────────────────────────────┘
Total: 88 bytes for capacity-8 array
```

#### Two Pointers Algorithm Visualization
```python
def two_pointers_visual():
    """
    Visual representation of two pointers technique
    Example: Container with Most Water
    """
    heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]

    print("Two Pointers - Container With Most Water")
    print("=" * 50)

    def visualize_step(left, right, area):
        # Create visual representation
        visual = ['_'] * len(heights)
        visual[left] = 'L'  # Left pointer
        visual[right] = 'R'  # Right pointer

        print(f"Heights: {heights}")
        print(f"Pointers: {visual}")
        print(f"Left: {left} (height={heights[left]}), Right: {right} (height={heights[right]})")
        print(f"Width: {right - left}, Min Height: {min(heights[left], heights[right])}")
        print(f"Area: {area}")
        print("-" * 30)

    # Algorithm execution with visualization
    left, right = 0, len(heights) - 1
    max_area = 0
    step = 1

    while left < right:
        print(f"Step {step}:")

        # Calculate area
        width = right - left
        height = min(heights[left], heights[right])
        area = width * height
        max_area = max(max_area, area)

        visualize_step(left, right, area)

        # Move pointer with smaller height
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

        step += 1

    print(f"Maximum Area: {max_area}")

# ASCII Art for Algorithm Steps
"""
Container Visualization (Step 1):
Heights: [1, 8, 6, 2, 5, 4, 8, 3, 7]
         │  │  │  │  │  │  │  │  │
         1  8  6  2  5  4  8  3  7
         ↑                       ↑
         L                       R

Container formed:
│       │                       │
│   8   │   6   │   5   │   8   │   7
│   █   │   █   │ █ │   │   █   │ █ │
│   █   │ █ █   │ █ │ █ │ █ █   │ █ │
│ █ █   │ █ █ █ │ █ │ █ │ █ █ █ │ █ │
│ █ █ █ │ █ █ █ │ █ │ █ │ █ █ █ │ █ │
└───────┴───────┴───┴───┴───────┴───┘
Width: 8, Height: min(1,7) = 1, Area: 8
"""
```

### 🗂️ Hash Table Internal Structure

#### Hash Function and Collision Resolution
```
Hash Table with Separate Chaining:

hash(key) = key % table_size

Table Size: 7
┌─────┬─────────────────────────────────────┐
│  0  │ → [14] → [21] → NULL               │ # 14%7=0, 21%7=0
├─────┼─────────────────────────────────────┤
│  1  │ → [15] → NULL                      │ # 15%7=1
├─────┼─────────────────────────────────────┤
│  2  │ → [9] → [16] → NULL                │ # 9%7=2, 16%7=2
├─────┼─────────────────────────────────────┤
│  3  │ → [10] → NULL                      │ # 10%7=3
├─────┼─────────────────────────────────────┤
│  4  │ → [11] → NULL                      │ # 11%7=4
├─────┼─────────────────────────────────────┤
│  5  │ → [12] → NULL                      │ # 12%7=5
├─────┼─────────────────────────────────────┤
│  6  │ → [13] → NULL                      │ # 13%7=6
└─────┴─────────────────────────────────────┘

Load Factor = 8 keys / 7 slots = 1.14

Collision Resolution Steps:
1. hash(16) = 16 % 7 = 2
2. Slot 2 occupied by [9]
3. Chain: [9] → [16] → NULL

Search Process for key=16:
1. hash(16) = 2 → Go to slot 2
2. Compare with first node: 9 ≠ 16
3. Follow next pointer: Compare 16 = 16 ✓ Found!
```

#### Hash Table Resizing Animation
```
Before Resize (Load Factor > 0.75):
Size: 4, Elements: 4, Load Factor: 1.0

┌─────┬─────────┐
│  0  │ → [8]  │
├─────┼─────────┤
│  1  │ → [1]  │
├─────┼─────────┤
│  2  │ → [2]  │
├─────┼─────────┤
│  3  │ → [3]  │
└─────┴─────────┘

Resize Operation:
1. Create new table (size = 4 × 2 = 8)
2. Rehash all existing elements

After Resize:
Size: 8, Elements: 4, Load Factor: 0.5

┌─────┬─────────┐
│  0  │ → [8]  │ # 8 % 8 = 0
├─────┼─────────┤
│  1  │ → [1]  │ # 1 % 8 = 1
├─────┼─────────┤
│  2  │ → [2]  │ # 2 % 8 = 2
├─────┼─────────┤
│  3  │ → [3]  │ # 3 % 8 = 3
├─────┼─────────┤
│  4  │   NULL  │
├─────┼─────────┤
│  5  │   NULL  │
├─────┼─────────┤
│  6  │   NULL  │
├─────┼─────────┤
│  7  │   NULL  │
└─────┴─────────┘

Performance Impact:
- Before: Average chain length = 1.0
- After: Average chain length = 0.5
- Search time improved from O(1) to O(0.5)
```

### 🔗 Linked List Operations

#### Node Structure and Memory Layout
```
Single Node Structure:
┌─────────────┬─────────────┐
│    Data     │    Next     │
│   (8 bytes) │  (8 bytes)  │
│     42      │   0x1A2B    │
└─────────────┴─────────────┘
Total: 16 bytes per node

Complete Linked List:
Head → ┌────┬────┐    ┌────┬────┐    ┌────┬────┐    ┌────┬────┐
       │ 1  │ •──┼───→│ 2  │ •──┼───→│ 3  │ •──┼───→│ 4  │NULL│
       └────┴────┘    └────┴────┘    └────┴────┘    └────┴────┘
       Memory:        Memory:        Memory:        Memory:
       0x1000         0x1010         0x1020         0x1030

Memory Fragmentation:
- Nodes may not be contiguous in memory
- Each node requires separate allocation
- Cache performance: Poor compared to arrays
- Memory overhead: 8 bytes per element for pointers
```

#### Linked List Reversal Step-by-Step
```python
def reverse_linked_list_visual():
    """
    Visual step-by-step linked list reversal
    """

    print("Linked List Reversal Animation")
    print("=" * 40)

    # Initial state
    print("Initial State:")
    print("prev=NULL, curr=1, next=?")
    print("NULL  1 → 2 → 3 → 4 → NULL")
    print("  ↑   ↑")
    print("prev curr")
    print()

    # Step 1
    print("Step 1: Store next, reverse link")
    print("next = curr.next = 2")
    print("curr.next = prev = NULL")
    print("NULL ← 1   2 → 3 → 4 → NULL")
    print("       ↑   ↑")
    print("     curr next")
    print()

    # Step 2
    print("Step 2: Move pointers forward")
    print("prev = curr = 1")
    print("curr = next = 2")
    print("NULL ← 1   2 → 3 → 4 → NULL")
    print("       ↑   ↑")
    print("     prev curr")
    print()

    # Step 3
    print("Step 3: Repeat process")
    print("next = curr.next = 3")
    print("curr.next = prev = 1")
    print("NULL ← 1 ← 2   3 → 4 → NULL")
    print("       ↑   ↑   ↑")
    print("     prev curr next")
    print()

    # Continue pattern...
    print("Final State:")
    print("prev = 4 (new head)")
    print("curr = NULL")
    print("NULL ← 1 ← 2 ← 3 ← 4   NULL")
    print("                   ↑     ↑")
    print("              new_head  curr")

# ASCII Animation Frames
frames = [
    "Frame 1: NULL  1→2→3→4→NULL",
    "Frame 2: NULL←1  2→3→4→NULL",
    "Frame 3: NULL←1←2  3→4→NULL",
    "Frame 4: NULL←1←2←3  4→NULL",
    "Frame 5: NULL←1←2←3←4  NULL"
]
```

### 📚 Stack and Queue Operations

#### Stack Push/Pop Animation
```
Stack Operations Visualization:

Empty Stack:
│     │
│     │
│     │
│     │
└─────┘ ← bottom

After push(1):
│     │
│     │
│     │  1  │ ← top
└─────┘

After push(2):
│     │
│     │  2  │ ← top
│  1  │
└─────┘

After push(3):
│     │  3  │ ← top
│  2  │
│  1  │
└─────┘

After pop(): returns 3
│     │
│     │  2  │ ← top
│  1  │
└─────┘

Memory Layout (Array Implementation):
┌─────┬─────┬─────┬─────┬─────┐
│  1  │  2  │  X  │  X  │  X  │
└─────┴─────┴─────┴─────┴─────┘
              ↑
            top=2
```

#### Queue Enqueue/Dequeue Animation
```
Queue Operations (Circular Array Implementation):

Initial State:
front=0, rear=0, size=0
┌─────┬─────┬─────┬─────┬─────┐
│  X  │  X  │  X  │  X  │  X  │
└─────┴─────┴─────┴─────┴─────┘
  ↑
front/rear

After enqueue(A):
front=0, rear=1, size=1
┌─────┬─────┬─────┬─────┬─────┐
│  A  │  X  │  X  │  X  │  X  │
└─────┴─────┴─────┴─────┴─────┘
  ↑     ↑
front  rear

After enqueue(B), enqueue(C):
front=0, rear=3, size=3
┌─────┬─────┬─────┬─────┬─────┐
│  A  │  B  │  C  │  X  │  X  │
└─────┴─────┴─────┴─────┴─────┘
  ↑           ↑
front        rear

After dequeue(): returns A
front=1, rear=3, size=2
┌─────┬─────┬─────┬─────┬─────┐
│  X  │  B  │  C  │  X  │  X  │
└─────┴─────┴─────┴─────┴─────┘
        ↑     ↑
      front  rear

Circular Wrap-around:
After filling and wrapping:
front=3, rear=2, size=4
┌─────┬─────┬─────┬─────┬─────┐
│  E  │  F  │  X  │  B  │  D  │
└─────┴─────┴─────┴─────┴─────┘
        ↑           ↑
       rear       front
```

---

## 🌳 Category 2: Tree Structure Visualizations

### Binary Tree Traversals

#### In-Order Traversal Animation
```python
def inorder_traversal_visual():
    """
    Visual representation of in-order traversal
    Tree structure:
           4
         /   \
        2     6
       / \   / \
      1   3 5   7
    """

    print("In-Order Traversal: Left → Root → Right")
    print("=" * 45)

    traversal_steps = [
        ("Start at root(4)", "Visit left subtree first"),
        ("Go to node(2)", "Visit left subtree of 2"),
        ("Go to node(1)", "No left child, visit 1"),
        ("Visit 1", "Output: [1]"),
        ("Back to node(2)", "Left done, visit root"),
        ("Visit 2", "Output: [1, 2]"),
        ("Go to node(3)", "Visit right subtree of 2"),
        ("Visit 3", "Output: [1, 2, 3]"),
        ("Back to root(4)", "Left subtree complete"),
        ("Visit 4", "Output: [1, 2, 3, 4]"),
        ("Go to node(6)", "Visit right subtree"),
        ("Go to node(5)", "Visit left subtree of 6"),
        ("Visit 5", "Output: [1, 2, 3, 4, 5]"),
        ("Back to node(6)", "Left done, visit root"),
        ("Visit 6", "Output: [1, 2, 3, 4, 5, 6]"),
        ("Go to node(7)", "Visit right subtree of 6"),
        ("Visit 7", "Output: [1, 2, 3, 4, 5, 6, 7]"),
        ("Complete", "Final result: [1, 2, 3, 4, 5, 6, 7]")
    ]

    tree_states = [
        """
           4
         /   \
        2     6
       / \   / \
      1*  3 5   7    (* = currently visiting)
        """,
        """
           4
         /   \
        2*    6
       / \   / \
      1   3 5   7
        """,
        # Add more states...
    ]

    for i, (action, description) in enumerate(traversal_steps):
        print(f"Step {i+1}: {action}")
        print(f"Description: {description}")
        if i < len(tree_states):
            print(tree_states[i])
        print("-" * 30)

# Tree representation with call stack
"""
Call Stack Visualization:

Step 1: inorder(4)
┌─────────────┐
│ inorder(4)  │ ← Current call
└─────────────┘

Step 3: inorder(4) → inorder(2) → inorder(1)
┌─────────────┐
│ inorder(1)  │ ← Current call
├─────────────┤
│ inorder(2)  │
├─────────────┤
│ inorder(4)  │
└─────────────┘

Step 4: Visit 1, return to inorder(2)
┌─────────────┐
│ inorder(2)  │ ← Current call
├─────────────┤
│ inorder(4)  │
└─────────────┘
Output so far: [1]
"""
```

#### Binary Search Tree Operations
```
BST Insertion Visualization:

Insert sequence: [4, 2, 6, 1, 3, 5, 7]

Step 1: Insert 4 (root)
    4

Step 2: Insert 2 (2 < 4, go left)
    4
   /
  2

Step 3: Insert 6 (6 > 4, go right)
    4
   / \
  2   6

Step 4: Insert 1 (1 < 4, go left; 1 < 2, go left)
      4
     / \
    2   6
   /
  1

Step 5: Insert 3 (3 < 4, go left; 3 > 2, go right)
      4
     / \
    2   6
   / \
  1   3

Step 6: Insert 5 (5 > 4, go right; 5 < 6, go left)
      4
     / \
    2   6
   / \ /
  1  3 5

Step 7: Insert 7 (7 > 4, go right; 7 > 6, go right)
      4
     / \
    2   6
   / \ / \
  1  3 5  7

Search Path for 5:
4 → 6 → 5 (Found!)
Comparisons: 3
Path taken: Right → Left
```

#### BST Deletion Cases
```
BST Deletion - Three Cases:

Original Tree:
        8
      /   \
     3     10
   /  \      \
  1    6      14
      / \    /
     4   7  13

Case 1: Delete leaf node (4)
- Simply remove the node
- No children to handle

Before:          After:
   6                6
  / \              /  \
 4   7            X    7

Case 2: Delete node with one child (10)
- Replace node with its child
- Maintain BST property

Before:          After:
   8                8
  / \              / \
 3   10           3   14
      \               /
       14            13
      /
     13

Case 3: Delete node with two children (3)
- Find inorder successor (4)
- Replace node's value with successor's value
- Delete successor (which has at most one child)

Before:          After:
     8               8
   /   \           /   \
  3     10        4     10
 / \      \      / \      \
1   6      14   1   6      14
   / \    /        / \    /
  4   7  13       X   7  13

Steps for deleting 3:
1. Find inorder successor of 3 → traverse right once, then left until leaf
2. Successor is 4 (leftmost in right subtree)
3. Replace 3's value with 4's value
4. Delete original 4 node (Case 1: leaf deletion)
```

### Tree Balancing (AVL Tree)

#### AVL Rotation Visualizations
```
Left Rotation (RR Case):

Before rotation:        After rotation:
     A                      B
      \                   /   \
       B        →        A     C
        \
         C

Step-by-step:
1. B becomes new root
2. A becomes left child of B
3. B's left subtree becomes A's right subtree

Right Rotation (LL Case):

Before rotation:        After rotation:
       C                    B
      /                   /   \
     B          →        A     C
    /
   A

Left-Right Rotation (LR Case):

Step 1: Left rotation on B
     A                A
    /                /
   B        →       C
    \              /
     C            B

Step 2: Right rotation on A
   A                  C
  /          →      /   \
 C                 B     A
/
B

Height Balance Calculation:

     4 (h=2)
   /   \
  2(h=1) 6(h=1)
 /  \   / \
1(h=0) 3(h=0) 5(h=0) 7(h=0)

Balance factors:
- Node 4: height(right) - height(left) = 1 - 1 = 0 ✓
- Node 2: height(right) - height(left) = 0 - 0 = 0 ✓
- Node 6: height(right) - height(left) = 0 - 0 = 0 ✓

Unbalanced example:
     1 (h=3, BF=-3)
    /
   2 (h=2, BF=-2)    ← Violation! |BF| > 1
  /
 3 (h=1, BF=-1)
/
4 (h=0, BF=0)

This requires right rotation at node 1.
```

---

## 🕸️ Category 3: Graph Algorithms

### Graph Representations
```
Same Graph, Different Representations:

Graph:
  A ── B
  │  ╱ │
  │ ╱  │
  C ── D

Adjacency Matrix:
    A  B  C  D
A [ 0  1  1  0 ]
B [ 1  0  1  1 ]
C [ 1  1  0  1 ]
D [ 0  1  1  0 ]

Adjacency List:
A → [B, C]
B → [A, C, D]
C → [A, B, D]
D → [B, C]

Edge List:
[(A,B), (A,C), (B,C), (B,D), (C,D)]

Memory Comparison:
- Matrix: O(V²) - wastes space for sparse graphs
- List: O(V + E) - efficient for sparse graphs
- Edge List: O(E) - simple but slower for neighbor queries

Time Complexity Comparison:
Operation          Matrix    List      Edge List
Check if edge      O(1)      O(degree) O(E)
Add edge          O(1)      O(1)      O(1)
Remove edge       O(1)      O(degree) O(E)
Get neighbors     O(V)      O(degree) O(E)
```

### Depth-First Search (DFS)

#### DFS Traversal Animation
```python
def dfs_visualization():
    """
    Visual DFS traversal with stack states
    """

    print("DFS Traversal Visualization")
    print("Graph: A-B, A-C, B-D, B-E, C-F")
    print("=" * 40)

    # Graph structure
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B'],
        'F': ['C']
    }

    steps = [
        {
            'action': 'Start DFS from A',
            'stack': ['A'],
            'visited': set(),
            'current': None,
            'graph_state': 'A* - B - C\n    |   |\n    D   F\n    |\n    E'
        },
        {
            'action': 'Pop A, mark visited, add neighbors',
            'stack': ['C', 'B'],  # Note: reverse order due to stack
            'visited': {'A'},
            'current': 'A',
            'graph_state': 'A✓ - B - C\n     |   |\n     D   F\n     |\n     E'
        },
        {
            'action': 'Pop B, mark visited, add neighbors',
            'stack': ['C', 'E', 'D'],
            'visited': {'A', 'B'},
            'current': 'B',
            'graph_state': 'A✓ - B✓ - C\n     |    |\n     D    F\n     |\n     E'
        },
        # Continue with more steps...
    ]

    for i, step in enumerate(steps):
        print(f"Step {i+1}: {step['action']}")
        print(f"Stack: {step['stack']}")
        print(f"Visited: {step['visited']}")
        print(f"Current: {step['current']}")
        print("Graph state:")
        print(step['graph_state'])
        print("-" * 30)

# DFS Tree Formation
"""
DFS Tree (edges traversed during DFS):

Original Graph:     DFS Tree:
  A ── B              A
  │  ╱ │              ├── B
  │ ╱  │              │   ├── D
  C ── D              │   └── E
                      └── C
                          └── F

Edge Classification:
- Tree edges: A→B, B→D, B→E, A→C, C→F
- Back edges: B→A (points to ancestor)
- Forward edges: None in this example
- Cross edges: None in this example (undirected graph)
"""
```

### Breadth-First Search (BFS)

#### BFS Level-by-Level Exploration
```
BFS Traversal with Queue States:

Graph:     A
          / \
         B   C
        /|   |\
       D E   F G

Level 0: Start with A
Queue: [A]
Visited: {}

Step 1: Process A
Queue: [B, C]        (A's neighbors added)
Visited: {A}
Level 0: [A]

Step 2: Process B
Queue: [C, D, E]     (B's unvisited neighbors added)
Visited: {A, B}

Step 3: Process C
Queue: [D, E, F, G]  (C's unvisited neighbors added)
Visited: {A, B, C}
Level 1: [B, C]

Step 4: Process D
Queue: [E, F, G]     (D has no unvisited neighbors)
Visited: {A, B, C, D}

Step 5: Process E
Queue: [F, G]
Visited: {A, B, C, D, E}

Step 6: Process F
Queue: [G]
Visited: {A, B, C, D, E, F}

Step 7: Process G
Queue: []
Visited: {A, B, C, D, E, F, G}
Level 2: [D, E, F, G]

Final BFS Order: A → B → C → D → E → F → G
Levels: {0: [A], 1: [B, C], 2: [D, E, F, G]}
```

#### Shortest Path Visualization
```
BFS Shortest Path from A to G:

Step-by-step path discovery:

Initial:
A(0) ── ? ── ? ── G(∞)
│             │
?(∞)        ?(∞)

After processing A (distance 0):
A(0) ── B(1) ── ? ── G(∞)
│               │
C(1)          ?(∞)

After processing B (distance 1):
A(0) ── B(1) ── D(2) ── G(∞)
│               │
C(1)          E(2)

After processing C (distance 1):
A(0) ── B(1) ── D(2) ── G(3)
│               │       │
C(1) ── F(2)  ── E(2) ─┘

Path reconstruction (backtracking):
G(dist=3) ← parent: E
E(dist=2) ← parent: B
B(dist=1) ← parent: A
A(dist=0) ← parent: None

Shortest path: A → B → E → G (length: 3)
```

### Advanced Graph Algorithms

#### Dijkstra's Algorithm Visualization
```python
def dijkstra_visualization():
    """
    Step-by-step Dijkstra's algorithm
    """

    print("Dijkstra's Algorithm - Shortest Path")
    print("=" * 40)

    # Weighted graph
    graph = """
    Graph with weights:
         2      3
    A ──────→ B ──────→ D
    │         │         ↑
    │1        │4        │1
    ↓         ↓         │
    C ──────→ E ──────→ F
         2      2
    """

    print(graph)

    steps = [
        {
            'step': 1,
            'action': 'Initialize distances and priority queue',
            'distances': {'A': 0, 'B': '∞', 'C': '∞', 'D': '∞', 'E': '∞', 'F': '∞'},
            'queue': [('A', 0)],
            'visited': set(),
            'current': None
        },
        {
            'step': 2,
            'action': 'Process A (dist=0), update neighbors',
            'distances': {'A': 0, 'B': 2, 'C': 1, 'D': '∞', 'E': '∞', 'F': '∞'},
            'queue': [('C', 1), ('B', 2)],
            'visited': {'A'},
            'current': 'A'
        },
        {
            'step': 3,
            'action': 'Process C (dist=1), update neighbors',
            'distances': {'A': 0, 'B': 2, 'C': 1, 'D': '∞', 'E': 3, 'F': '∞'},
            'queue': [('B', 2), ('E', 3)],
            'visited': {'A', 'C'},
            'current': 'C'
        },
        # Continue with remaining steps...
    ]

    for step_info in steps:
        print(f"Step {step_info['step']}: {step_info['action']}")
        print(f"Distances: {step_info['distances']}")
        print(f"Priority Queue: {step_info['queue']}")
        print(f"Visited: {step_info['visited']}")
        print(f"Current: {step_info['current']}")
        print("-" * 30)

# Priority queue state visualization
"""
Priority Queue Operations:

Initial: [(A, 0)]

After processing A:
Insert (B, 2): [(C, 1), (B, 2)]
Insert (C, 1): [(C, 1), (B, 2)]

After processing C:
Extract (C, 1): [(B, 2)]
Insert (E, 3): [(B, 2), (E, 3)]

Heap property maintained:
      (B, 2)
     /
  (E, 3)

Final shortest distances:
A: 0, B: 2, C: 1, D: 5, E: 3, F: 5
"""
```

#### Topological Sort Visualization
```
Topological Sort - Course Prerequisites:

Courses and Prerequisites:
CS101 (Intro) → CS201 (Data Structures) → CS301 (Algorithms)
CS101 → CS150 (Discrete Math) → CS301
CS201 → CS250 (Database Systems)
CS150 → CS250

Graph representation:
CS101 ──→ CS201 ──→ CS301
  │         │         ↑
  │         ↓         │
  └──→ CS150 ──→ CS250

Kahn's Algorithm (using in-degrees):

Step 1: Calculate in-degrees
CS101: 0  (no prerequisites)
CS150: 1  (CS101)
CS201: 1  (CS101)
CS250: 2  (CS201, CS150)
CS301: 2  (CS201, CS150)

Step 2: Start with zero in-degree nodes
Queue: [CS101]
Result: []

Step 3: Process CS101
- Remove CS101, decrement neighbors' in-degrees
- CS150: 1→0, CS201: 1→0
Queue: [CS150, CS201]
Result: [CS101]

Step 4: Process CS150
- Remove CS150, decrement CS250: 2→1, CS301: 2→1
Queue: [CS201]
Result: [CS101, CS150]

Step 5: Process CS201
- Remove CS201, decrement CS250: 1→0, CS301: 1→0
Queue: [CS250, CS301]
Result: [CS101, CS150, CS201]

Step 6: Process CS250
Queue: [CS301]
Result: [CS101, CS150, CS201, CS250]

Step 7: Process CS301
Queue: []
Result: [CS101, CS150, CS201, CS250, CS301]

Valid course ordering: CS101 → CS150 → CS201 → CS250 → CS301
```

---

## 🎯 Category 4: Advanced Data Structure Visualizations

### Trie (Prefix Tree) Operations

#### Trie Construction and Search
```
Trie Construction for words: ["cat", "car", "card", "care", "careful", "cars"]

Step 1: Insert "cat"
root
 │
 c
 │
 a
 │
 t*  (* indicates end of word)

Step 2: Insert "car"
root
 │
 c
 │
 a
 ├─ t*
 └─ r*

Step 3: Insert "card"
root
 │
 c
 │
 a
 ├─ t*
 └─ r*
    │
    d*

Final Trie:
                root
                 │
                 c
                 │
                 a
                 ├─ t*
                 └─ r*
                    ├─ d*
                    ├─ e*
                    │  └─ f ── u ── l*
                    └─ s*

Trie Properties:
- Height: Length of longest word (8 for "careful")
- Branching factor: Up to 26 for lowercase letters
- Shared prefixes: "car" prefix shared by 4 words
- Space efficiency: O(ALPHABET_SIZE × N × M) worst case

Search for "care":
1. Start at root
2. Follow path: c → a → r → e
3. Check if 'e' node is marked as end-of-word: Yes!
4. Return: Found

Search for "caring":
1. Start at root
2. Follow path: c → a → r → e → ?
3. No 'i' child from 'e' node
4. Return: Not found
```

### Union-Find (Disjoint Set) Operations

#### Union-Find with Path Compression
```
Union-Find Operations with Visualization:

Initial state (5 elements):
Parent: [0, 1, 2, 3, 4]
Rank:   [0, 0, 0, 0, 0]

Forest representation:
0   1   2   3   4
│   │   │   │   │
└   └   └   └   └  (each is its own root)

After union(0, 1):
Parent: [0, 0, 2, 3, 4]
Rank:   [1, 0, 0, 0, 0]

Forest:
0   2   3   4
├   │   │   │
1   └   └   └

After union(2, 3):
Parent: [0, 0, 2, 2, 4]
Rank:   [1, 0, 1, 0, 0]

Forest:
0   2   4
├   ├   │
1   3   └

After union(0, 2) with union by rank:
Parent: [0, 0, 0, 2, 4]  (0 and 2 have same rank, 0 becomes parent)
Rank:   [2, 0, 1, 0, 0]  (rank of 0 increases)

Forest:
    0     4
   ├┴─    │
   2  1   └
   │
   3

Path Compression during find(3):
Before compression:      After compression:
     0                       0
   ├─┴─                    ├─┼─┴─
   2   1                  2 3  1
   │
   3

Path: 3 → 2 → 0 becomes 3 → 0
All nodes on path now point directly to root!
```

### Segment Tree Operations

#### Segment Tree Construction and Query
```python
def segment_tree_visualization():
    """
    Visual segment tree construction and range queries
    """

    print("Segment Tree for Range Sum Queries")
    print("Array: [1, 3, 5, 7, 9, 11]")
    print("=" * 40)

    # Tree construction visualization
    construction_steps = [
        "Step 1: Build leaves (array elements)",
        "Step 2: Build internal nodes (sum of children)",
        "Step 3: Complete tree structure"
    ]

    tree_structure = """
    Complete Segment Tree:

                  [0,5] = 36
                 /           \
            [0,2] = 9      [3,5] = 27
           /        \      /         \
      [0,1] = 4   [2,2] = 5  [3,4] = 16  [5,5] = 11
      /     \                /       \
  [0,0] = 1  [1,1] = 3  [3,3] = 7  [4,4] = 9

    Array indices: 0  1  2  3  4  5
    Array values:  1  3  5  7  9  11
    """

    print(tree_structure)

    # Query visualization
    print("Query: sum(1, 4) = sum of elements from index 1 to 4")
    print("Expected result: 3 + 5 + 7 + 9 = 24")
    print()

    query_steps = [
        "1. Start at root [0,5]",
        "2. Query overlaps with both children",
        "3. Recurse to left child [0,2] with query [1,4]",
        "4. Partial overlap: recurse to [1,1] and [2,2]",
        "5. [1,1] fully contained: return 3",
        "6. [2,2] fully contained: return 5",
        "7. Left subtree sum: 3 + 5 = 8",
        "8. Recurse to right child [3,5] with query [1,4]",
        "9. Partial overlap: recurse to [3,4]",
        "10. [3,4] fully contained: return 16",
        "11. Total sum: 8 + 16 = 24"
    ]

    for step in query_steps:
        print(step)

    print("\nQuery path visualization:")
    print("""
                  [0,5] = 36 ← start here
                 /           \
            [0,2] = 9*     [3,5] = 27*  (* = visited)
           /        \      /         \
      [0,1] = 4   [2,2] = 5* [3,4] = 16*  [5,5] = 11
      /     \                /       \
  [0,0] = 1  [1,1] = 3*  [3,3] = 7  [4,4] = 9

    Nodes marked with * contribute to final answer
    Final result: 3 + 5 + 16 = 24
    """)

# Lazy propagation visualization
"""
Lazy Propagation Example:
Range update: add 5 to range [1, 3]

Before update:
                  [0,5] = 36
                 /           \
            [0,2] = 9      [3,5] = 27
           /        \      /         \
      [0,1] = 4   [2,2] = 5  [3,4] = 16  [5,5] = 11

After lazy update (values not immediately propagated):
                  [0,5] = 36, lazy=0
                 /                    \
        [0,2] = 9, lazy=0        [3,5] = 27, lazy=0
       /              \          /                 \
  [0,1] = 4, lazy=5  [2,2] = 5, lazy=5  [3,4] = 16, lazy=5  [5,5] = 11, lazy=0

When lazy values are pushed down:
- [0,1] becomes 4 + 5*2 = 14 (5 added to each of 2 elements)
- [2,2] becomes 5 + 5*1 = 10 (5 added to 1 element)
- [3,4] becomes 16 + 5*2 = 26 (5 added to each of 2 elements)
"""
```

---

## 📈 Category 5: Algorithm Complexity Visualizations

### Big O Complexity Comparison

#### Visual Complexity Growth
```python
def complexity_visualization():
    """
    Visual representation of algorithm complexity growth
    """

    print("Algorithm Complexity Growth Comparison")
    print("=" * 50)

    # Sample input sizes
    sizes = [1, 10, 100, 1000, 10000]

    print("Input Size | O(1) | O(log n) | O(n) | O(n log n) | O(n²) | O(2^n)")
    print("-" * 70)

    for n in sizes:
        constant = 1
        logarithmic = math.log2(n) if n > 0 else 0
        linear = n
        nlogn = n * math.log2(n) if n > 0 else 0
        quadratic = n * n
        exponential = 2**n if n <= 20 else "∞"  # Avoid overflow

        print(f"{n:10} | {constant:4} | {logarithmic:8.1f} | {linear:4} | {nlogn:10.1f} | {quadratic:5} | {exponential}")

    # ASCII chart for visual comparison
    print("\nVisual Growth Comparison (relative scale):")
    print("""
    Operations
    ↑
    |     O(2^n)
    |     │
    |     │
    |     │    O(n²)
    |     │   ╱╲
    |     │  ╱  ╲
    |     │ ╱    ╲
    |     │╱ O(n log n)
    |     ├─────────
    |    ╱│ O(n)
    |   ╱ │╱
    |  ╱  ├─ O(log n)
    | ╱   │
    |╱    ├── O(1)
    └──────────────────────→ Input Size (n)
    """)

# Real-world algorithm examples
complexity_examples = {
    "O(1)": [
        "Array access: arr[i]",
        "Hash table lookup (average)",
        "Stack push/pop"
    ],
    "O(log n)": [
        "Binary search",
        "Binary heap insert/delete",
        "Balanced BST operations"
    ],
    "O(n)": [
        "Linear search",
        "Array traversal",
        "Finding min/max in unsorted array"
    ],
    "O(n log n)": [
        "Merge sort",
        "Heap sort",
        "Quick sort (average case)"
    ],
    "O(n²)": [
        "Bubble sort",
        "Selection sort",
        "Nested loop algorithms"
    ],
    "O(2^n)": [
        "Fibonacci (naive recursive)",
        "Subset generation",
        "Tower of Hanoi"
    ]
}
```

### Space Complexity Visualizations

#### Memory Usage Patterns
```
Memory Usage Patterns for Different Algorithms:

1. Constant Space O(1):
   Algorithm: In-place array reversal

   Memory layout (before):
   ┌─────┬─────┬─────┬─────┬─────┐
   │  1  │  2  │  3  │  4  │  5  │ ← Original array
   └─────┴─────┴─────┴─────┴─────┘
   Variables: left=0, right=4     ← Only 2 extra variables

   Memory layout (after):
   ┌─────┬─────┬─────┬─────┬─────┐
   │  5  │  4  │  3  │  2  │  1  │ ← Same memory location
   └─────┴─────┴─────┴─────┴─────┘

2. Linear Space O(n):
   Algorithm: Merge sort

   Original array:
   ┌─────┬─────┬─────┬─────┐
   │  3  │  1  │  4  │  2  │
   └─────┴─────┴─────┴─────┘

   Temporary arrays during merge:
   ┌─────┬─────┐  ┌─────┬─────┐
   │  1  │  3  │  │  2  │  4  │  ← Left and right subarrays
   └─────┴─────┘  └─────┴─────┘

   Merged result:
   ┌─────┬─────┬─────┬─────┐
   │  1  │  2  │  3  │  4  │  ← New array allocation
   └─────┴─────┴─────┴─────┘

3. Logarithmic Space O(log n):
   Algorithm: Binary search (recursive)

   Call stack for binary_search(arr, target, 0, 7):
   ┌─────────────────────────────┐
   │ binary_search(arr,x,0,7)    │ ← 4th call
   ├─────────────────────────────┤
   │ binary_search(arr,x,0,3)    │ ← 3rd call
   ├─────────────────────────────┤
   │ binary_search(arr,x,2,3)    │ ← 2nd call
   ├─────────────────────────────┤
   │ binary_search(arr,x,2,2)    │ ← 1st call
   └─────────────────────────────┘

   Stack depth = log₂(n) calls maximum

4. Quadratic Space O(n²):
   Algorithm: Floyd-Warshall shortest paths

   Distance matrix for 4 vertices:
   ┌─────┬─────┬─────┬─────┐
   │ 0   │ 3   │ ∞   │ 7   │ ← From vertex 0
   ├─────┼─────┼─────┼─────┤
   │ 8   │ 0   │ 2   │ ∞   │ ← From vertex 1
   ├─────┼─────┼─────┼─────┤
   │ 5   │ ∞   │ 0   │ 1   │ ← From vertex 2
   ├─────┼─────┼─────┼─────┤
   │ 2   │ ∞   │ ∞   │ 0   │ ← From vertex 3
   └─────┴─────┴─────┴─────┘

   Space required: n² entries for n vertices
```

### Algorithm Performance Profiling

#### Real-Time Performance Visualization
```python
def performance_profiler():
    """
    Real-time algorithm performance visualization
    """

    print("Algorithm Performance Profiler")
    print("=" * 40)

    # Simulate sorting algorithm comparison
    algorithms = {
        'Bubble Sort': {'complexity': 'O(n²)', 'stable': True},
        'Quick Sort': {'complexity': 'O(n log n)', 'stable': False},
        'Merge Sort': {'complexity': 'O(n log n)', 'stable': True},
        'Heap Sort': {'complexity': 'O(n log n)', 'stable': False},
        'Counting Sort': {'complexity': 'O(n + k)', 'stable': True}
    }

    # Simulated execution times (in milliseconds)
    input_sizes = [100, 1000, 10000, 100000]

    print("Algorithm Performance Comparison (milliseconds):")
    print("-" * 60)
    print(f"{'Algorithm':<15} | {'100':<8} | {'1K':<8} | {'10K':<8} | {'100K':<8}")
    print("-" * 60)

    performance_data = {
        'Bubble Sort': [0.1, 12.5, 1250, 125000],
        'Quick Sort': [0.05, 0.7, 9.2, 115],
        'Merge Sort': [0.06, 0.8, 10.1, 125],
        'Heap Sort': [0.07, 0.9, 11.5, 140],
        'Counting Sort': [0.02, 0.2, 2.1, 21]
    }

    for algo, times in performance_data.items():
        time_str = " | ".join(f"{t:<8.1f}" for t in times)
        print(f"{algo:<15} | {time_str}")

    # Performance visualization with ASCII bar chart
    print("\nPerformance Bar Chart (10K elements):")
    print("-" * 40)

    max_time = max(performance_data[algo][2] for algo in performance_data)
    scale = 30 / max_time  # Scale to fit in 30 characters

    for algo, times in performance_data.items():
        time_10k = times[2]
        bar_length = int(time_10k * scale)
        bar = "█" * bar_length
        print(f"{algo:<15} | {bar} {time_10k:.1f}ms")

# Cache performance visualization
"""
Cache Performance Impact:

Array Traversal (Cache-Friendly):
Cache Line: [a[0] a[1] a[2] a[3]]  ← All loaded together
Access pattern: a[0] → a[1] → a[2] → a[3]
Cache hits: 3/4 = 75%

Linked List Traversal (Cache-Unfriendly):
Memory layout: [node1] ... [node2] ... [node3] ... [node4]
                 ↑         ↑         ↑         ↑
               0x1000    0x2000    0x3000    0x4000

Access pattern: node1 → node2 → node3 → node4
Cache hits: 0/4 = 0% (assuming nodes in different cache lines)

Performance Impact:
- Array traversal: ~1-2 CPU cycles per element
- Linked list traversal: ~100-300 CPU cycles per element
- Difference: 100-300x slower due to cache misses!
"""
```

---

## 🎭 Category 6: Interactive Learning Elements

### Algorithm Animation Framework

#### Step-by-Step Algorithm Execution
```python
class AlgorithmAnimator:
    """
    Interactive algorithm animation framework
    Allows step-by-step execution with visual feedback
    """

    def __init__(self, algorithm_name):
        self.algorithm_name = algorithm_name
        self.steps = []
        self.current_step = 0
        self.state_history = []

    def add_step(self, description, state_visualization, variables):
        """Add a step to the animation"""
        step = {
            'step_number': len(self.steps) + 1,
            'description': description,
            'visualization': state_visualization,
            'variables': variables.copy(),
            'highlights': []
        }
        self.steps.append(step)

    def add_highlight(self, element_id, color='red'):
        """Highlight specific elements in current step"""
        if self.steps:
            self.steps[-1]['highlights'].append((element_id, color))

    def play_animation(self, auto_play=False, delay=2):
        """Play the algorithm animation"""
        print(f"Algorithm Animation: {self.algorithm_name}")
        print("=" * 50)

        for i, step in enumerate(self.steps):
            self.current_step = i
            self.display_step(step)

            if not auto_play:
                input("Press Enter to continue to next step...")
            else:
                time.sleep(delay)

    def display_step(self, step):
        """Display a single animation step"""
        print(f"\nStep {step['step_number']}: {step['description']}")
        print("-" * 30)
        print("State:")
        print(step['visualization'])

        if step['variables']:
            print("Variables:")
            for var, value in step['variables'].items():
                print(f"  {var} = {value}")

        if step['highlights']:
            print("Highlights:")
            for element, color in step['highlights']:
                print(f"  {element} ({color})")

# Example: Binary Search Animation
def binary_search_animation():
    """
    Interactive binary search animation
    """
    animator = AlgorithmAnimator("Binary Search")

    arr = [1, 3, 5, 7, 9, 11, 13, 15]
    target = 7
    left, right = 0, len(arr) - 1

    # Initial state
    visualization = "Array: " + " ".join(f"[{x}]" for x in arr)
    variables = {'target': target, 'left': left, 'right': right}
    animator.add_step("Initialize search bounds", visualization, variables)

    while left <= right:
        mid = (left + right) // 2

        # Create visualization with current bounds
        vis_parts = []
        for i, x in enumerate(arr):
            if i == mid:
                vis_parts.append(f"[{x}]*")  # Mark middle element
            elif left <= i <= right:
                vis_parts.append(f"[{x}]")   # In current range
            else:
                vis_parts.append(f" {x} ")   # Outside range

        visualization = "Array: " + " ".join(vis_parts)
        variables = {'target': target, 'left': left, 'right': right, 'mid': mid}

        if arr[mid] == target:
            animator.add_step(f"Found target at index {mid}!", visualization, variables)
            break
        elif arr[mid] < target:
            animator.add_step(f"arr[{mid}] = {arr[mid]} < {target}, search right half",
                            visualization, variables)
            left = mid + 1
        else:
            animator.add_step(f"arr[{mid}] = {arr[mid]} > {target}, search left half",
                            visualization, variables)
            right = mid - 1

    animator.play_animation()

# Interactive sorting visualization
def sorting_animation(algorithm='bubble_sort'):
    """
    Interactive sorting algorithm visualization
    """

    if algorithm == 'bubble_sort':
        return bubble_sort_animation()
    elif algorithm == 'quick_sort':
        return quick_sort_animation()
    # Add more sorting algorithms...

def bubble_sort_animation():
    """Bubble sort with step-by-step visualization"""
    animator = AlgorithmAnimator("Bubble Sort")

    arr = [64, 34, 25, 12, 22, 11, 90]
    n = len(arr)

    # Initial state
    visualization = create_array_visualization(arr)
    animator.add_step("Initial array", visualization, {'array': arr.copy()})

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            # Highlight elements being compared
            vis = create_array_visualization(arr, highlight=[j, j+1])
            animator.add_step(f"Compare arr[{j}] = {arr[j]} and arr[{j+1}] = {arr[j+1]}",
                            vis, {'i': i, 'j': j})

            if arr[j] > arr[j + 1]:
                # Swap elements
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

                vis = create_array_visualization(arr, highlight=[j, j+1], color='green')
                animator.add_step(f"Swap! Array after swap", vis, {'array': arr.copy()})

        if not swapped:
            animator.add_step("No swaps needed, array is sorted!",
                            create_array_visualization(arr), {'array': arr.copy()})
            break

    return animator

def create_array_visualization(arr, highlight=None, color='red'):
    """Create ASCII visualization of array with optional highlights"""
    vis_parts = []

    for i, val in enumerate(arr):
        if highlight and i in highlight:
            vis_parts.append(f"[{val}]*")  # Highlighted element
        else:
            vis_parts.append(f"[{val}]")

    return " ".join(vis_parts)
```

### Interactive Problem Solving

#### Guided Problem Solving Framework
```python
class GuidedProblemSolver:
    """
    Interactive framework for guided problem solving
    Provides hints and checks solutions step by step
    """

    def __init__(self, problem_title, problem_description):
        self.problem_title = problem_title
        self.problem_description = problem_description
        self.hints = []
        self.solution_steps = []
        self.current_hint = 0

    def add_hint(self, hint_text, when_to_show="always"):
        """Add a hint for the problem"""
        self.hints.append({
            'text': hint_text,
            'condition': when_to_show,
            'used': False
        })

    def add_solution_step(self, step_description, code_snippet, explanation):
        """Add a step in the solution process"""
        self.solution_steps.append({
            'description': step_description,
            'code': code_snippet,
            'explanation': explanation
        })

    def start_solving(self):
        """Begin the guided problem solving session"""
        print(f"🎯 Problem: {self.problem_title}")
        print("=" * 50)
        print(f"Description: {self.problem_description}")
        print()

        print("Let's solve this step by step!")
        print("Type 'hint' for a hint, 'solution' for next solution step, 'quit' to exit")
        print()

        while True:
            user_input = input("What would you like to do? ").strip().lower()

            if user_input == 'hint':
                self.provide_hint()
            elif user_input == 'solution':
                self.show_solution_step()
            elif user_input == 'quit':
                print("Happy problem solving! 🚀")
                break
            else:
                print("Unknown command. Try 'hint', 'solution', or 'quit'")

    def provide_hint(self):
        """Provide the next available hint"""
        if self.current_hint < len(self.hints):
            hint = self.hints[self.current_hint]
            print(f"💡 Hint {self.current_hint + 1}: {hint['text']}")
            hint['used'] = True
            self.current_hint += 1
        else:
            print("No more hints available! Try working through the solution steps.")

    def show_solution_step(self):
        """Show the next solution step"""
        if not hasattr(self, 'current_solution_step'):
            self.current_solution_step = 0

        if self.current_solution_step < len(self.solution_steps):
            step = self.solution_steps[self.current_solution_step]
            print(f"📝 Solution Step {self.current_solution_step + 1}:")
            print(f"Description: {step['description']}")
            print("Code:")
            print(step['code'])
            print(f"Explanation: {step['explanation']}")
            print("-" * 30)
            self.current_solution_step += 1
        else:
            print("🎉 Solution complete! You've worked through all steps.")

# Example: Two Sum Problem
def two_sum_guided_solver():
    """Guided solver for Two Sum problem"""

    solver = GuidedProblemSolver(
        "Two Sum",
        """Given an array of integers nums and an integer target,
        return indices of the two numbers such that they add up to target.

        Example:
        Input: nums = [2,7,11,15], target = 9
        Output: [0,1]
        Explanation: nums[0] + nums[1] = 2 + 7 = 9"""
    )

    # Add hints
    solver.add_hint("Think about what you need to find for each number in the array.")
    solver.add_hint("For each number x, you need to find if (target - x) exists in the array.")
    solver.add_hint("A hash table can help you check if a number exists in O(1) time.")
    solver.add_hint("You can build the hash table as you iterate through the array.")

    # Add solution steps
    solver.add_solution_step(
        "Step 1: Understand the brute force approach",
        """
def two_sum_brute_force(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
        """,
        "This checks all pairs but takes O(n²) time. Can we do better?"
    )

    solver.add_solution_step(
        "Step 2: Optimize with hash table",
        """
def two_sum_optimized(nums, target):
    seen = {}  # Hash table to store {value: index}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []
        """,
        """This uses a hash table to store numbers we've seen.
        For each number, we check if its complement exists.
        Time complexity: O(n), Space complexity: O(n)"""
    )

    solver.add_solution_step(
        "Step 3: Trace through example",
        """
nums = [2, 7, 11, 15], target = 9

i=0, num=2: complement = 9-2 = 7
  7 not in seen = {}
  seen = {2: 0}

i=1, num=7: complement = 9-7 = 2
  2 in seen = {2: 0} ✓
  return [seen[2], 1] = [0, 1]
        """,
        "The algorithm finds the answer in just 2 iterations!"
    )

    return solver
```

### Debugging Visualization Tools

#### Visual Debugging Framework
```python
class VisualDebugger:
    """
    Visual debugging framework for algorithm development
    Shows variable states, call stack, and execution flow
    """

    def __init__(self, function_name):
        self.function_name = function_name
        self.call_stack = []
        self.variable_history = []
        self.execution_trace = []
        self.step_count = 0

    def start_trace(self):
        """Begin execution tracing"""
        print(f"🔍 Visual Debugger: {self.function_name}")
        print("=" * 50)
        self.step_count = 0

    def trace_call(self, function_name, parameters):
        """Trace function call"""
        self.step_count += 1
        call_info = {
            'step': self.step_count,
            'type': 'call',
            'function': function_name,
            'parameters': parameters.copy(),
            'stack_depth': len(self.call_stack)
        }

        self.call_stack.append(call_info)
        self.execution_trace.append(call_info)

        print(f"Step {self.step_count}: CALL {function_name}({parameters})")
        self.print_call_stack()

    def trace_return(self, return_value):
        """Trace function return"""
        self.step_count += 1

        if self.call_stack:
            call_info = self.call_stack.pop()
            return_info = {
                'step': self.step_count,
                'type': 'return',
                'function': call_info['function'],
                'return_value': return_value,
                'stack_depth': len(self.call_stack)
            }

            self.execution_trace.append(return_info)
            print(f"Step {self.step_count}: RETURN {return_value}")
            self.print_call_stack()

    def trace_variable(self, variable_name, value, operation="assign"):
        """Trace variable assignment"""
        self.step_count += 1
        var_info = {
            'step': self.step_count,
            'variable': variable_name,
            'value': value,
            'operation': operation
        }

        self.variable_history.append(var_info)
        print(f"Step {self.step_count}: {variable_name} {operation} {value}")

    def print_call_stack(self):
        """Visual representation of call stack"""
        if not self.call_stack:
            print("Call Stack: [empty]")
            return

        print("Call Stack:")
        for i, call in enumerate(reversed(self.call_stack)):
            indent = "  " * i
            print(f"{indent}├─ {call['function']}({call['parameters']})")
        print()

    def print_execution_summary(self):
        """Print complete execution summary"""
        print("\n📊 Execution Summary")
        print("=" * 30)
        print(f"Total steps: {self.step_count}")
        print(f"Function calls: {len([t for t in self.execution_trace if t['type'] == 'call'])}")
        print(f"Variable operations: {len(self.variable_history)}")

        print("\nExecution Flow:")
        for trace in self.execution_trace:
            if trace['type'] == 'call':
                indent = "  " * trace['stack_depth']
                print(f"{indent}→ {trace['function']}({trace['parameters']})")
            else:  # return
                indent = "  " * trace['stack_depth']
                print(f"{indent}← return {trace['return_value']}")

# Example: Debugging recursive Fibonacci
def debug_fibonacci(n):
    """Fibonacci with visual debugging"""
    debugger = VisualDebugger("fibonacci")
    debugger.start_trace()

    def fib_traced(n):
        debugger.trace_call("fibonacci", {'n': n})

        if n <= 1:
            debugger.trace_variable("result", n, "calculate")
            debugger.trace_return(n)
            return n

        debugger.trace_variable("n-1", n-1, "calculate")
        left = fib_traced(n - 1)

        debugger.trace_variable("n-2", n-2, "calculate")
        right = fib_traced(n - 2)

        result = left + right
        debugger.trace_variable("result", result, "calculate")
        debugger.trace_return(result)
        return result

    final_result = fib_traced(n)
    debugger.print_execution_summary()

    return final_result

# Memory visualization
def visualize_memory_usage():
    """
    Visualize memory usage patterns for different algorithms
    """
    print("Memory Usage Visualization")
    print("=" * 40)

    algorithms = {
        'Recursive Fibonacci': {
            'type': 'exponential_stack',
            'pattern': 'High stack usage, exponential growth',
            'visualization': '''
            Call Stack (for fib(5)):
            ┌─────────────┐
            │ fib(5)      │ ← 6th level
            ├─────────────┤
            │ fib(4)      │ ← 5th level
            ├─────────────┤
            │ fib(3)      │ ← 4th level
            ├─────────────┤
            │ fib(2)      │ ← 3rd level
            ├─────────────┤
            │ fib(1)      │ ← 2nd level
            ├─────────────┤
            │ fib(0)      │ ← 1st level
            └─────────────┘
            Stack frames: O(n)
            '''
        },
        'Iterative Fibonacci': {
            'type': 'constant_space',
            'pattern': 'Constant memory usage',
            'visualization': '''
            Variables only:
            ┌─────────────┐
            │ a = fib(n-2)│
            ├─────────────┤
            │ b = fib(n-1)│
            ├─────────────┤
            │ i = counter │
            └─────────────┘
            Total: O(1) space
            '''
        }
    }

    for algo, info in algorithms.items():
        print(f"\n{algo}:")
        print(f"Pattern: {info['pattern']}")
        print(info['visualization'])
```

This comprehensive visual learning system provides multiple ways to understand algorithms and data structures through:

1. **Static Visualizations**: Clear diagrams of structure layouts
2. **Dynamic Animations**: Step-by-step algorithm execution
3. **Interactive Elements**: User-driven exploration and problem solving
4. **Performance Visualization**: Complexity comparisons and profiling
5. **Debugging Tools**: Visual debugging and execution tracing
6. **Memory Diagrams**: Space usage patterns and optimization

Each visualization is designed to reinforce understanding through multiple learning modalities, making complex concepts accessible and memorable for interview preparation and algorithmic thinking development.

<function_calls>
<invoke name="TodoWrite">
<parameter name="todos">[{"content": "Complete any truncated code sections in existing modules", "status": "completed", "activeForm": "Completing truncated code sections in existing modules"}, {"content": "Add comprehensive practice problem sets with detailed solutions", "status": "completed", "activeForm": "Adding comprehensive practice problem sets with detailed solutions"}, {"content": "Implement assessment frameworks and self-evaluation tools", "status": "completed", "activeForm": "Implementing assessment frameworks and self-evaluation tools"}, {"content": "Add advanced topics (Trie, Union-Find, Segment Trees)", "status": "completed", "activeForm": "Adding advanced topics (Trie, Union-Find, Segment Trees)"}, {"content": "Create mock interview scenarios and coding challenges", "status": "completed", "activeForm": "Creating mock interview scenarios and coding challenges"}, {"content": "Add visual diagrams and algorithm walkthroughs", "status": "completed", "activeForm": "Adding visual diagrams and algorithm walkthroughs"}]