# 🌐 Multi-Language Solution Examples

## 🌟 Overview

This comprehensive collection provides algorithm solutions in multiple programming languages, helping you understand how to implement the same concepts across different languages and choose the best language for specific problems.

## 🎯 Supported Languages

### 1. Python
**Strengths**: Readable syntax, rich libraries, great for algorithms
**Best For**: Prototyping, data analysis, machine learning

### 2. Java
**Strengths**: Strong typing, object-oriented, enterprise applications
**Best For**: Large-scale applications, enterprise development

### 3. C++
**Strengths**: High performance, memory control, competitive programming
**Best For**: Performance-critical applications, system programming

### 4. JavaScript
**Strengths**: Web development, asynchronous programming, dynamic typing
**Best For**: Web applications, frontend development, Node.js

### 5. Go
**Strengths**: Concurrency, simplicity, performance
**Best For**: Backend services, microservices, concurrent programming

### 6. Rust
**Strengths**: Memory safety, performance, systems programming
**Best For**: System programming, performance-critical applications

## 🎯 Problem Categories

### 1. Array Problems

#### Two Sum Problem
**Problem**: Find two numbers that sum to target

**Python Solution**:
```python
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

# Time: O(n), Space: O(n)
```

**Java Solution**:
```java
public int[] twoSum(int[] nums, int target) {
    Map<Integer, Integer> map = new HashMap<>();
    for (int i = 0; i < nums.length; i++) {
        int complement = target - nums[i];
        if (map.containsKey(complement)) {
            return new int[]{map.get(complement), i};
        }
        map.put(nums[i], i);
    }
    return new int[0];
}
// Time: O(n), Space: O(n)
```

**C++ Solution**:
```cpp
vector<int> twoSum(vector<int>& nums, int target) {
    unordered_map<int, int> map;
    for (int i = 0; i < nums.size(); i++) {
        int complement = target - nums[i];
        if (map.find(complement) != map.end()) {
            return {map[complement], i};
        }
        map[nums[i]] = i;
    }
    return {};
}
// Time: O(n), Space: O(n)
```

**JavaScript Solution**:
```javascript
function twoSum(nums, target) {
    const map = new Map();
    for (let i = 0; i < nums.length; i++) {
        const complement = target - nums[i];
        if (map.has(complement)) {
            return [map.get(complement), i];
        }
        map.set(nums[i], i);
    }
    return [];
}
// Time: O(n), Space: O(n)
```

**Go Solution**:
```go
func twoSum(nums []int, target int) []int {
    seen := make(map[int]int)
    for i, num := range nums {
        complement := target - num
        if idx, exists := seen[complement]; exists {
            return []int{idx, i}
        }
        seen[num] = i
    }
    return []int{}
}
// Time: O(n), Space: O(n)
```

**Rust Solution**:
```rust
use std::collections::HashMap;

fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
    let mut map = HashMap::new();
    for (i, &num) in nums.iter().enumerate() {
        let complement = target - num;
        if let Some(&idx) = map.get(&complement) {
            return vec![idx, i as i32];
        }
        map.insert(num, i as i32);
    }
    vec![]
}
// Time: O(n), Space: O(n)
```

### 2. String Problems

#### Valid Palindrome
**Problem**: Check if string is palindrome

**Python Solution**:
```python
def is_palindrome(s):
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    return cleaned == cleaned[::-1]

# Time: O(n), Space: O(n)
```

**Java Solution**:
```java
public boolean isPalindrome(String s) {
    StringBuilder cleaned = new StringBuilder();
    for (char c : s.toCharArray()) {
        if (Character.isLetterOrDigit(c)) {
            cleaned.append(Character.toLowerCase(c));
        }
    }
    return cleaned.toString().equals(cleaned.reverse().toString());
}
// Time: O(n), Space: O(n)
```

