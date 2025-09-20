# 🧮 Comprehensive Algorithms Guide

## 🌟 Overview

This comprehensive guide covers all major algorithms used in LeetCode problems, organized by data structure and complexity. Each algorithm includes implementation details, use cases, and the data structures required.

## 📚 Algorithm Categories by Data Structure

### 1. Array-Based Algorithms

#### Sorting Algorithms
**Data Structures Used**: Arrays, Heaps
**Complexity**: O(n log n) to O(n²)

##### Quick Sort
```python
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)
```

##### Merge Sort
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result
```

##### Heap Sort
```python
def heap_sort(arr):
    n = len(arr)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # Extract elements from heap
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    
    return arr

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)
```

#### Searching Algorithms
**Data Structures Used**: Arrays, Hash Tables
**Complexity**: O(log n) to O(n)

##### Binary Search
```python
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
```

##### Linear Search
```python
def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1
```

#### Two Pointers Technique
**Data Structures Used**: Arrays, Strings
**Complexity**: O(n)

##### Two Sum (Sorted Array)
```python
def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return []
```

##### Remove Duplicates
```python
def remove_duplicates(arr):
    if not arr:
        return 0
    
    write_index = 1
    for read_index in range(1, len(arr)):
        if arr[read_index] != arr[read_index - 1]:
            arr[write_index] = arr[read_index]
            write_index += 1
    
    return write_index
```

#### Sliding Window Technique
**Data Structures Used**: Arrays, Strings, Hash Tables
**Complexity**: O(n)

##### Maximum Sum Subarray
```python
def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

##### Longest Substring Without Repeating Characters
```python
def longest_substring_without_repeating(s):
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

### 2. String-Based Algorithms

#### Pattern Matching
**Data Structures Used**: Strings, Arrays, Hash Tables
**Complexity**: O(n + m)

##### KMP Algorithm
```python
def kmp_search(text, pattern):
    def build_lps(pattern):
        lps = [0] * len(pattern)
        length = 0
        i = 1
        
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        
        return lps
    
    lps = build_lps(pattern)
    i = j = 0
    
    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
        
        if j == len(pattern):
            return i - j
        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    
    return -1
```

##### Rabin-Karp Algorithm
```python
def rabin_karp_search(text, pattern):
    def hash_string(s):
        hash_value = 0
        for char in s:
            hash_value = (hash_value * 256 + ord(char)) % 101
        return hash_value
    
    pattern_hash = hash_string(pattern)
    text_hash = hash_string(text[:len(pattern)])
    
    for i in range(len(text) - len(pattern) + 1):
        if text_hash == pattern_hash:
            if text[i:i+len(pattern)] == pattern:
                return i
        
        if i < len(text) - len(pattern):
            text_hash = (text_hash - ord(text[i]) * pow(256, len(pattern)-1)) % 101
            text_hash = (text_hash * 256 + ord(text[i + len(pattern)])) % 101
    
    return -1
```

#### String Manipulation
**Data Structures Used**: Strings, Stacks
**Complexity**: O(n)

##### Valid Parentheses
```python
def is_valid_parentheses(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
        else:
            stack.append(char)
    
    return not stack
```

##### Reverse String
```python
def reverse_string(s):
    left, right = 0, len(s) - 1
    
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    
    return s
```

### 3. Tree-Based Algorithms

#### Tree Traversal
**Data Structures Used**: Trees, Stacks, Queues
**Complexity**: O(n)

##### Depth-First Search (DFS)
```python
def dfs_preorder(root):
    if not root:
        return []
    
    result = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        result.append(node.val)
        
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return result

def dfs_inorder(root):
    result = []
    stack = []
    current = root
    
    while stack or current:
        while current:
            stack.append(current)
            current = current.left
        
        current = stack.pop()
        result.append(current.val)
        current = current.right
    
    return result

def dfs_postorder(root):
    if not root:
        return []
    
    result = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        result.append(node.val)
        
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    
    return result[::-1]
```

##### Breadth-First Search (BFS)
```python
def bfs_level_order(root):
    if not root:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        level_size = len(queue)
        level_nodes = []
        
        for _ in range(level_size):
            node = queue.pop(0)
            level_nodes.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level_nodes)
    
    return result
