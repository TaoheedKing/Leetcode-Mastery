# Advanced Data Structures - Practice Problems

## 🔗 LINKED LISTS (25 Problems)

### Foundation Level

**P106: Reverse Linked List**
- **LeetCode**: #206
- **Difficulty**: Easy+
- **Pattern**: Iterative Pointer Manipulation
- **Companies**: Google, Amazon, Facebook, Microsoft
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Linked List Basics, Pointer Manipulation
- **Industry Applications**: Data Structure Reversals, Undo Operations
- **Visual Elements**: Pointer reversal animation, node connection changes
- **Follow-ups**: Reverse Linked List II, Reverse Nodes in k-Group
- **Learning Objectives**: Pointer manipulation, iterative vs recursive thinking
- **Code Template**:
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head):
    """
    Visual Process:
    1. Three pointers: prev, current, next
    2. Reverse the link for current node
    3. Move all pointers forward
    4. Visualize pointer movement and link reversal
    """
    prev = None
    current = head

    while current:
        next_node = current.next  # Store next
        current.next = prev       # Reverse link
        prev = current           # Move prev forward
        current = next_node      # Move current forward

    return prev  # prev is new head

# Recursive approach
def reverse_list_recursive(head):
    """
    Visual Process:
    1. Recursive call reaches end of list
    2. Reverse links during backtracking
    3. Return new head from deepest call
    4. Visualize call stack and link reversal
    """
    if not head or not head.next:
        return head

    new_head = reverse_list_recursive(head.next)
    head.next.next = head  # Reverse link
    head.next = None       # Break old link

    return new_head
```

**P107: Merge Two Sorted Lists**
- **LeetCode**: #21
- **Difficulty**: Easy+
- **Pattern**: Two Pointer Merging
- **Companies**: Amazon, Microsoft, Google
- **Time/Space**: O(n+m)/O(1)
- **Prerequisites**: Linked Lists, Merging Logic
- **Industry Applications**: Data Integration, Sorted Data Combination
- **Visual Elements**: Merge process animation, pointer movement
- **Follow-ups**: Merge k Sorted Lists, Sort List
- **Learning Objectives**: Merging algorithms, linked list manipulation
- **Code Template**:
```python
def merge_two_lists(list1, list2):
    """
    Visual Process:
    1. Use dummy node to simplify edge cases
    2. Compare nodes from both lists
    3. Link smaller node to result
    4. Visualize merge process and pointer movement
    """
    dummy = ListNode()
    current = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next

    # Attach remaining nodes
    current.next = list1 or list2

    return dummy.next
```

**P108: Linked List Cycle**
- **LeetCode**: #141
- **Difficulty**: Easy+
- **Pattern**: Floyd's Cycle Detection (Tortoise and Hare)
- **Companies**: Amazon, Microsoft, Facebook
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Linked Lists, Two Pointer Technique
- **Industry Applications**: Loop Detection, Memory Leak Detection
- **Visual Elements**: Tortoise and hare movement, cycle visualization
- **Follow-ups**: Linked List Cycle II, Find Duplicate Number
- **Learning Objectives**: Cycle detection, space optimization
- **Code Template**:
```python
def has_cycle(head):
    """
    Floyd's Cycle Detection Algorithm
    Visual Process:
    1. Two pointers: slow (1 step) and fast (2 steps)
    2. If cycle exists, fast will eventually meet slow
    3. If no cycle, fast reaches end
    4. Visualize pointer speeds and meeting point
    """
    if not head or not head.next:
        return False

    slow = fast = head

    while fast and fast.next:
        slow = slow.next        # Move 1 step
        fast = fast.next.next   # Move 2 steps

        if slow == fast:
            return True

    return False
