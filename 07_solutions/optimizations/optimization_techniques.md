# ⚡ Optimization Techniques & Examples

## 🌟 Overview

This guide covers advanced optimization techniques for algorithms and data structures, helping you write highly efficient code for real-world applications.

## 🎯 Optimization Categories

### 1. Time Complexity Optimization
- **Algorithm Selection**: Choose optimal algorithms
- **Data Structure Optimization**: Use efficient data structures
- **Caching**: Implement intelligent caching
- **Parallel Processing**: Use multi-threading

### 2. Space Complexity Optimization
- **In-Place Algorithms**: Modify input without extra space
- **Space-Efficient Data Structures**: Use compressed representations
- **Memory Pooling**: Reuse memory allocations
- **Lazy Evaluation**: Compute values on-demand

### 3. Cache Optimization
- **Cache-Friendly Algorithms**: Optimize memory access patterns
- **Data Locality**: Keep related data together
- **Prefetching**: Preload data into cache
- **Memory Alignment**: Align data for optimal access

## 🎯 Optimization Examples

### 1. Two Sum Optimization
**Original**: O(n²) brute force
**Optimized**: O(n) hash map

```python
# Original O(n²)
def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []

# Optimized O(n)
def two_sum_optimized(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

### 2. Fibonacci Optimization
**Original**: O(2^n) recursive
**Optimized**: O(n) iterative

```python
# Original O(2^n)
def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

# Optimized O(n)
def fibonacci_optimized(n):
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1
```

### 3. Matrix Multiplication Optimization
**Original**: O(n³) standard
**Optimized**: O(n^2.81) Strassen

```python
# Standard O(n³)
def matrix_multiply_standard(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    
    return C

# Strassen O(n^2.81) - simplified version
def matrix_multiply_strassen(A, B):
    n = len(A)
    if n <= 2:
        return matrix_multiply_standard(A, B)
    
    # Divide matrices into quarters
    # Implement Strassen's algorithm
    # (Simplified for brevity)
    pass
```

## 🎯 Optimization Techniques

### 1. Memoization
**Purpose**: Cache results of expensive computations
**Example**: Fibonacci with memoization

```python
def fibonacci_memoized(n, memo={}):
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memoized(n-1, memo) + fibonacci_memoized(n-2, memo)
    return memo[n]
```

### 2. Dynamic Programming
**Purpose**: Solve problems by breaking them into subproblems
**Example**: Longest Common Subsequence

```python
def lcs_dp(text1, text2):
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

### 3. Sliding Window
**Purpose**: Optimize subarray/substring problems
**Example**: Maximum sum subarray

```python
def max_sum_subarray(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i-k] + nums[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

### 4. Two Pointers
**Purpose**: Optimize array problems with sorted data
**Example**: Two sum in sorted array

```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    
    while left < right:
        current_sum = nums[left] + nums[right]
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return []
```

## 🎯 Performance Measurement

### 1. Time Complexity Analysis
- **Big O Notation**: Asymptotic analysis
- **Amortized Analysis**: Average-case performance
- **Worst-Case Analysis**: Guaranteed performance

### 2. Space Complexity Analysis
- **Auxiliary Space**: Extra space used
- **Input Space**: Space for input data
- **Total Space**: Complete space usage

### 3. Real-World Performance
- **Benchmarking**: Performance testing
- **Profiling**: Performance analysis
- **Monitoring**: Runtime performance

## 🎯 Optimization Best Practices

### 1. Profile First
- **Measure**: Identify bottlenecks
- **Analyze**: Understand performance characteristics
- **Optimize**: Focus on critical sections

### 2. Choose Right Algorithms
- **Match**: Select appropriate algorithms
- **Consider**: Time vs space trade-offs
- **Evaluate**: Performance characteristics

### 3. Use Efficient Data Structures
- **Select**: Choose appropriate structures
- **Optimize**: Consider access patterns
- **Cache**: Optimize for cache performance

### 4. Implement Efficiently
- **Avoid**: Premature optimization
- **Use**: Built-in optimized functions
- **Minimize**: Memory allocations

## 🎉 Optimization Mastery Checklist

### Technical Skills
- [ ] Can analyze time/space complexity
- [ ] Can optimize algorithms for better performance
- [ ] Can implement space-efficient solutions
- [ ] Can optimize for cache performance

### Practical Skills
- [ ] Can profile and identify bottlenecks
- [ ] Can apply appropriate optimization techniques
- [ ] Can measure and validate optimizations
- [ ] Can optimize for real-world constraints

### Advanced Skills
- [ ] Can design custom optimization algorithms
- [ ] Can optimize for specific hardware
- [ ] Can handle multi-objective optimization
- [ ] Can teach optimization techniques

## 🚀 Final Tips

1. **Measure First**: Always profile before optimizing
2. **Choose Wisely**: Select appropriate optimization techniques
3. **Consider Trade-offs**: Balance time, space, and complexity
4. **Test Thoroughly**: Ensure optimizations don't break functionality
5. **Document Changes**: Keep track of optimization decisions

Remember: Optimization is an iterative process. Measure, optimize, and measure again!