```

#### Tree Construction
**Data Structures Used**: Trees, Arrays, Stacks
**Complexity**: O(n)

##### Construct Binary Tree from Preorder and Inorder
```python
def build_tree(preorder, inorder):
    if not preorder or not inorder:
        return None
    
    root_val = preorder[0]
    root = TreeNode(root_val)
    
    root_index = inorder.index(root_val)
    
    root.left = build_tree(preorder[1:root_index+1], inorder[:root_index])
    root.right = build_tree(preorder[root_index+1:], inorder[root_index+1:])
    
    return root
```

##### Serialize and Deserialize Binary Tree
```python
def serialize(root):
    def dfs(node):
        if not node:
            vals.append("null")
        else:
            vals.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
    
    vals = []
    dfs(root)
    return ",".join(vals)

def deserialize(data):
    def dfs():
        val = next(vals)
        if val == "null":
            return None
        node = TreeNode(int(val))
        node.left = dfs()
        node.right = dfs()
        return node
    
    vals = iter(data.split(","))
    return dfs()
```

### 4. Graph-Based Algorithms

#### Graph Traversal
**Data Structures Used**: Graphs, Stacks, Queues, Sets
**Complexity**: O(V + E)

##### Depth-First Search (Graph)
```python
def dfs_graph(graph, start):
    visited = set()
    result = []
    
    def dfs_helper(node):
        visited.add(node)
        result.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs_helper(neighbor)
    
    dfs_helper(start)
    return result

def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    result = []
    
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return result
```

##### Breadth-First Search (Graph)
```python
def bfs_graph(graph, start):
    visited = set()
    queue = [start]
    result = []
    
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return result
```

#### Shortest Path Algorithms
**Data Structures Used**: Graphs, Heaps, Priority Queues
**Complexity**: O((V + E) log V)

##### Dijkstra's Algorithm
```python
import heapq

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    
    while pq:
        current_dist, current = heapq.heappop(pq)
        
        if current_dist > distances[current]:
            continue
        
        for neighbor, weight in graph[current]:
            distance = current_dist + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances
