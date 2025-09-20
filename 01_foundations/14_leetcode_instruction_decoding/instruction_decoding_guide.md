# 🔍 LeetCode Instruction Decoding Mastery Guide

## 🌟 Overview

LeetCode problem instructions are packed with crucial information that immediately tells you what you're dealing with. This comprehensive guide teaches you to decode instructions piece by piece, extract hidden clues, and identify the optimal approach before writing a single line of code.

## 🎯 The Instruction Decoding Framework

### Step 1: Problem Type Identification
**Goal**: Identify the core problem type within the first 30 seconds

#### Key Indicators:
- **Array/String Problems**: "Given an array/string..."
- **Tree Problems**: "Given a binary tree..."
- **Graph Problems**: "Given a graph/network..."
- **Dynamic Programming**: "Find the maximum/minimum..."
- **Backtracking**: "Generate all possible..."

#### Example Analysis:
```
"Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target."

🔍 DECODING:
- Problem Type: Array + Hash Table
- Key Words: "indices", "two numbers", "add up"
- Approach: Two Sum pattern
- Data Structure: Hash map for O(1) lookup
```

### Step 2: Constraint Analysis
**Goal**: Extract all constraints and their implications

#### Constraint Categories:

##### Input Size Constraints
- **Small (n ≤ 100)**: Brute force acceptable
- **Medium (n ≤ 1000)**: O(n²) algorithms acceptable
- **Large (n ≤ 10⁵)**: Need O(n log n) or better
- **Very Large (n ≤ 10⁶)**: Need O(n) or O(log n)

##### Value Range Constraints
- **Small integers**: Can use array as hash table
- **Large integers**: Need proper hash table
- **Negative numbers**: Affects sorting and comparisons
- **Floating point**: Precision considerations

##### Special Constraints
- **Sorted input**: Binary search applicable
- **Unique elements**: Set operations possible
- **No duplicates**: Affects algorithm choice
- **Multiple solutions**: Return any/all solutions

#### Example Analysis:
```
"Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target.

Constraints:
- 2 ≤ nums.length ≤ 10⁴
- -10⁹ ≤ nums[i] ≤ 10⁹
- -10⁹ ≤ target ≤ 10⁹
- Only one valid answer exists."

🔍 DECODING:
- Array size: 10⁴ → O(n²) acceptable, but O(n) preferred
- Value range: ±10⁹ → Need proper hash table (not array)
- Unique answer: Can return immediately when found
- No sorting mentioned: Array is unsorted
```

### Step 3: Output Format Analysis
**Goal**: Understand exactly what needs to be returned

#### Output Types:
- **Single value**: Integer, boolean, string
- **Array/List**: Indices, values, subarrays
- **Multiple values**: Tuple, custom object
- **All solutions**: List of all valid solutions
- **Count only**: Number of solutions

#### Example Analysis:
```
"Return indices of the two numbers such that they add up to target."

🔍 DECODING:
- Output: Array of indices (not values)
- Format: [index1, index2]
- Order: Usually doesn't matter unless specified
- Edge case: What if no solution exists?
```

### Step 4: Edge Case Identification
**Goal**: Identify all edge cases from the problem statement

#### Common Edge Cases:
- **Empty input**: Empty array, null string
- **Single element**: Array with one element
- **Two elements**: Minimum valid input
- **All same elements**: No variation
- **No solution**: Impossible constraints
- **Multiple solutions**: Which one to return?

#### Example Analysis:
```
"Given an array of integers nums and an integer target..."

🔍 EDGE CASES TO CONSIDER:
- Empty array: nums = []
- Single element: nums = [5] (can't form pair)
- No solution: nums = [1, 2], target = 5
- Multiple solutions: nums = [1, 2, 3], target = 3
- Negative numbers: nums = [-1, -2], target = -3
```

### Step 5: Algorithm Pattern Recognition
**Goal**: Identify the algorithm pattern from keywords and structure

#### Pattern Keywords:

##### Two Pointers
- **Keywords**: "sorted array", "palindrome", "container"
- **Structure**: Two indices moving towards each other
- **Complexity**: O(n) time, O(1) space