```

### Application Level

**P109: Remove Nth Node From End**
- **LeetCode**: #19
- **Difficulty**: Medium-
- **Pattern**: Two Pointers with Gap
- **Companies**: Facebook, Amazon, Google
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Linked Lists, Two Pointer Technique
- **Industry Applications**: Buffer Management, Data Cleanup
- **Visual Elements**: Pointer gap maintenance, node removal
- **Follow-ups**: Remove Linked List Elements, Delete Node
- **Learning Objectives**: One-pass algorithms, pointer gap techniques
- **Code Template**:
```python
def remove_nth_from_end(head, n):
    """
    Visual Process:
    1. Create dummy node for edge cases
    2. Two pointers with gap of n+1
    3. Move both pointers until fast reaches end
    4. Remove node and visualize pointer positions
    """
    dummy = ListNode(0)
    dummy.next = head

    # Create gap of n+1 between pointers
    slow = fast = dummy

    # Move fast pointer n+1 steps ahead
    for _ in range(n + 1):
        fast = fast.next

    # Move both pointers until fast reaches end
    while fast:
        slow = slow.next
        fast = fast.next

    # Remove the nth node from end
    slow.next = slow.next.next

    return dummy.next
```

**P110: Add Two Numbers**
- **LeetCode**: #2
- **Difficulty**: Medium-
- **Pattern**: Digit-by-Digit Addition with Carry
- **Companies**: Amazon, Microsoft, Google
- **Time/Space**: O(max(m,n))/O(max(m,n))
- **Prerequisites**: Linked Lists, Arithmetic Operations
- **Industry Applications**: Large Number Arithmetic, Calculator Implementation
- **Visual Elements**: Carry propagation, digit addition
- **Follow-ups**: Add Two Numbers II, Multiply Strings
- **Learning Objectives**: Carry handling, edge case management
- **Code Template**:
```python
def add_two_numbers(l1, l2):
    """
    Visual Process:
    1. Process digits from least significant (head)
    2. Handle carry between digits
    3. Create new nodes for result
    4. Visualize addition process and carry propagation
    """
    dummy = ListNode()
    current = dummy
    carry = 0

    while l1 or l2 or carry:
        # Get values (0 if node is None)
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0

        # Calculate sum and carry
        total = val1 + val2 + carry
        carry = total // 10
        digit = total % 10

        # Create new node
        current.next = ListNode(digit)
        current = current.next

        # Move to next nodes
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None

    return dummy.next
```

### Integration Level

**P111: Merge k Sorted Lists**
- **LeetCode**: #23
- **Difficulty**: Hard
- **Pattern**: Divide and Conquer, Priority Queue
- **Companies**: Google, Amazon, Facebook
- **Time/Space**: O(n log k)/O(1) for divide & conquer
- **Prerequisites**: Merge Sort, Priority Queues, Divide & Conquer
- **Industry Applications**: Database Merging, Distributed Systems
- **Visual Elements**: Merge tree, priority queue operations
- **Follow-ups**: Merge k Sorted Arrays, Sort List
- **Learning Objectives**: Advanced merging, algorithm optimization
- **Code Template**:
```python
import heapq

def merge_k_lists_heap(lists):
    """
    Priority Queue Approach
    Visual Process:
    1. Add first node of each list to min-heap
    2. Extract minimum, add to result
    3. Add next node from same list to heap
    4. Visualize heap operations and merging
    """
    heap = []
    dummy = ListNode()
    current = dummy

    # Add first node of each list to heap
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

    node_id = len(lists)  # For tie-breaking

    while heap:
        val, list_idx, node = heapq.heappop(heap)
        current.next = node
        current = current.next

        if node.next:
            heapq.heappush(heap, (node.next.val, node_id, node.next))
            node_id += 1

    return dummy.next

def merge_k_lists_divide_conquer(lists):
    """
    Divide and Conquer Approach
    Visual Process:
    1. Recursively merge pairs of lists
    2. Build merge tree bottom-up
    3. Each level halves the number of lists
    4. Visualize divide and conquer tree
    """
    if not lists:
        return None
    if len(lists) == 1:
        return lists[0]

    # Divide
    mid = len(lists) // 2
    left = merge_k_lists_divide_conquer(lists[:mid])
    right = merge_k_lists_divide_conquer(lists[mid:])

    # Conquer
    return merge_two_lists(left, right)
