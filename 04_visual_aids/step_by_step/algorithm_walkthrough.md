# Step-by-Step Algorithm Walkthroughs

## Table of Contents
1. [Sorting Algorithms](#sorting-algorithms)
2. [Search Algorithms](#search-algorithms)
3. [Tree Algorithms](#tree-algorithms)
4. [Graph Algorithms](#graph-algorithms)
5. [Dynamic Programming](#dynamic-programming)
6. [String Algorithms](#string-algorithms)

---

## Sorting Algorithms

### Bubble Sort Step-by-Step
**Problem**: Sort array [64, 34, 25, 12, 22, 11, 90]

#### Pass 1:
```
Initial: [64, 34, 25, 12, 22, 11, 90]

Compare 64 and 34: 64 > 34, swap
[34, 64, 25, 12, 22, 11, 90]
      ↑   ↑

Compare 64 and 25: 64 > 25, swap
[34, 25, 64, 12, 22, 11, 90]
          ↑   ↑

Compare 64 and 12: 64 > 12, swap
[34, 25, 12, 64, 22, 11, 90]
              ↑   ↑

Compare 64 and 22: 64 > 22, swap
[34, 25, 12, 22, 64, 11, 90]
                  ↑   ↑

Compare 64 and 11: 64 > 11, swap
[34, 25, 12, 22, 11, 64, 90]
                      ↑   ↑

Compare 64 and 90: 64 < 90, no swap
[34, 25, 12, 22, 11, 64, 90]
                          ↑

End of Pass 1: Largest element (90) is at the end
```

#### Pass 2:
```
Start: [34, 25, 12, 22, 11, 64, 90]
                              ↑ (already sorted)

Compare 34 and 25: 34 > 25, swap
[25, 34, 12, 22, 11, 64, 90]
 ↑   ↑

Compare 34 and 12: 34 > 12, swap
[25, 12, 34, 22, 11, 64, 90]
     ↑   ↑

Compare 34 and 22: 34 > 22, swap
[25, 12, 22, 34, 11, 64, 90]
          ↑   ↑

Compare 34 and 11: 34 > 11, swap
[25, 12, 22, 11, 34, 64, 90]
              ↑   ↑

Compare 34 and 64: 34 < 64, no swap
[25, 12, 22, 11, 34, 64, 90]

End of Pass 2: Second largest (64) is in position
```

Continue until no swaps are made...

**Final Result**: [11, 12, 22, 25, 34, 64, 90]

**Code with visualization**:
```python
def bubble_sort_visual(arr):
    n = len(arr)
    print(f"Initial array: {arr}")

    for i in range(n):
        swapped = False
        print(f"\n--- Pass {i+1} ---")

        for j in range(0, n-i-1):
            print(f"Compare {arr[j]} and {arr[j+1]}")

            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
                print(f"Swapped! Array: {arr}")
            else:
                print(f"No swap needed")

        if not swapped:
            print("No swaps in this pass - array is sorted!")
            break

    return arr
```

---

### Quick Sort Step-by-Step
**Problem**: Sort array [10, 7, 8, 9, 1, 5]

#### Initial Call: quicksort(arr, 0, 5)
```
Array: [10, 7, 8, 9, 1, 5]
        ↑              ↑
       low            high
Pivot = arr[5] = 5
```

#### Partition Process:
```
Step 1: Initialize i = -1 (index of smaller element)
Array: [10, 7, 8, 9, 1, 5]
i = -1  ↑               ↑
        j=0           pivot

Step 2: j=0, arr[0]=10, 10 > 5, don't swap, i stays -1
Array: [10, 7, 8, 9, 1, 5]
i = -1     ↑
           j=1

Step 3: j=1, arr[1]=7, 7 > 5, don't swap, i stays -1
Array: [10, 7, 8, 9, 1, 5]
i = -1        ↑
              j=2

Step 4: j=2, arr[2]=8, 8 > 5, don't swap, i stays -1
Array: [10, 7, 8, 9, 1, 5]
i = -1           ↑
                 j=3

Step 5: j=3, arr[3]=9, 9 > 5, don't swap, i stays -1
Array: [10, 7, 8, 9, 1, 5]
i = -1              ↑
                    j=4

Step 6: j=4, arr[4]=1, 1 < 5, increment i to 0, swap arr[i] and arr[j]
Array: [1, 7, 8, 9, 10, 5]
        ↑              ↑
        i=0            j=4

Step 7: Place pivot in correct position, swap arr[i+1] and arr[high]
Array: [1, 5, 8, 9, 10, 7]
           ↑
      pivot position

Partition complete! Pivot 5 is now at index 1
Elements to left of 5 are smaller, elements to right are larger
```

#### Recursive Calls:
```
Call 1: quicksort(arr, 0, 0)  // Sort [1]
        Base case: single element, already sorted

Call 2: quicksort(arr, 2, 5)  // Sort [8, 9, 10, 7]
        Array: [1, 5, 8, 9, 10, 7]
                     ↑         ↑
                   low=2     high=5
        Pivot = arr[5] = 7

        Partition [8, 9, 10, 7]:
        - 8 > 7: no swap
        - 9 > 7: no swap
        - 10 > 7: no swap
        - Place pivot: [7, 9, 10, 8] becomes [1, 5, 7, 9, 10, 8]
                                              ↑
                                          pivot at index 2

        Further recursive calls:
        - quicksort(arr, 3, 5) sorts [9, 10, 8]
        - Continue until all subarrays are sorted
```

**Final Result**: [1, 5, 7, 8, 9, 10]

---

## Search Algorithms

### Binary Search Step-by-Step
**Problem**: Search for target 7 in sorted array [1, 3, 5, 7, 9, 11, 13]

```python
def binary_search_visual(arr, target):
    left, right = 0, len(arr) - 1
    step = 1

    print(f"Searching for {target} in {arr}")
    print("=" * 50)

    while left <= right:
        mid = (left + right) // 2
        print(f"Step {step}:")
        print(f"  Range: arr[{left}] to arr[{right}]")
        print(f"  Array segment: {arr[left:right+1]}")
        print(f"  Middle index: {mid}, Middle value: {arr[mid]}")

        if arr[mid] == target:
            print(f"  ✓ Found {target} at index {mid}!")
            return mid
        elif arr[mid] < target:
            print(f"  {arr[mid]} < {target}, search right half")
            left = mid + 1
        else:
            print(f"  {arr[mid]} > {target}, search left half")
            right = mid - 1

        print(f"  New range: [{left}, {right}]")
        print()
        step += 1

    print(f"  ✗ {target} not found in array")
    return -1
```

#### Execution:
```
Step 1:
  Range: arr[0] to arr[6]
  Array segment: [1, 3, 5, 7, 9, 11, 13]
  Middle index: 3, Middle value: 7
  ✓ Found 7 at index 3!
```

**Another Example**: Search for 11
```
Step 1:
  Range: arr[0] to arr[6]
  Array segment: [1, 3, 5, 7, 9, 11, 13]
  Middle index: 3, Middle value: 7
  7 < 11, search right half
  New range: [4, 6]

Step 2:
  Range: arr[4] to arr[6]
  Array segment: [9, 11, 13]
  Middle index: 5, Middle value: 11
  ✓ Found 11 at index 5!
```

---

## Tree Algorithms

### Binary Tree Traversal Step-by-Step

**Tree Structure**:
```
       1
      / \
     2   3
    / \
   4   5
```

#### Inorder Traversal (Left → Root → Right)
```python
def inorder_visual(root, path=[]):
    if root:
        print(f"Visit node {root.val}")

        # Go left first
        if root.left:
            print(f"  Going left from {root.val} to {root.left.val}")
            inorder_visual(root.left, path)
        else:
            print(f"  No left child of {root.val}")

        # Process current node
        print(f"  Process {root.val}")
        path.append(root.val)

        # Go right
        if root.right:
            print(f"  Going right from {root.val} to {root.right.val}")
            inorder_visual(root.right, path)
        else:
            print(f"  No right child of {root.val}")

        print(f"  Done with {root.val}")

    return path
```

#### Execution Trace:
```
Visit node 1
  Going left from 1 to 2
Visit node 2
  Going left from 2 to 4
Visit node 4
  No left child of 4
  Process 4                    # Output: 4
  No right child of 4
  Done with 4
  Process 2                    # Output: 2
  Going right from 2 to 5
Visit node 5
  No left child of 5
  Process 5                    # Output: 5
  No right child of 5
  Done with 5
  Done with 2
  Process 1                    # Output: 1
  Going right from 1 to 3
Visit node 3
  No left child of 3
  Process 3                    # Output: 3
  No right child of 3
  Done with 3
  Done with 1

Final Inorder: [4, 2, 5, 1, 3]
```

#### Level Order Traversal (BFS)
```python
def level_order_visual(root):
    if not root:
        return []

    queue = [root]
    result = []
    level = 0

    while queue:
        level_size = len(queue)
        level_nodes = []

        print(f"Level {level}:")
        print(f"  Queue: {[node.val for node in queue]}")

        for i in range(level_size):
            node = queue.pop(0)
            level_nodes.append(node.val)
            print(f"  Processing node {node.val}")

            if node.left:
                queue.append(node.left)
                print(f"    Added left child {node.left.val} to queue")

            if node.right:
                queue.append(node.right)
                print(f"    Added right child {node.right.val} to queue")

        result.extend(level_nodes)
        print(f"  Level {level} complete: {level_nodes}")
        print(f"  Queue now: {[node.val for node in queue]}")
        print()
        level += 1

    return result
```

#### Execution:
```
Level 0:
  Queue: [1]
  Processing node 1
    Added left child 2 to queue
    Added right child 3 to queue
  Level 0 complete: [1]
  Queue now: [2, 3]

Level 1:
  Queue: [2, 3]
  Processing node 2
    Added left child 4 to queue
    Added right child 5 to queue
  Processing node 3
  Level 1 complete: [2, 3]
  Queue now: [4, 5]

Level 2:
  Queue: [4, 5]
  Processing node 4
  Processing node 5
  Level 2 complete: [4, 5]
  Queue now: []

Final Level Order: [1, 2, 3, 4, 5]
```

---

## Graph Algorithms

### Depth-First Search (DFS) Step-by-Step

**Graph**:
```
   A ── B
   |    |
   C ── D
```

**Adjacency List**:
- A: [B, C]
- B: [A, D]
- C: [A, D]
- D: [B, C]

#### DFS from vertex A:
```python
def dfs_visual(graph, start):
    visited = set()
    stack = [start]
    result = []

    print(f"Starting DFS from {start}")
    print("=" * 30)

    step = 1
    while stack:
        print(f"Step {step}:")
        print(f"  Stack: {stack}")
        print(f"  Visited: {sorted(visited)}")

        vertex = stack.pop()
        print(f"  Popped: {vertex}")

        if vertex not in visited:
            visited.add(vertex)
            result.append(vertex)
            print(f"  {vertex} not visited, adding to result")
            print(f"  Result so far: {result}")

            neighbors = graph[vertex]
            print(f"  Neighbors of {vertex}: {neighbors}")

            # Add unvisited neighbors to stack (in reverse order for consistent output)
            for neighbor in reversed(neighbors):
                if neighbor not in visited:
                    stack.append(neighbor)
                    print(f"    Added {neighbor} to stack")
                else:
                    print(f"    {neighbor} already visited, skipping")
        else:
            print(f"  {vertex} already visited, skipping")

        print(f"  Stack after processing: {stack}")
        print()
        step += 1

    return result
```

#### Execution:
```
Step 1:
  Stack: ['A']
  Visited: []
  Popped: A
  A not visited, adding to result
  Result so far: ['A']
  Neighbors of A: ['B', 'C']
    Added C to stack
    Added B to stack
  Stack after processing: ['B', 'C']

Step 2:
  Stack: ['B', 'C']
  Visited: ['A']
  Popped: C
  C not visited, adding to result
  Result so far: ['A', 'C']
  Neighbors of C: ['A', 'D']
    A already visited, skipping
    Added D to stack
  Stack after processing: ['B', 'D']

Step 3:
  Stack: ['B', 'D']
  Visited: ['A', 'C']
  Popped: D
  D not visited, adding to result
  Result so far: ['A', 'C', 'D']
  Neighbors of D: ['B', 'C']
    Added B to stack
    C already visited, skipping
  Stack after processing: ['B', 'B']

Step 4:
  Stack: ['B', 'B']
  Visited: ['A', 'C', 'D']
  Popped: B
  B not visited, adding to result
  Result so far: ['A', 'C', 'D', 'B']
  Neighbors of B: ['A', 'D']
    A already visited, skipping
    D already visited, skipping
  Stack after processing: ['B']

Step 5:
  Stack: ['B']
  Visited: ['A', 'B', 'C', 'D']
  Popped: B
  B already visited, skipping
  Stack after processing: []

Final DFS order: ['A', 'C', 'D', 'B']
```

---

## Dynamic Programming

### Fibonacci with Memoization Step-by-Step

**Problem**: Calculate Fibonacci(5) with memoization

```python
def fibonacci_memo_visual(n, memo={}, level=0):
    indent = "  " * level
    print(f"{indent}fibonacci({n}) called")

    if n in memo:
        print(f"{indent}Found in memo: fibonacci({n}) = {memo[n]}")
        return memo[n]

    if n <= 1:
        print(f"{indent}Base case: fibonacci({n}) = {n}")
        memo[n] = n
        return n

    print(f"{indent}Computing fibonacci({n}) = fibonacci({n-1}) + fibonacci({n-2})")

    # Recursive calls
    print(f"{indent}Calling fibonacci({n-1}):")
    fib1 = fibonacci_memo_visual(n-1, memo, level+1)

    print(f"{indent}Calling fibonacci({n-2}):")
    fib2 = fibonacci_memo_visual(n-2, memo, level+1)

    result = fib1 + fib2
    memo[n] = result
    print(f"{indent}fibonacci({n}) = {fib1} + {fib2} = {result}")
    print(f"{indent}Storing in memo: memo[{n}] = {result}")

    return result
```

#### Execution for fibonacci(5):
```
fibonacci(5) called
Computing fibonacci(5) = fibonacci(4) + fibonacci(3)
Calling fibonacci(4):
  fibonacci(4) called
  Computing fibonacci(4) = fibonacci(3) + fibonacci(2)
  Calling fibonacci(3):
    fibonacci(3) called
    Computing fibonacci(3) = fibonacci(2) + fibonacci(1)
    Calling fibonacci(2):
      fibonacci(2) called
      Computing fibonacci(2) = fibonacci(1) + fibonacci(0)
      Calling fibonacci(1):
        fibonacci(1) called
        Base case: fibonacci(1) = 1
      Calling fibonacci(0):
        fibonacci(0) called
        Base case: fibonacci(0) = 0
      fibonacci(2) = 1 + 0 = 1
      Storing in memo: memo[2] = 1
    Calling fibonacci(1):
      fibonacci(1) called
      Found in memo: fibonacci(1) = 1
    fibonacci(3) = 1 + 1 = 2
    Storing in memo: memo[3] = 2
  Calling fibonacci(2):
    fibonacci(2) called
    Found in memo: fibonacci(2) = 1
  fibonacci(4) = 2 + 1 = 3
  Storing in memo: memo[4] = 3
Calling fibonacci(3):
  fibonacci(3) called
  Found in memo: fibonacci(3) = 2
fibonacci(5) = 3 + 2 = 5
Storing in memo: memo[5] = 5

Final memo table: {0: 0, 1: 1, 2: 1, 3: 2, 4: 3, 5: 5}
Result: fibonacci(5) = 5
```

**Key Insights**:
- Without memoization: Would make 15 function calls
- With memoization: Only 9 function calls (6 saved)
- Time complexity improves from O(2^n) to O(n)

This comprehensive step-by-step guide shows exactly how algorithms execute, making it easier to understand their logic and identify potential optimizations.