##### Sliding Window
- **Keywords**: "subarray", "substring", "window", "consecutive"
- **Structure**: Fixed or variable window size
- **Complexity**: O(n) time, O(1) space

##### Hash Table
- **Keywords**: "find", "lookup", "frequency", "duplicate"
- **Structure**: Key-value mapping for fast lookup
- **Complexity**: O(n) time, O(n) space

##### Binary Search
- **Keywords**: "sorted", "find", "search", "peak"
- **Structure**: Divide and conquer on sorted data
- **Complexity**: O(log n) time, O(1) space

##### Dynamic Programming
- **Keywords**: "maximum", "minimum", "optimal", "count"
- **Structure**: Overlapping subproblems, optimal substructure
- **Complexity**: O(n) to O(n²) time, O(n) to O(n²) space

##### Backtracking
- **Keywords**: "generate", "all possible", "permutation", "combination"
- **Structure**: Recursive exploration with pruning
- **Complexity**: O(2^n) to O(n!) time, O(n) space

#### Example Analysis:
```
"Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target."

🔍 PATTERN RECOGNITION:
- "find two numbers": Two elements problem
- "add up to target": Sum-based problem
- "return indices": Need to track positions
- Pattern: Two Sum (Hash Table approach)
- Alternative: Two Pointers (if sorted)
```

## 🎯 Instruction Decoding Examples

### Example 1: Two Sum
```
Problem Statement:
"Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, 
and you may not use the same element twice.

You can return the answer in any order."

Constraints:
- 2 ≤ nums.length ≤ 10⁴
- -10⁹ ≤ nums[i] ≤ 10⁹
- -10⁹ ≤ target ≤ 10⁹
- Only one valid answer exists.
```

#### 🔍 Complete Decoding:

**Step 1: Problem Type**
- **Type**: Array + Hash Table
- **Core**: Find two elements that sum to target
- **Output**: Indices of the two elements

**Step 2: Constraints Analysis**
- **Array size**: 10⁴ → O(n²) acceptable, O(n) preferred
- **Value range**: ±10⁹ → Need proper hash table
- **Unique answer**: Can return immediately when found
- **No same element**: Can't use same index twice

**Step 3: Output Format**
- **Format**: Array of two indices [i, j]
- **Order**: Any order acceptable
- **Edge case**: Guaranteed to have solution

**Step 4: Edge Cases**
- **Minimum size**: 2 elements (constraint)
- **No solution**: Not possible (guaranteed)
- **Multiple solutions**: Only one exists

**Step 5: Algorithm Pattern**
- **Primary**: Hash Table (O(n) time, O(n) space)
- **Alternative**: Two Pointers (if sorted, O(n log n) time)
- **Brute Force**: Nested loops (O(n²) time)

**🎯 Final Approach**: Hash Table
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

### Example 2: Valid Parentheses
```
Problem Statement:
"Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', 
determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type."

Constraints:
- 1 ≤ s.length ≤ 10⁴
- s consists of parentheses only '()[]{}'.
```

#### 🔍 Complete Decoding:

**Step 1: Problem Type**
- **Type**: String + Stack
- **Core**: Validate bracket matching
- **Output**: Boolean (valid/invalid)

**Step 2: Constraints Analysis**
- **String length**: 10⁴ → O(n) algorithm needed
- **Characters**: Only brackets → No other characters
- **Minimum length**: 1 → Handle single character

**Step 3: Output Format**
- **Format**: Boolean (True/False)
- **Meaning**: True if valid, False if invalid

**Step 4: Edge Cases**
- **Single character**: "(" → False
- **Empty string**: Not possible (constraint)
- **Mismatched brackets**: "([)]" → False
- **Unclosed brackets**: "(((" → False

**Step 5: Algorithm Pattern**
- **Pattern**: Stack-based validation
- **Logic**: Push opening brackets, pop on closing
- **Complexity**: O(n) time, O(n) space