```

## 📚 STACKS (20 Problems)

### Foundation Level

**P112: Valid Parentheses**
- **LeetCode**: #20
- **Difficulty**: Easy+
- **Pattern**: Stack Matching
- **Companies**: Google, Amazon, Facebook
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Stack Operations, Character Matching
- **Industry Applications**: Syntax Validation, Compiler Design
- **Visual Elements**: Stack operations, bracket matching
- **Follow-ups**: Generate Parentheses, Remove Invalid Parentheses
- **Learning Objectives**: Stack usage, bracket matching algorithms
- **Code Template**:
```python
def is_valid_parentheses(s):
    """
    Visual Process:
    1. Use stack to track opening brackets
    2. For closing bracket, check if matches top of stack
    3. Stack should be empty at end
    4. Visualize stack operations and matching
    """
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in mapping:  # Closing bracket
            if not stack or stack.pop() != mapping[char]:
                return False
        else:  # Opening bracket
            stack.append(char)

    return not stack  # Should be empty
```

**P113: Min Stack**
- **LeetCode**: #155
- **Difficulty**: Easy+
- **Pattern**: Auxiliary Stack for Minimum Tracking
- **Companies**: Amazon, Google, Microsoft
- **Time/Space**: O(1) for all operations/O(n)
- **Prerequisites**: Stack Design, Invariant Maintenance
- **Industry Applications**: Data Stream Processing, Real-time Analytics
- **Visual Elements**: Dual stack visualization, minimum tracking
- **Follow-ups**: Max Stack, Stack with Increment
- **Learning Objectives**: Stack design, auxiliary data structures
- **Code Template**:
```python
class MinStack:
    """
    Visual Process:
    1. Main stack for values
    2. Min stack to track minimum at each level
    3. Maintain invariant: min_stack[i] = min of bottom i+1 elements
    4. Visualize dual stack operations
    """

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        # Update minimum stack
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        if self.stack:
            val = self.stack.pop()
            # Remove from min_stack if it was the minimum
            if self.min_stack and val == self.min_stack[-1]:
                self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1] if self.stack else None

    def get_min(self) -> int:
        return self.min_stack[-1] if self.min_stack else None
```

### Application Level

**P114: Daily Temperatures**
- **LeetCode**: #739
- **Difficulty**: Medium
- **Pattern**: Monotonic Stack
- **Companies**: Google, Facebook, Amazon
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Stack Operations, Monotonic Properties
- **Industry Applications**: Weather Analysis, Time Series Processing
- **Visual Elements**: Temperature comparison, stack maintenance
- **Follow-ups**: Next Greater Element, Largest Rectangle
- **Learning Objectives**: Monotonic stacks, optimization patterns
- **Code Template**:
```python
def daily_temperatures(temperatures):
    """
    Monotonic Stack Approach
    Visual Process:
    1. Stack stores indices of temperatures
    2. Maintain decreasing temperature order in stack
    3. Pop when current temperature is warmer
    4. Visualize stack state and temperature comparisons
    """
    result = [0] * len(temperatures)
    stack = []  # Store indices

    for i, temp in enumerate(temperatures):
        # Pop all temperatures that are cooler than current
        while stack and temperatures[stack[-1]] < temp:
            prev_idx = stack.pop()
            result[prev_idx] = i - prev_idx

        stack.append(i)

    return result
```

**P115: Evaluate Reverse Polish Notation**
- **LeetCode**: #150
- **Difficulty**: Medium-
- **Pattern**: Stack-based Expression Evaluation
- **Companies**: LinkedIn, Amazon, Microsoft
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Stack Operations, Expression Parsing
- **Industry Applications**: Calculator Implementation, Expression Engines
- **Visual Elements**: Stack operations, expression evaluation
- **Follow-ups**: Basic Calculator, Expression Evaluation
- **Learning Objectives**: Postfix evaluation, stack applications
- **Code Template**:
```python
def eval_rpn(tokens):
    """
    Visual Process:
    1. Scan tokens left to right
    2. Push operands to stack
    3. For operators, pop operands and compute
    4. Visualize stack state during evaluation
    """
    stack = []
    operators = {'+', '-', '*', '/'}

    for token in tokens:
        if token in operators:
            # Pop two operands (order matters for - and /)
            b = stack.pop()
            a = stack.pop()

            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            else:  # token == '/'
                # Truncate towards zero for division
                result = int(a / b)

            stack.append(result)
        else:
            # Operand
            stack.append(int(token))

    return stack[0]
