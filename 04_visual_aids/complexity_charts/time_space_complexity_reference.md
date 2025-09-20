# Time & Space Complexity Reference Charts

## Table of Contents
1. [Big O Notation Overview](#big-o-notation-overview)
2. [Common Time Complexities](#common-time-complexities)
3. [Data Structure Complexities](#data-structure-complexities)
4. [Algorithm Complexities](#algorithm-complexities)
5. [Visual Complexity Comparisons](#visual-complexity-comparisons)
6. [Space Complexity Analysis](#space-complexity-analysis)

---

## Big O Notation Overview

### Growth Rate Hierarchy (Best to Worst)
```
O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)

Excellent ←────────────────────────────────────────────────→ Terrible
```

### Visual Growth Comparison
```
Input Size (n) →  1    10    100   1,000  10,000  100,000
─────────────────────────────────────────────────────────────
O(1)             1     1      1      1       1        1
O(log n)         1     3      7     10      13       17
O(n)             1    10    100  1,000   10,000  100,000
O(n log n)       1    33    664 10,000  132,877 1,660,964
O(n²)            1   100 10,000 10⁶     10⁸      10¹⁰
O(2ⁿ)            2  1,024 10³⁰   10³⁰¹   10³⁰¹⁰   10³⁰¹⁰³
O(n!)            1 3.6×10⁶ 10¹⁵⁷ 10²⁵⁶⁸   ∞        ∞
```

---

## Common Time Complexities

### O(1) - Constant Time
**Definition**: Operations that take the same amount of time regardless of input size.

**Examples**:
```python
# Array access
def get_first_element(arr):
    return arr[0]  # O(1)

# Hash table operations
def hash_lookup(hash_table, key):
    return hash_table[key]  # O(1) average

# Mathematical operations
def add_numbers(a, b):
    return a + b  # O(1)
```

**Visual**: Flat line on graph
```
Time →   ●────────────────●────────────────●
         1               100            10,000
                    Input Size (n) →
```

### O(log n) - Logarithmic Time
**Definition**: Time grows logarithmically as input size increases.

**Examples**:
```python
# Binary search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# Tree operations (balanced)
def tree_search(root, target):
    current = root
    while current:
        if current.val == target:
            return current
        elif target < current.val:
            current = current.left
        else:
            current = current.right
    return None
```

**Visual**: Slowly rising curve
```
Time →   ●
         │  ●
         │    ●
         │      ●──────●
         └────────────────→
                Input Size (n)
```

### O(n) - Linear Time
**Definition**: Time grows proportionally with input size.

**Examples**:
```python
# Array traversal
def find_max(arr):
    max_val = arr[0]
    for num in arr:  # O(n)
        if num > max_val:
            max_val = num
    return max_val

# String operations
def count_characters(s):
    count = {}
    for char in s:  # O(n)
        count[char] = count.get(char, 0) + 1
    return count
```

**Visual**: Straight diagonal line
```
Time →   ●
         │ ●
         │  ●
         │   ●
         │    ●
         └─────→
            Input Size (n)
```

### O(n log n) - Linearithmic Time
**Definition**: Combination of linear and logarithmic growth.

**Examples**:
```python
# Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])    # T(n/2)
    right = merge_sort(arr[mid:])   # T(n/2)

    return merge(left, right)       # O(n)

# Heap sort
def heap_sort(arr):
    build_heap(arr)  # O(n)
    for i in range(len(arr)):
        extract_max(arr)  # O(log n) × n times
```

**Visual**: Steeper than linear, less steep than quadratic
```
Time →       ●
         ●  ●
        ●  ●
       ●  ●
      ●  ●
     ●  ●
    ●──●
   └────→
     Input Size (n)
```

### O(n²) - Quadratic Time
**Definition**: Time grows quadratically with input size.

**Examples**:
```python
# Nested loops
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):           # O(n)
        for j in range(n-i-1):   # O(n)
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

# Matrix operations
def matrix_multiply(A, B):
    n = len(A)
    result = [[0] * n for _ in range(n)]
    for i in range(n):           # O(n)
        for j in range(n):       # O(n)
            for k in range(n):   # O(n)
                result[i][j] += A[i][k] * B[k][j]
    return result
```

**Visual**: Exponential curve
```
Time →           ●
              ●
            ●
          ●
        ●
      ●
    ●
  ●
 ●
●────────→
    Input Size (n)
```

---

## Data Structure Complexities

### Array Operations
```
Operation           | Average | Worst Case | Space
─────────────────────┼─────────┼────────────┼──────
Access              | O(1)    | O(1)       | O(n)
Search              | O(n)    | O(n)       | O(1)
Insertion (end)     | O(1)    | O(n)*      | O(1)
Insertion (middle)  | O(n)    | O(n)       | O(1)
Deletion (end)      | O(1)    | O(1)       | O(1)
Deletion (middle)   | O(n)    | O(n)       | O(1)

* Amortized for dynamic arrays
```

### Linked List Operations
```
Operation           | Singly  | Doubly     | Space
─────────────────────┼─────────┼────────────┼──────
Access              | O(n)    | O(n)       | O(n)
Search              | O(n)    | O(n)       | O(1)
Insertion (front)   | O(1)    | O(1)       | O(1)
Insertion (middle)  | O(n)    | O(1)*      | O(1)
Deletion (front)    | O(1)    | O(1)       | O(1)
Deletion (middle)   | O(n)    | O(1)*      | O(1)

* If you have reference to the node
```

### Hash Table Operations
```
Operation           | Average | Worst Case | Space
─────────────────────┼─────────┼────────────┼──────
Search              | O(1)    | O(n)       | O(n)
Insertion           | O(1)    | O(n)       | O(1)
Deletion            | O(1)    | O(n)       | O(1)

Worst case occurs with many collisions
```

### Tree Operations (Binary Search Tree)
```
Operation           | Average | Worst Case | Best Case | Space
─────────────────────┼─────────┼────────────┼───────────┼──────
Search              | O(log n)| O(n)       | O(1)      | O(n)
Insertion           | O(log n)| O(n)       | O(1)      | O(1)
Deletion            | O(log n)| O(n)       | O(1)      | O(1)
Traversal           | O(n)    | O(n)       | O(n)      | O(n)

Worst case: unbalanced tree (becomes linked list)
Best case: perfectly balanced tree
```

### Heap Operations
```
Operation           | Time Complexity | Space
─────────────────────┼─────────────────┼──────
Find Min/Max        | O(1)            | O(n)
Extract Min/Max     | O(log n)        | O(1)
Insert              | O(log n)        | O(1)
Delete              | O(log n)        | O(1)
Build Heap          | O(n)            | O(1)
```

---

## Algorithm Complexities

### Sorting Algorithms
```
Algorithm       | Best Case | Average   | Worst Case | Space    | Stable
────────────────┼───────────┼───────────┼────────────┼──────────┼───────
Bubble Sort     | O(n)      | O(n²)     | O(n²)      | O(1)     | Yes
Selection Sort  | O(n²)     | O(n²)     | O(n²)      | O(1)     | No
Insertion Sort  | O(n)      | O(n²)     | O(n²)      | O(1)     | Yes
Merge Sort      | O(n log n)| O(n log n)| O(n log n) | O(n)     | Yes
Quick Sort      | O(n log n)| O(n log n)| O(n²)      | O(log n) | No
Heap Sort       | O(n log n)| O(n log n)| O(n log n) | O(1)     | No
Counting Sort   | O(n + k)  | O(n + k)  | O(n + k)   | O(k)     | Yes
Radix Sort      | O(nk)     | O(nk)     | O(nk)      | O(n + k) | Yes

k = range of input values
```

### Search Algorithms
```
Algorithm           | Average   | Worst Case | Space    | Prerequisites
────────────────────┼───────────┼────────────┼──────────┼──────────────
Linear Search       | O(n)      | O(n)       | O(1)     | None
Binary Search       | O(log n)  | O(log n)   | O(1)     | Sorted array
Hash Table Search   | O(1)      | O(n)       | O(n)     | Hash function
Tree Search (BST)   | O(log n)  | O(n)       | O(1)     | Balanced tree
```

### Graph Algorithms
```
Algorithm                   | Time Complexity      | Space Complexity
────────────────────────────┼──────────────────────┼─────────────────
BFS/DFS                     | O(V + E)             | O(V)
Dijkstra's (Binary Heap)    | O((V + E) log V)     | O(V)
Dijkstra's (Fibonacci Heap) | O(E + V log V)       | O(V)
Bellman-Ford               | O(VE)                | O(V)
Floyd-Warshall             | O(V³)                | O(V²)
Kruskal's MST              | O(E log E)           | O(V)
Prim's MST                 | O(E + V log V)       | O(V)

V = vertices, E = edges
```

---

## Visual Complexity Comparisons

### Small Input Sizes (n ≤ 100)
```
Complexity    | n=10  | n=50  | n=100 | Practical Use
──────────────┼───────┼───────┼───────┼──────────────────
O(1)          | 1     | 1     | 1     | Hash table access
O(log n)      | 3     | 6     | 7     | Binary search
O(n)          | 10    | 50    | 100   | Linear scan
O(n log n)    | 33    | 282   | 664   | Efficient sorting
O(n²)         | 100   | 2,500 | 10,000| Brute force algorithms
```

### Large Input Sizes (n ≥ 1,000)
```
Complexity    | n=1K    | n=10K   | n=100K  | n=1M      | Feasible?
──────────────┼─────────┼─────────┼─────────┼───────────┼──────────
O(1)          | 1       | 1       | 1       | 1         | ✅ Always
O(log n)      | 10      | 13      | 17      | 20        | ✅ Always
O(n)          | 1K      | 10K     | 100K    | 1M        | ✅ Usually
O(n log n)    | 10K     | 133K    | 1.7M    | 20M       | ✅ Usually
O(n²)         | 1M      | 100M    | 10B     | 1T        | ❌ Large n
O(2ⁿ)         | ∞       | ∞       | ∞       | ∞         | ❌ Never
```

### Decision Tree for Algorithm Choice
```
Input Size → Small (≤100)  Medium (≤10K)  Large (≤1M)   Huge (>1M)
            ↓               ↓               ↓              ↓
Simple?  → O(n²) OK     → O(n log n)   → O(n log n)   → O(n) or O(log n)
Complex? → O(n log n)  → O(n log n)   → O(n) only    → O(log n) only
```

---

## Space Complexity Analysis

### Input Space vs Auxiliary Space
- **Input Space**: Memory for storing input data
- **Auxiliary Space**: Extra memory used by algorithm
- **Total Space**: Input Space + Auxiliary Space

### Common Space Complexities

#### O(1) - Constant Space
```python
def reverse_array_inplace(arr):
    """Reverses array using only a few variables"""
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    # Only uses left, right variables → O(1) space
```

#### O(log n) - Logarithmic Space
```python
def binary_search_recursive(arr, target, left=0, right=None):
    """Binary search using recursion"""
    if right is None:
        right = len(arr) - 1

    if left > right:
        return -1

    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)
    # Recursion depth = O(log n) → O(log n) space
```

#### O(n) - Linear Space
```python
def merge_sort(arr):
    """Merge sort using extra arrays"""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])     # O(n/2) space
    right = merge_sort(arr[mid:])    # O(n/2) space

    return merge(left, right)        # O(n) total space
```

### Space-Time Tradeoffs

#### Memoization Example
```python
# Time: O(2ⁿ), Space: O(n) - without memoization
def fibonacci_naive(n):
    if n <= 1:
        return n
    return fibonacci_naive(n-1) + fibonacci_naive(n-2)

# Time: O(n), Space: O(n) - with memoization
def fibonacci_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)
    return memo[n]

# Time: O(n), Space: O(1) - iterative approach
def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```

### Complexity Analysis Checklist

#### For Time Complexity:
1. **Count nested loops**: Each adds a factor of n
2. **Recursive calls**: Analyze recursion tree
3. **Data structure operations**: Know their complexities
4. **Dominant term**: Focus on fastest-growing term

#### For Space Complexity:
1. **Recursion depth**: Each call uses stack space
2. **Data structures created**: Arrays, hashmaps, etc.
3. **In-place vs out-of-place**: Modifying input vs creating new data
4. **Auxiliary space only**: Don't count input space

This comprehensive reference provides visual and tabular representations of complexity analysis to help understand performance characteristics of different algorithms and data structures.