**🎯 Final Approach**: Stack
```python
def is_valid(s):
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

### Example 3: Binary Tree Inorder Traversal
```
Problem Statement:
"Given the root of a binary tree, return the inorder traversal of its nodes' values."

Constraints:
- The number of nodes in the tree is in the range [0, 100].
- -100 ≤ Node.val ≤ 100
```

#### 🔍 Complete Decoding:

**Step 1: Problem Type**
- **Type**: Tree + Traversal
- **Core**: Inorder traversal of binary tree
- **Output**: List of node values

**Step 2: Constraints Analysis**
- **Tree size**: 0-100 nodes → Small tree, any approach works
- **Node values**: -100 to 100 → No special handling needed
- **Empty tree**: 0 nodes → Return empty list

**Step 3: Output Format**
- **Format**: List of integers
- **Order**: Inorder (left-root-right)
- **Edge case**: Empty tree → Empty list

**Step 4: Edge Cases**
- **Empty tree**: root = None → Return []
- **Single node**: root = TreeNode(1) → Return [1]
- **Left-skewed**: Only left children
- **Right-skewed**: Only right children

**Step 5: Algorithm Pattern**
- **Pattern**: Tree traversal (DFS)
- **Approaches**: Recursive, Iterative, Morris
- **Complexity**: O(n) time, O(h) space (h = height)

**🎯 Final Approach**: Recursive DFS
```python
def inorder_traversal(root):
    result = []
    
    def inorder(node):
        if node:
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)
    
    inorder(root)
    return result
```

## 🎯 Advanced Decoding Techniques

### 1. Hidden Clues Detection
**Look for subtle hints in the problem statement:**

#### Time Complexity Hints
- **"Efficient"**: Need optimal solution
- **"Large dataset"**: Need O(n) or better
- **"Real-time"**: Need fast algorithm

#### Space Complexity Hints
- **"In-place"**: O(1) extra space
- **"Constant space"**: O(1) extra space
- **"Memory efficient"**: Minimize space usage

#### Algorithm Hints
- **"Sorted"**: Binary search applicable
- **"Unique"**: Set operations possible
- **"All possible"**: Backtracking needed

### 2. Constraint Translation
**Translate constraints into algorithm requirements:**

#### Size Constraints → Time Complexity
- **n ≤ 100**: O(n³) acceptable
- **n ≤ 1000**: O(n²) acceptable
- **n ≤ 10⁴**: O(n log n) preferred
- **n ≤ 10⁵**: O(n) required
- **n ≤ 10⁶**: O(n) or O(log n) required

#### Value Constraints → Data Structure
- **Small integers**: Array as hash table
- **Large integers**: Proper hash table
- **Negative numbers**: Handle in comparisons
- **Floating point**: Precision considerations

### 3. Pattern Recognition from Examples
**Analyze examples to understand the pattern:**

#### Example Analysis:
```
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