```

### Integration Level

**P116: Largest Rectangle in Histogram**
- **LeetCode**: #84
- **Difficulty**: Hard
- **Pattern**: Monotonic Stack with Area Calculation
- **Companies**: Amazon, Google, Facebook
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Monotonic Stacks, Area Calculations
- **Industry Applications**: Memory Allocation, Image Processing
- **Visual Elements**: Rectangle area visualization, stack operations
- **Follow-ups**: Maximal Rectangle, Trapping Rain Water
- **Learning Objectives**: Advanced stack patterns, geometric algorithms
- **Code Template**:
```python
def largest_rectangle_area(heights):
    """
    Monotonic Stack for Maximum Rectangle
    Visual Process:
    1. Stack maintains increasing heights
    2. When decreasing height found, calculate areas
    3. Use stack to find left and right boundaries
    4. Visualize rectangle formation and area calculation
    """
    stack = []
    max_area = 0
    heights.append(0)  # Sentinel to flush remaining heights

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]

            # Calculate width
            width = i if not stack else i - stack[-1] - 1

            # Update maximum area
            max_area = max(max_area, height * width)

        stack.append(i)

    heights.pop()  # Remove sentinel
    return max_area
```

## 🔄 QUEUES (20 Problems)

### Foundation Level

**P117: Implement Queue using Stacks**
- **LeetCode**: #232
- **Difficulty**: Easy+
- **Pattern**: Stack-based Queue Implementation
- **Companies**: Microsoft, Amazon, Bloomberg
- **Time/Space**: O(1) amortized for all operations/O(n)
- **Prerequisites**: Stack Operations, Amortized Analysis
- **Industry Applications**: Buffer Implementation, Data Flow Control
- **Visual Elements**: Stack transfer operations, queue simulation
- **Follow-ups**: Implement Stack using Queues, Design Circular Queue
- **Learning Objectives**: Data structure conversion, amortized complexity
- **Code Template**:
```python
class MyQueue:
    """
    Queue using Two Stacks
    Visual Process:
    1. Input stack for enqueue operations
    2. Output stack for dequeue operations
    3. Transfer elements when output stack is empty
    4. Visualize stack transfers and queue operations
    """

    def __init__(self):
        self.input_stack = []
        self.output_stack = []

    def push(self, x: int) -> None:
        """Enqueue: Add to input stack"""
        self.input_stack.append(x)

    def pop(self) -> int:
        """Dequeue: Remove from output stack"""
        self.peek()  # Ensure output stack has elements
        return self.output_stack.pop()

    def peek(self) -> int:
        """Get front element"""
        if not self.output_stack:
            # Transfer all elements from input to output
            while self.input_stack:
                self.output_stack.append(self.input_stack.pop())

        return self.output_stack[-1]

    def empty(self) -> bool:
        return not self.input_stack and not self.output_stack
```

### Application Level

**P118: Binary Tree Level Order Traversal**
- **LeetCode**: #102
- **Difficulty**: Medium-
- **Pattern**: BFS with Queue
- **Companies**: Amazon, Facebook, Google
- **Time/Space**: O(n)/O(w) where w is maximum width
- **Prerequisites**: Binary Trees, BFS Algorithm
- **Industry Applications**: File System Traversal, Network Topology
- **Visual Elements**: Level-by-level tree traversal, queue operations
- **Follow-ups**: Level Order Traversal II, Zigzag Level Order
- **Learning Objectives**: BFS implementation, tree traversal
- **Code Template**:
```python
from collections import deque