```

##### Bellman-Ford Algorithm
```python
def bellman_ford(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    for _ in range(len(graph) - 1):
        for node in graph:
            for neighbor, weight in graph[node]:
                if distances[node] + weight < distances[neighbor]:
                    distances[neighbor] = distances[node] + weight
    
    # Check for negative cycles
    for node in graph:
        for neighbor, weight in graph[node]:
            if distances[node] + weight < distances[neighbor]:
                return None  # Negative cycle detected
    
    return distances
```

#### Topological Sort
**Data Structures Used**: Graphs, Stacks, Queues
**Complexity**: O(V + E)

##### Kahn's Algorithm
```python
def topological_sort_kahn(graph):
    in_degree = {node: 0 for node in graph}
    
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1
    
    queue = [node for node in in_degree if in_degree[node] == 0]
    result = []
    
    while queue:
        node = queue.pop(0)
        result.append(node)
        
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == len(graph) else []
```

##### DFS-based Topological Sort
```python
def topological_sort_dfs(graph):
    visited = set()
    stack = []
    
    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
        stack.append(node)
    
    for node in graph:
        if node not in visited:
            dfs(node)
    
    return stack[::-1]
```

### 5. Hash Table-Based Algorithms

#### Hash Table Operations
**Data Structures Used**: Hash Tables, Arrays
**Complexity**: O(1) average, O(n) worst case

##### Two Sum
```python
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

##### Group Anagrams
```python
def group_anagrams(strs):
    groups = {}
    
    for s in strs:
        key = ''.join(sorted(s))
        if key not in groups:
            groups[key] = []
        groups[key].append(s)
    
    return list(groups.values())
```

##### Longest Consecutive Sequence
```python
def longest_consecutive(nums):
    num_set = set(nums)
    longest = 0
    
    for num in num_set:
        if num - 1 not in num_set:
            current_num = num
            current_length = 1
            
            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1
            
            longest = max(longest, current_length)
    
    return longest
```

### 6. Dynamic Programming Algorithms

#### 1D Dynamic Programming
**Data Structures Used**: Arrays, Hash Tables
**Complexity**: O(n)

##### Fibonacci
```python
def fibonacci(n):
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1
```

##### Climbing Stairs
```python
def climb_stairs(n):
    if n <= 2:
        return n
    
    prev2, prev1 = 1, 2
    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1
```

##### House Robber
```python
def rob(nums):
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        current = max(prev1, prev2 + nums[i])
        prev2, prev1 = prev1, current
    
    return prev1
```

#### 2D Dynamic Programming
**Data Structures Used**: 2D Arrays
**Complexity**: O(m × n)

##### Longest Common Subsequence
```python
def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]
```

##### Edit Distance
```python
def edit_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    
    return dp[m][n]
```

### 7. Greedy Algorithms

#### Greedy Selection
**Data Structures Used**: Arrays, Heaps, Priority Queues
**Complexity**: O(n log n)

##### Activity Selection
```python
def activity_selection(activities):
    activities.sort(key=lambda x: x[1])  # Sort by end time
    selected = [activities[0]]
    
    for activity in activities[1:]:
        if activity[0] >= selected[-1][1]:
            selected.append(activity)
    
    return selected
```

##### Fractional Knapsack
```python
def fractional_knapsack(items, capacity):
    items.sort(key=lambda x: x[1]/x[0], reverse=True)  # Sort by value/weight ratio
    
    total_value = 0
    for weight, value in items:
        if capacity >= weight:
            total_value += value
            capacity -= weight
        else:
            total_value += value * (capacity / weight)
            break
    
    return total_value
```

##### Minimum Spanning Tree (Kruskal's)
```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        
        return True

def kruskal_mst(edges, n):
    edges.sort(key=lambda x: x[2])  # Sort by weight
    uf = UnionFind(n)
    mst = []
    
    for u, v, weight in edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            if len(mst) == n - 1:
                break
    
    return mst
```

### 8. Backtracking Algorithms

#### Backtracking with Pruning
**Data Structures Used**: Arrays, Stacks, Sets
**Complexity**: O(2^n) to O(n!)

##### N-Queens
```python
def solve_n_queens(n):
    def is_safe(board, row, col):
        for i in range(row):
            if board[i] == col or abs(board[i] - col) == abs(i - row):
                return False
        return True
    
    def backtrack(board, row):
        if row == n:
            result.append(board[:])
            return
        
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(board, row + 1)
                board[row] = -1
    
    result = []
    board = [-1] * n
    backtrack(board, 0)
    return result
```

##### Generate Parentheses
```python
def generate_parentheses(n):
    def backtrack(current, open_count, close_count):
        if len(current) == 2 * n:
            result.append(current)
            return
        
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)
    
    result = []
    backtrack('', 0, 0)
    return result
```

##### Subsets
```python
def subsets(nums):
    def backtrack(start, current):
        result.append(current[:])
        
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()
    
    result = []
    backtrack(0, [])
    return result
```

## 🎯 Algorithm-Data Structure Mapping

### Data Structure → Algorithms

#### Arrays
- **Sorting**: Quick Sort, Merge Sort, Heap Sort, Bubble Sort
- **Searching**: Binary Search, Linear Search
- **Two Pointers**: Two Sum, Remove Duplicates, Container With Most Water
- **Sliding Window**: Maximum Sum Subarray, Longest Substring
- **Dynamic Programming**: Fibonacci, Climbing Stairs, House Robber

#### Strings
- **Pattern Matching**: KMP, Rabin-Karp, Boyer-Moore
- **String Manipulation**: Reverse, Valid Parentheses, Palindrome
- **Parsing**: Expression Evaluation, Calculator
- **Encoding/Decoding**: Run-Length Encoding, Huffman Coding

#### Linked Lists
- **Traversal**: Iterative, Recursive
- **Manipulation**: Reverse, Merge, Sort
- **Detection**: Cycle Detection, Intersection
- **Construction**: From Array, Serialization

#### Trees
- **Traversal**: Preorder, Inorder, Postorder, Level Order
- **Construction**: From Arrays, Serialization
- **Operations**: Insert, Delete, Search
- **Special Trees**: BST, AVL, Red-Black, Trie

#### Graphs
- **Traversal**: DFS, BFS
- **Shortest Path**: Dijkstra, Bellman-Ford, Floyd-Warshall
- **Topological Sort**: Kahn's, DFS-based
- **Minimum Spanning Tree**: Kruskal's, Prim's
- **Cycle Detection**: DFS, Union-Find

#### Hash Tables
- **Lookup**: O(1) average case
- **Grouping**: Group Anagrams, Group by Key
- **Frequency**: Count Elements, Find Duplicates
- **Caching**: LRU Cache, Memoization

#### Stacks
- **Expression Evaluation**: Infix to Postfix, Calculator
- **Parentheses**: Valid Parentheses, Generate Parentheses
- **Monotonic**: Next Greater Element, Largest Rectangle
- **DFS**: Tree Traversal, Graph Traversal

#### Queues
- **BFS**: Tree Level Order, Graph BFS
- **Priority Queues**: Dijkstra, A* Search
- **Sliding Window**: Maximum in Window
- **Scheduling**: Task Scheduling, Process Management

#### Heaps
- **Priority Queues**: Top K Elements, Merge K Lists
- **Sorting**: Heap Sort
- **Selection**: Find Median, Find Kth Largest
- **Scheduling**: Task Scheduling, Process Management

## 🎯 Complexity Analysis Summary

### Time Complexity Ranges
- **O(1)**: Hash table operations, array access
- **O(log n)**: Binary search, balanced tree operations
- **O(n)**: Linear search, single pass algorithms
- **O(n log n)**: Sorting, divide and conquer
- **O(n²)**: Nested loops, bubble sort
- **O(2^n)**: Subset generation, exponential algorithms
- **O(n!)**: Permutation generation, factorial algorithms

### Space Complexity Ranges
- **O(1)**: In-place algorithms, constant space
- **O(log n)**: Recursive call stack, balanced tree height
- **O(n)**: Linear space, arrays, hash tables
- **O(n²)**: 2D arrays, adjacency matrices
- **O(2^n)**: Exponential space, subset storage

## 🚀 Learning Path Recommendations

### Beginner Path
1. **Arrays**: Linear search, basic sorting
2. **Strings**: Basic manipulation, simple patterns
3. **Hash Tables**: Two sum, frequency counting
4. **Stacks**: Valid parentheses, basic operations

### Intermediate Path
1. **Trees**: DFS/BFS traversal, basic construction
2. **Graphs**: DFS/BFS, simple shortest path
3. **Dynamic Programming**: 1D DP, basic patterns
4. **Two Pointers**: Sorted array problems

### Advanced Path
1. **Advanced Trees**: BST operations, complex construction
2. **Advanced Graphs**: Shortest path algorithms, MST
3. **Advanced DP**: 2D DP, complex state machines
4. **Backtracking**: N-Queens, complex generation

### Expert Path
1. **System Design**: Large-scale algorithms
2. **Competitive Programming**: Advanced techniques
3. **Research Algorithms**: Cutting-edge methods
4. **Optimization**: Performance tuning, parallel algorithms

This comprehensive algorithms guide provides a complete reference for all major algorithms used in LeetCode problems, organized by data structure and complexity level.