🔍 PATTERN RECOGNITION:
- Input: Unsorted array
- Output: Indices (not values)
- Logic: Sum of two elements equals target
- Approach: Hash table for O(n) solution
```

### 4. Edge Case Prediction
**Predict edge cases from constraints:**

#### Common Edge Cases by Problem Type:

##### Array Problems
- Empty array: []
- Single element: [1]
- Two elements: [1, 2]
- All same: [1, 1, 1]
- No solution: Impossible constraints

##### String Problems
- Empty string: ""
- Single character: "a"
- Two characters: "ab"
- All same: "aaa"
- Special characters: "!@#$"

##### Tree Problems
- Empty tree: None
- Single node: TreeNode(1)
- Two nodes: TreeNode(1, TreeNode(2), None)
- Skewed tree: Only left or right children
- Perfect tree: All levels full

##### Graph Problems
- Empty graph: {}
- Single node: {1: []}
- Two nodes: {1: [2], 2: [1]}
- Disconnected: Multiple components
- Cycle: Circular path

## 🎯 Instruction Decoding Checklist

### Pre-Coding Checklist
- [ ] **Problem Type**: Array/String/Tree/Graph/DP/Backtracking
- [ ] **Input Constraints**: Size, value range, special properties
- [ ] **Output Format**: Single value, array, multiple values
- [ ] **Edge Cases**: Empty input, single element, no solution
- [ ] **Algorithm Pattern**: Two pointers, sliding window, hash table, etc.
- [ ] **Time Complexity**: Required based on constraints
- [ ] **Space Complexity**: Allowed based on requirements
- [ ] **Special Requirements**: In-place, constant space, etc.

### During Coding Checklist
- [ ] **Handle Edge Cases**: Empty input, single element
- [ ] **Validate Input**: Check constraints
- [ ] **Choose Data Structure**: Based on requirements
- [ ] **Implement Algorithm**: Following identified pattern
- [ ] **Test Examples**: Verify with given examples
- [ ] **Check Complexity**: Ensure optimal solution

### Post-Coding Checklist
- [ ] **Test Edge Cases**: Empty, single, extreme values
- [ ] **Verify Output Format**: Match expected format
- [ ] **Check Time Complexity**: Meet requirements
- [ ] **Check Space Complexity**: Within limits
- [ ] **Handle Errors**: Graceful error handling
- [ ] **Code Readability**: Clear variable names, comments

## 🚀 Practice Exercises

### Exercise 1: Decode This Problem
```
"Given a string s, find the length of the longest substring 
without repeating characters."

Constraints:
- 0 ≤ s.length ≤ 5 × 10⁴
- s consists of English letters, digits, symbols and spaces.

🔍 DECODE THIS PROBLEM:
1. Problem Type: ?
2. Constraints Analysis: ?
3. Output Format: ?
4. Edge Cases: ?
5. Algorithm Pattern: ?
```

### Exercise 2: Decode This Problem
```
"Given an array of integers nums, return all the triplets 
[nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, 
and nums[i] + nums[j] + nums[k] == 0."

Constraints:
- 3 ≤ nums.length ≤ 3000
- -10⁵ ≤ nums[i] ≤ 10⁵

🔍 DECODE THIS PROBLEM:
1. Problem Type: ?
2. Constraints Analysis: ?
3. Output Format: ?
4. Edge Cases: ?
5. Algorithm Pattern: ?
```

### Exercise 3: Decode This Problem
```
"Given the root of a binary tree, return its maximum depth."

Constraints:
- The number of nodes in the tree is in the range [0, 10⁴].
- -100 ≤ Node.val ≤ 100

🔍 DECODE THIS PROBLEM:
1. Problem Type: ?
2. Constraints Analysis: ?
3. Output Format: ?
4. Edge Cases: ?
5. Algorithm Pattern: ?
```

## 🎉 Mastery Checklist

### Basic Decoding Skills
- [ ] Can identify problem type within 30 seconds
- [ ] Can extract all constraints and their implications
- [ ] Can determine output format and requirements
- [ ] Can identify common edge cases
- [ ] Can recognize basic algorithm patterns

### Advanced Decoding Skills
- [ ] Can detect hidden clues in problem statements
- [ ] Can translate constraints to algorithm requirements
- [ ] Can predict edge cases from constraints
- [ ] Can recognize complex algorithm patterns
- [ ] Can optimize based on constraint analysis

### Expert Decoding Skills
- [ ] Can decode any LeetCode problem in under 60 seconds
- [ ] Can identify optimal approach before coding
- [ ] Can handle complex constraint combinations
- [ ] Can predict test cases and edge cases
- [ ] Can teach others instruction decoding techniques

## 🚀 Final Tips

1. **Practice Daily**: Decode 5-10 problems daily without coding
2. **Time Yourself**: Aim for 30-60 seconds per problem
3. **Pattern Recognition**: Build a mental library of patterns
4. **Constraint Analysis**: Always analyze constraints first
5. **Edge Case Thinking**: Always consider edge cases
6. **Example Analysis**: Use examples to understand patterns
7. **Complexity Awareness**: Always consider time/space complexity

Remember: The ability to decode LeetCode instructions quickly and accurately is a crucial skill that will significantly improve your problem-solving speed and accuracy!