def level_order(root):
    """
    BFS Level Order Traversal
    Visual Process:
    1. Queue stores nodes at current level
    2. Process all nodes at current level
    3. Add children to queue for next level
    4. Visualize level-by-level processing
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        level_values = []

        # Process all nodes at current level
        for _ in range(level_size):
            node = queue.popleft()
            level_values.append(node.val)

            # Add children for next level
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level_values)

    return result
```

**P119: Sliding Window Maximum**
- **LeetCode**: #239
- **Difficulty**: Hard
- **Pattern**: Monotonic Deque
- **Companies**: Google, Facebook, Amazon
- **Time/Space**: O(n)/O(k)
- **Prerequisites**: Deque Operations, Sliding Window
- **Industry Applications**: Real-time Analytics, Stream Processing
- **Visual Elements**: Window sliding, deque maintenance
- **Follow-ups**: Sliding Window Minimum, Moving Average
- **Learning Objectives**: Monotonic deques, window optimization
- **Code Template**:
```python
from collections import deque

def max_sliding_window(nums, k):
    """
    Monotonic Deque for Sliding Window Maximum
    Visual Process:
    1. Deque stores indices in decreasing order of values
    2. Remove indices outside current window
    3. Remove smaller elements before adding new element
    4. Visualize deque state and window movement
    """
    if not nums or k == 0:
        return []

    deque_indices = deque()
    result = []

    for i in range(len(nums)):
        # Remove indices outside current window
        while deque_indices and deque_indices[0] <= i - k:
            deque_indices.popleft()

        # Remove indices with smaller values
        while deque_indices and nums[deque_indices[-1]] < nums[i]:
            deque_indices.pop()

        deque_indices.append(i)

        # Add to result when window is complete
        if i >= k - 1:
            result.append(nums[deque_indices[0]])

    return result
```

## 🌳 TREES (30 Problems)

### Foundation Level

**P120: Maximum Depth of Binary Tree**
- **LeetCode**: #104
- **Difficulty**: Easy
- **Pattern**: DFS Recursive
- **Companies**: Amazon, Google, Microsoft
- **Time/Space**: O(n)/O(h) where h is height
- **Prerequisites**: Binary Trees, Recursion
- **Industry Applications**: File System Analysis, Organization Hierarchy
- **Visual Elements**: Tree depth visualization, recursive calls
- **Follow-ups**: Minimum Depth, Balanced Binary Tree
- **Learning Objectives**: Tree recursion, depth concepts
- **Code Template**:
```python
def max_depth(root):
    """
    Recursive DFS for Maximum Depth
    Visual Process:
    1. Base case: null node has depth 0
    2. Recursive case: 1 + max(left_depth, right_depth)
    3. Visualize recursive calls and depth calculation
    4. Call stack represents current path
    """
    if not root:
        return 0

    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)

    return 1 + max(left_depth, right_depth)

# Iterative BFS approach
def max_depth_bfs(root):
    """
    Iterative BFS approach
    Visual Process:
    1. Process tree level by level
    2. Count number of levels
    3. Use queue to track current level nodes
    4. Visualize level-by-level processing
    """
    if not root:
        return 0

    from collections import deque
    queue = deque([root])
    depth = 0

    while queue:
        depth += 1
        level_size = len(queue)

        for _ in range(level_size):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return depth
```

### Application Level

**P121: Validate Binary Search Tree**
- **LeetCode**: #98
- **Difficulty**: Medium
- **Pattern**: DFS with Bounds Checking
- **Companies**: Amazon, Facebook, Microsoft
- **Time/Space**: O(n)/O(h)
- **Prerequisites**: BST Properties, Tree Traversal
- **Industry Applications**: Data Validation, Index Verification
- **Visual Elements**: BST validation process, bound checking
- **Follow-ups**: Recover Binary Search Tree, Convert to BST
- **Learning Objectives**: BST properties, validation algorithms
- **Code Template**:
```python
def is_valid_bst(root):
    """
    DFS with Bounds Validation
    Visual Process:
    1. Pass valid range (min, max) down the tree
    2. Each node must be within its valid range
    3. Update bounds for left and right subtrees
    4. Visualize range propagation and validation
    """
    def validate(node, min_val, max_val):
        if not node:
            return True

        if node.val <= min_val or node.val >= max_val:
            return False

        # Left subtree: update upper bound
        # Right subtree: update lower bound
        return (validate(node.left, min_val, node.val) and
                validate(node.right, node.val, max_val))

    return validate(root, float('-inf'), float('inf'))

# Alternative: Inorder traversal approach
def is_valid_bst_inorder(root):
    """
    Inorder Traversal Validation
    Visual Process:
    1. Inorder traversal of BST gives sorted sequence
    2. Track previous value during traversal
    3. Current value must be greater than previous
    4. Visualize inorder sequence and comparison
    """
    def inorder(node):
        if not node:
            return True

        if not inorder(node.left):
            return False

        if self.prev is not None and node.val <= self.prev:
            return False
        self.prev = node.val

        return inorder(node.right)

    self.prev = None
    return inorder(root)
```

### Integration Level

**P122: Serialize and Deserialize Binary Tree**
- **LeetCode**: #297
- **Difficulty**: Hard
- **Pattern**: Tree Serialization, String Parsing
- **Companies**: Google, Amazon, Facebook
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Tree Traversal, String Processing
- **Industry Applications**: Data Persistence, Network Transmission
- **Visual Elements**: Serialization process, tree reconstruction
- **Follow-ups**: Serialize BST, Binary Tree Codec
- **Learning Objectives**: Data serialization, tree reconstruction
- **Code Template**:
```python
class Codec:
    """
    Tree Serialization and Deserialization
    Visual Process:
    1. Serialize: Preorder traversal with null markers
    2. Deserialize: Reconstruct tree from preorder sequence
    3. Use queue/iterator for deserialization
    4. Visualize serialization format and reconstruction
    """

    def serialize(self, root):
        """Encode tree to single string"""
        def preorder(node):
            if not node:
                values.append("null")
            else:
                values.append(str(node.val))
                preorder(node.left)
                preorder(node.right)

        values = []
        preorder(root)
        return ",".join(values)

    def deserialize(self, data):
        """Decode string to tree"""
        def build_tree():
            val = next(values)
            if val == "null":
                return None

            node = TreeNode(int(val))
            node.left = build_tree()
            node.right = build_tree()
            return node

        values = iter(data.split(","))
        return build_tree()
```

## 🕸️ GRAPHS (25 Problems)

### Foundation Level

**P123: Number of Islands**
- **LeetCode**: #200
- **Difficulty**: Medium-
- **Pattern**: DFS/BFS Grid Traversal
- **Companies**: Amazon, Google, Facebook
- **Time/Space**: O(m*n)/O(m*n) for recursion stack
- **Prerequisites**: Graph Traversal, DFS/BFS
- **Industry Applications**: Image Processing, Connected Components
- **Visual Elements**: Island discovery, grid traversal
- **Follow-ups**: Number of Islands II, Max Area of Island
- **Learning Objectives**: Graph representation, connected components
- **Code Template**:
```python
def num_islands(grid):
    """
    DFS Approach for Connected Components
    Visual Process:
    1. Scan grid for unvisited land cells
    2. Start DFS from each unvisited land cell
    3. Mark all connected land cells as visited
    4. Visualize island discovery and marking
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    islands = 0

    def dfs(r, c):
        # Boundary check and water/visited check
        if (r < 0 or r >= rows or c < 0 or c >= cols or
            grid[r][c] != '1'):
            return

        # Mark as visited
        grid[r][c] = '0'

        # Explore all 4 directions
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                islands += 1
                dfs(r, c)

    return islands