**C++ Solution**:
```cpp
bool isPalindrome(string s) {
    string cleaned;
    for (char c : s) {
        if (isalnum(c)) {
            cleaned += tolower(c);
        }
    }
    string reversed = cleaned;
    reverse(reversed.begin(), reversed.end());
    return cleaned == reversed;
}
// Time: O(n), Space: O(n)
```

**JavaScript Solution**:
```javascript
function isPalindrome(s) {
    const cleaned = s.toLowerCase().replace(/[^a-z0-9]/g, '');
    return cleaned === cleaned.split('').reverse().join('');
}
// Time: O(n), Space: O(n)
```

**Go Solution**:
```go
func isPalindrome(s string) bool {
    var cleaned strings.Builder
    for _, r := range s {
        if unicode.IsLetter(r) || unicode.IsDigit(r) {
            cleaned.WriteRune(unicode.ToLower(r))
        }
    }
    cleanedStr := cleaned.String()
    for i := 0; i < len(cleanedStr)/2; i++ {
        if cleanedStr[i] != cleanedStr[len(cleanedStr)-1-i] {
            return false
        }
    }
    return true
}
// Time: O(n), Space: O(n)
```

**Rust Solution**:
```rust
fn is_palindrome(s: String) -> bool {
    let cleaned: String = s.chars()
        .filter(|c| c.is_ascii_alphanumeric())
        .map(|c| c.to_ascii_lowercase())
        .collect();
    
    cleaned.chars().eq(cleaned.chars().rev())
}
// Time: O(n), Space: O(n)
```

### 3. Tree Problems

#### Binary Tree Inorder Traversal
**Problem**: Traverse binary tree in inorder

**Python Solution**:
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

# Time: O(n), Space: O(h) where h is height
```

**Java Solution**:
```java
public List<Integer> inorderTraversal(TreeNode root) {
    List<Integer> result = new ArrayList<>();
    inorder(root, result);
    return result;
}

private void inorder(TreeNode node, List<Integer> result) {
    if (node != null) {
        inorder(node.left, result);
        result.add(node.val);
        inorder(node.right, result);
    }
}
// Time: O(n), Space: O(h) where h is height
```

**C++ Solution**:
```cpp
vector<int> inorderTraversal(TreeNode* root) {
    vector<int> result;
    inorder(root, result);
    return result;
}

void inorder(TreeNode* node, vector<int>& result) {
    if (node) {
        inorder(node->left, result);
        result.push_back(node->val);
        inorder(node->right, result);
    }
}
// Time: O(n), Space: O(h) where h is height
```

**JavaScript Solution**:
```javascript
function inorderTraversal(root) {
    const result = [];
    
    function inorder(node) {
        if (node) {
            inorder(node.left);
            result.push(node.val);
            inorder(node.right);
        }
    }
    
    inorder(root);
    return result;
}
// Time: O(n), Space: O(h) where h is height
```

**Go Solution**:
```go
func inorderTraversal(root *TreeNode) []int {
    var result []int
    
    var inorder func(*TreeNode)
    inorder = func(node *TreeNode) {
        if node != nil {
            inorder(node.Left)
            result = append(result, node.Val)
            inorder(node.Right)
        }
    }
    
    inorder(root)
    return result
}
// Time: O(n), Space: O(h) where h is height
```

**Rust Solution**:
```rust
fn inorder_traversal(root: Option<Rc<RefCell<TreeNode>>>) -> Vec<i32> {
    let mut result = Vec::new();
    
    fn inorder(node: Option<Rc<RefCell<TreeNode>>>, result: &mut Vec<i32>) {
        if let Some(node) = node {
            inorder(node.borrow().left.clone(), result);
            result.push(node.borrow().val);
            inorder(node.borrow().right.clone(), result);
        }
    }
    
    inorder(root, &mut result);
    result
}
// Time: O(n), Space: O(h) where h is height
```

### 4. Graph Problems

#### Number of Islands
**Problem**: Count number of islands in 2D grid

**Python Solution**:
```python
def num_islands(grid):
    if not grid:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    islands = 0
    
    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            grid[r][c] == '0'):
            return
        
        grid[r][c] = '0'  # Mark as visited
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