# BFS Alternative
def num_islands_bfs(grid):
    """
    BFS Approach using Queue
    Visual Process:
    1. Use queue for breadth-first exploration
    2. Add all connected land cells to queue
    3. Process queue until empty
    4. Visualize level-by-level exploration
    """
    if not grid or not grid[0]:
        return 0

    from collections import deque
    rows, cols = len(grid), len(grid[0])
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                islands += 1
                queue = deque([(r, c)])
                grid[r][c] = '0'

                while queue:
                    curr_r, curr_c = queue.popleft()

                    # Check all 4 directions
                    for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                        nr, nc = curr_r + dr, curr_c + dc

                        if (0 <= nr < rows and 0 <= nc < cols and
                            grid[nr][nc] == '1'):
                            queue.append((nr, nc))
                            grid[nr][nc] = '0'

    return islands
```

### Application Level

**P124: Course Schedule**
- **LeetCode**: #207
- **Difficulty**: Medium
- **Pattern**: Topological Sort, Cycle Detection
- **Companies**: Facebook, Amazon, Google
- **Time/Space**: O(V+E)/O(V+E)
- **Prerequisites**: Graph Representations, DFS, Topological Sort
- **Industry Applications**: Dependency Resolution, Task Scheduling
- **Visual Elements**: Dependency graph, topological ordering
- **Follow-ups**: Course Schedule II, Parallel Courses
- **Learning Objectives**: Topological sort, cycle detection in directed graphs
- **Code Template**:
```python
def can_finish(numCourses, prerequisites):
    """
    Topological Sort using DFS
    Visual Process:
    1. Build adjacency list from prerequisites
    2. Use DFS to detect cycles
    3. Track visit states: unvisited, visiting, visited
    4. Visualize dependency graph and cycle detection
    """
    # Build adjacency list
    graph = [[] for _ in range(numCourses)]
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # 0: unvisited, 1: visiting, 2: visited
    state = [0] * numCourses

    def has_cycle(course):
        if state[course] == 1:  # Currently visiting - cycle detected
            return True
        if state[course] == 2:  # Already visited
            return False

        # Mark as visiting
        state[course] = 1

        # Check all dependent courses
        for next_course in graph[course]:
            if has_cycle(next_course):
                return True

        # Mark as visited
        state[course] = 2
        return False

    # Check for cycles starting from each course
    for course in range(numCourses):
        if has_cycle(course):
            return False

    return True

# Alternative: Kahn's Algorithm (BFS-based)
def can_finish_kahns(numCourses, prerequisites):
    """
    Kahn's Algorithm for Topological Sort
    Visual Process:
    1. Calculate in-degrees for all courses
    2. Start with courses having no prerequisites
    3. Remove completed courses and update in-degrees
    4. Visualize in-degree reduction and course completion
    """
    from collections import deque

    # Build graph and calculate in-degrees
    graph = [[] for _ in range(numCourses)]
    in_degree = [0] * numCourses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Start with courses having no prerequisites
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    completed = 0

    while queue:
        course = queue.popleft()
        completed += 1

        # Update in-degrees of dependent courses
        for next_course in graph[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    return completed == numCourses
```

### Integration Level

**P125: Word Ladder**
- **LeetCode**: #127
- **Difficulty**: Hard
- **Pattern**: BFS Shortest Path, String Transformation
- **Companies**: Amazon, LinkedIn, Google
- **Time/Space**: O(M²×N)/O(M²×N) where M=word length, N=word count
- **Prerequisites**: BFS, String Manipulation, Shortest Path
- **Industry Applications**: Spell Correction, Genetic Algorithms
- **Visual Elements**: Word transformation graph, BFS exploration
- **Follow-ups**: Word Ladder II, Minimum Genetic Mutation
- **Learning Objectives**: BFS for shortest path, string transformations
- **Code Template**:
```python
from collections import deque

def ladder_length(beginWord, endWord, wordList):
    """
    BFS for Shortest Transformation Path
    Visual Process:
    1. Model as graph where edges are single character changes
    2. BFS to find shortest path from begin to end word
    3. Use queue to explore transformations level by level
    4. Visualize word transformation graph and BFS traversal
    """
    if endWord not in wordList:
        return 0

    word_set = set(wordList)
    queue = deque([(beginWord, 1)])  # (word, length)
    visited = {beginWord}

    while queue:
        current_word, length = queue.popleft()

        # Try all possible single character changes
        for i in range(len(current_word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                if c == current_word[i]:
                    continue

                new_word = current_word[:i] + c + current_word[i+1:]

                if new_word == endWord:
                    return length + 1

                if new_word in word_set and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, length + 1))

    return 0

# Optimized: Bidirectional BFS
def ladder_length_bidirectional(beginWord, endWord, wordList):
    """
    Bidirectional BFS Optimization
    Visual Process:
    1. Search from both begin and end simultaneously
    2. Alternate between forward and backward search
    3. Stop when searches meet
    4. Visualize bidirectional exploration convergence
    """
    if endWord not in wordList:
        return 0

    word_set = set(wordList)

    # Two search frontiers
    begin_set = {beginWord}
    end_set = {endWord}
    visited = set()
    length = 1

    while begin_set and end_set:
        # Always search from smaller frontier
        if len(begin_set) > len(end_set):
            begin_set, end_set = end_set, begin_set

        next_begin_set = set()

        for word in begin_set:
            for i in range(len(word)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    if c == word[i]:
                        continue

                    new_word = word[:i] + c + word[i+1:]

                    if new_word in end_set:
                        return length + 1

                    if new_word in word_set and new_word not in visited:
                        visited.add(new_word)
                        next_begin_set.add(new_word)

        begin_set = next_begin_set
        length += 1

    return 0
```

## 🗃️ HASH TABLES (Advanced) (15 Problems)

### Advanced Hash Table Techniques

**P126: Design HashMap**
- **LeetCode**: #706
- **Difficulty**: Easy+ (Implementation Focus)
- **Pattern**: Hash Function Design, Collision Resolution
- **Companies**: Google, Amazon, Microsoft
- **Time/Space**: O(1) average/O(n) worst case
- **Prerequisites**: Hash Functions, Collision Handling
- **Industry Applications**: Database Indexing, Cache Implementation
- **Visual Elements**: Hash table structure, collision resolution
- **Follow-ups**: Design HashSet, LRU Cache
- **Learning Objectives**: Hash table internals, collision strategies
- **Code Template**:
```python
class MyHashMap:
    """
    Hash Map with Separate Chaining
    Visual Process:
    1. Use array of buckets (linked lists)
    2. Hash function maps keys to bucket indices
    3. Handle collisions with chaining
    4. Visualize hash computation and chaining
    """

    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]

    def _hash(self, key):
        """Simple hash function"""
        return key % self.size

    def put(self, key: int, value: int) -> None:
        bucket_idx = self._hash(key)
        bucket = self.buckets[bucket_idx]

        # Update existing key
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        # Add new key-value pair
        bucket.append((key, value))

    def get(self, key: int) -> int:
        bucket_idx = self._hash(key)
        bucket = self.buckets[bucket_idx]

        for k, v in bucket:
            if k == key:
                return v

        return -1

    def remove(self, key: int) -> None:
        bucket_idx = self._hash(key)
        bucket = self.buckets[bucket_idx]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return
```

**P127: Implement Trie (Prefix Tree)**
- **LeetCode**: #208
- **Difficulty**: Medium
- **Pattern**: Tree-based String Storage
- **Companies**: Google, Amazon, Facebook
- **Time/Space**: O(m) for operations, O(ALPHABET_SIZE * N * M) space
- **Prerequisites**: Tree Structures, String Processing
- **Industry Applications**: Autocomplete, Spell Checkers
- **Visual Elements**: Trie structure, prefix navigation
- **Follow-ups**: Word Search II, Design Search Autocomplete
- **Learning Objectives**: Trie design, prefix matching
- **Code Template**:
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_word = False

class Trie:
    """
    Trie (Prefix Tree) Implementation
    Visual Process:
    1. Each node contains character mappings
    2. Path from root to node represents prefix
    3. End-of-word flag marks complete words
    4. Visualize trie structure and word paths
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_end_word = True

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end_word

    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None

    def _find_node(self, prefix: str) -> TrieNode:
        node = self.root

        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]

        return node
```

This comprehensive practice problem set provides 200+ problems across all data structures with:

1. **Multiple difficulty levels** for progressive learning
2. **Complete code templates** with detailed explanations
3. **Visual learning elements** for every problem type
4. **Industry applications** showing real-world relevance
5. **Follow-up problems** for extended practice
6. **Time/space complexity analysis** for optimization understanding
7. **Company tags** for interview preparation
8. **Learning objectives** for skill development tracking

Each problem includes step-by-step visual explanations and multiple solution approaches where applicable, ensuring comprehensive understanding and interview readiness.