# Time: O(m*n), Space: O(m*n)
```

**Java Solution**:
```java
public int numIslands(char[][] grid) {
    if (grid == null || grid.length == 0) return 0;
    
    int rows = grid.length;
    int cols = grid[0].length;
    int islands = 0;
    
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] == '1') {
                islands++;
                dfs(grid, r, c);
            }
        }
    }
    
    return islands;
}

private void dfs(char[][] grid, int r, int c) {
    if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length || 
        grid[r][c] == '0') {
        return;
    }
    
    grid[r][c] = '0';
    dfs(grid, r + 1, c);
    dfs(grid, r - 1, c);
    dfs(grid, r, c + 1);
    dfs(grid, r, c - 1);
}
// Time: O(m*n), Space: O(m*n)
```

**C++ Solution**:
```cpp
int numIslands(vector<vector<char>>& grid) {
    if (grid.empty()) return 0;
    
    int rows = grid.size();
    int cols = grid[0].size();
    int islands = 0;
    
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] == '1') {
                islands++;
                dfs(grid, r, c);
            }
        }
    }
    
    return islands;
}

void dfs(vector<vector<char>>& grid, int r, int c) {
    if (r < 0 || r >= grid.size() || c < 0 || c >= grid[0].size() || 
        grid[r][c] == '0') {
        return;
    }
    
    grid[r][c] = '0';
    dfs(grid, r + 1, c);
    dfs(grid, r - 1, c);
    dfs(grid, r, c + 1);
    dfs(grid, r, c - 1);
}
// Time: O(m*n), Space: O(m*n)
```

**JavaScript Solution**:
```javascript
function numIslands(grid) {
    if (!grid || grid.length === 0) return 0;
    
    const rows = grid.length;
    const cols = grid[0].length;
    let islands = 0;
    
    function dfs(r, c) {
        if (r < 0 || r >= rows || c < 0 || c >= cols || 
            grid[r][c] === '0') {
            return;
        }
        
        grid[r][c] = '0';
        dfs(r + 1, c);
        dfs(r - 1, c);
        dfs(r, c + 1);
        dfs(r, c - 1);
    }
    
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] === '1') {
                islands++;
                dfs(r, c);
            }
        }
    }
    
    return islands;
}
// Time: O(m*n), Space: O(m*n)
```

**Go Solution**:
```go
func numIslands(grid [][]byte) int {
    if len(grid) == 0 {
        return 0
    }
    
    rows, cols := len(grid), len(grid[0])
    islands := 0
    
    var dfs func(int, int)
    dfs = func(r, c int) {
        if r < 0 || r >= rows || c < 0 || c >= cols || 
           grid[r][c] == '0' {
            return
        }
        
        grid[r][c] = '0'
        dfs(r+1, c)
        dfs(r-1, c)
        dfs(r, c+1)
        dfs(r, c-1)
    }
    
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] == '1' {
                islands++
                dfs(r, c)
            }
        }
    }
    
    return islands
}
// Time: O(m*n), Space: O(m*n)
```

**Rust Solution**:
```rust
fn num_islands(grid: Vec<Vec<char>>) -> i32 {
    if grid.is_empty() {
        return 0;
    }
    
    let mut grid = grid;
    let rows = grid.len();
    let cols = grid[0].len();
    let mut islands = 0;
    
    fn dfs(grid: &mut Vec<Vec<char>>, r: usize, c: usize) {
        if r >= grid.len() || c >= grid[0].len() || grid[r][c] == '0' {
            return;
        }
        
        grid[r][c] = '0';
        if r > 0 { dfs(grid, r - 1, c); }
        if r < grid.len() - 1 { dfs(grid, r + 1, c); }
        if c > 0 { dfs(grid, r, c - 1); }
        if c < grid[0].len() - 1 { dfs(grid, r, c + 1); }
    }
    
    for r in 0..rows {
        for c in 0..cols {
            if grid[r][c] == '1' {
                islands += 1;
                dfs(&mut grid, r, c);
            }
        }
    }
    
    islands
}
// Time: O(m*n), Space: O(m*n)
```

## 🎯 Language-Specific Considerations

### Python
**Advantages**:
- Readable syntax
- Rich standard library
- Great for prototyping
- Excellent for data structures

**Considerations**:
- Slower execution
- Memory overhead
- GIL limitations

### Java
**Advantages**:
- Strong typing
- Platform independence
- Rich ecosystem
- Enterprise support

**Considerations**:
- Verbose syntax
- Memory overhead
- Slower startup

### C++
**Advantages**:
- High performance
- Memory control
- Rich standard library
- Competitive programming

**Considerations**:
- Complex syntax
- Memory management
- Platform dependent

### JavaScript
**Advantages**:
- Web development
- Asynchronous programming
- Dynamic typing
- Large ecosystem

**Considerations**:
- Single-threaded
- Type coercion
- Performance variations

### Go
**Advantages**:
- Simple syntax
- Excellent concurrency
- Fast compilation
- Good performance

**Considerations**:
- Limited generics
- Smaller ecosystem
- Learning curve

### Rust
**Advantages**:
- Memory safety
- High performance
- Zero-cost abstractions
- Systems programming

**Considerations**:
- Steep learning curve
- Complex ownership
- Smaller ecosystem

## 🎯 Language Selection Guide

### For Interviews
**Recommended**: Python, Java, C++
**Reason**: Most commonly used, well-supported

### For Competitive Programming
**Recommended**: C++, Python
**Reason**: Performance and ease of use

### For Web Development
**Recommended**: JavaScript, Python
**Reason**: Web ecosystem and backend support

### For System Programming
**Recommended**: C++, Rust, Go
**Reason**: Performance and system-level access

### For Data Science
**Recommended**: Python, R
**Reason**: Rich data science libraries

## 🎯 Best Practices

### 1. Code Style
- **Consistent formatting**: Use consistent indentation and spacing
- **Meaningful names**: Use descriptive variable and function names
- **Comments**: Add comments for complex logic
- **Documentation**: Document function purposes and parameters

### 2. Error Handling
- **Input validation**: Validate input parameters
- **Edge cases**: Handle edge cases appropriately
- **Error messages**: Provide clear error messages
- **Graceful degradation**: Handle errors gracefully

### 3. Performance
- **Algorithm choice**: Choose appropriate algorithms
- **Data structures**: Use appropriate data structures
- **Memory usage**: Consider memory usage
- **Time complexity**: Analyze time complexity

### 4. Testing
- **Unit tests**: Write unit tests for functions
- **Edge cases**: Test edge cases
- **Performance tests**: Test performance characteristics
- **Integration tests**: Test integration with other components

## 🎉 Language Mastery Checklist

### Basic Proficiency
- [ ] Can implement basic algorithms
- [ ] Understand language syntax
- [ ] Can handle basic data structures
- [ ] Can write clean, readable code

### Intermediate Proficiency
- [ ] Can implement complex algorithms
- [ ] Understand language-specific features
- [ ] Can optimize code performance
- [ ] Can handle advanced data structures

### Advanced Proficiency
- [ ] Can design custom algorithms
- [ ] Understand language internals
- [ ] Can optimize for specific use cases
- [ ] Can teach others the language

## 🚀 Final Tips

1. **Choose the right language**: Select based on requirements
2. **Master one language**: Focus on one language first
3. **Learn multiple languages**: Understand different paradigms
4. **Practice regularly**: Consistent practice is key
5. **Stay updated**: Keep up with language evolution

Remember: The best language is the one you know well and can use effectively to solve problems!
