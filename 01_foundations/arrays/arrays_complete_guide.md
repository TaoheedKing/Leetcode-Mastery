# Arrays - Complete Foundation Guide

## 🎯 Learning Objectives

By the end of this module, you will:
- Understand arrays at the memory level
- Master all array operations and their complexities
- Recognize array-based problem patterns
- Optimize array algorithms for performance
- Apply arrays to real-world scenarios

---

## 📋 What Are Arrays?

Arrays are **contiguous blocks of memory** that store elements of the same type. In Python, lists are dynamic arrays that can grow and shrink automatically.

### Memory Layout
```
Array in Memory: [10, 20, 30, 40, 50]

Memory Addresses:
┌─────┬─────┬─────┬─────┬─────┐
│ 10  │ 20  │ 30  │ 40  │ 50  │
└─────┴─────┴─────┴─────┴─────┘
0x100 0x104 0x108 0x10C 0x110

Each element: 4 bytes (32-bit integer)
Element at index i: base_address + (i × element_size)
```

### Key Properties
- **Random Access**: O(1) time to access any element
- **Contiguous Memory**: Elements stored sequentially
- **Cache Friendly**: Excellent cache locality for sequential access
- **Fixed Type**: All elements are the same type (in most languages)

---

## 🔧 Core Operations & Complexity

### 1. Access Operations

```python
# Array access - O(1)
arr = [10, 20, 30, 40, 50]

# Reading by index
element = arr[2]  # Returns 30, O(1)

# Writing by index
arr[2] = 35      # O(1)

# Negative indexing (Python feature)
last = arr[-1]   # Returns 50, O(1)
```

**Time Complexity**: O(1) - Direct memory calculation
**Space Complexity**: O(1) - No extra space needed

### 2. Insertion Operations

```python
# Different insertion scenarios

# Append to end - O(1) amortized
arr = [1, 2, 3]
arr.append(4)           # [1, 2, 3, 4]

# Insert at beginning - O(n)
arr.insert(0, 0)        # [0, 1, 2, 3, 4]
# Why O(n)? Must shift all existing elements right

# Insert at middle - O(n)
arr.insert(2, 1.5)      # [0, 1, 1.5, 2, 3, 4]
# Why O(n)? Must shift elements from index 2 onwards

# Extend with multiple elements - O(k) where k is elements added
arr.extend([5, 6, 7])   # [0, 1, 1.5, 2, 3, 4, 5, 6, 7]
```

### 3. Deletion Operations

```python
# Remove by value - O(n)
arr = [1, 2, 3, 2, 4]
arr.remove(2)           # Removes first occurrence: [1, 3, 2, 4]

# Remove by index - O(n) for middle, O(1) for end
arr.pop()               # Remove last: [1, 3, 2] - O(1)
arr.pop(0)              # Remove first: [3, 2] - O(n)
arr.pop(1)              # Remove middle: [3] - O(n)

# Clear all elements - O(1)
arr.clear()             # [] - just resets size, O(1)

# Delete slice - O(n)
arr = [1, 2, 3, 4, 5]
del arr[1:3]            # [1, 4, 5] - O(n)
```

### 4. Search Operations

```python
# Linear search - O(n)
arr = [3, 1, 4, 1, 5, 9, 2, 6]

# Check membership
if 4 in arr:            # O(n) - must check each element
    print("Found!")

# Find index
index = arr.index(4)    # Returns 2, O(n)

# Count occurrences
count = arr.count(1)    # Returns 2, O(n)

# Binary search (sorted array only) - O(log n)
import bisect
sorted_arr = [1, 2, 3, 5, 8, 13, 21]
index = bisect.bisect_left(sorted_arr, 5)  # Returns 3
```

### 5. Sorting Operations

```python
# In-place sorting - O(n log n)
arr = [3, 1, 4, 1, 5, 9, 2, 6]
arr.sort()              # [1, 1, 2, 3, 4, 5, 6, 9]

# Create sorted copy - O(n log n)
original = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_arr = sorted(original)  # original unchanged

# Custom sorting
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
students.sort(key=lambda x: x[1])  # Sort by grade
```

---

## 📊 Dynamic Array Implementation

Understanding how Python lists work under the hood:

```python
class DynamicArray:
    """
    Simplified version of Python's list implementation
    Shows how dynamic resizing works
    """

    def __init__(self):
        self.capacity = 1
        self.size = 0
        self.data = [None] * self.capacity

    def __len__(self):
        return self.size

    def __getitem__(self, index):
        if not 0 <= index < self.size:
            raise IndexError("Index out of range")
        return self.data[index]

    def append(self, element):
        """Add element to end - O(1) amortized"""
        if self.size >= self.capacity:
            self._resize()

        self.data[self.size] = element
        self.size += 1

    def _resize(self):
        """Double the capacity when full"""
        old_capacity = self.capacity
        self.capacity *= 2

        # Create new array and copy elements
        new_data = [None] * self.capacity
        for i in range(self.size):
            new_data[i] = self.data[i]

        self.data = new_data
        print(f"Resized from {old_capacity} to {self.capacity}")

    def insert(self, index, element):
        """Insert element at index - O(n)"""
        if index < 0 or index > self.size:
            raise IndexError("Index out of range")

        if self.size >= self.capacity:
            self._resize()

        # Shift elements right from index
        for i in range(self.size, index, -1):
            self.data[i] = self.data[i - 1]

        self.data[index] = element
        self.size += 1

# Demonstration
arr = DynamicArray()
for i in range(5):
    arr.append(i)
    print(f"Added {i}, size: {len(arr)}, capacity: {arr.capacity}")
```

---

## 🎯 Essential Array Patterns

### 1. Two Pointers Technique

**When to use**: Problems involving pairs, reversing, or meeting conditions

```python
def two_sum_sorted(arr, target):
    """
    Find two numbers that sum to target in sorted array
    Time: O(n), Space: O(1)
    """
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

def reverse_array(arr):
    """
    Reverse array in-place using two pointers
    Time: O(n), Space: O(1)
    """
    left, right = 0, len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

def remove_duplicates_sorted(arr):
    """
    Remove duplicates from sorted array in-place
    Time: O(n), Space: O(1)
    """
    if not arr:
        return 0

    write_index = 0

    for read_index in range(1, len(arr)):
        if arr[read_index] != arr[write_index]:
            write_index += 1
            arr[write_index] = arr[read_index]

    return write_index + 1
```

### 2. Sliding Window Technique

**When to use**: Problems involving subarrays/substrings with specific properties

```python
def max_sum_subarray_size_k(arr, k):
    """
    Find maximum sum of subarray of size k
    Time: O(n), Space: O(1)
    """
    if len(arr) < k:
        return None

    # Calculate sum of first window
    window_sum = sum(arr[:k])
    max_sum = window_sum

    # Slide window: remove left, add right
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)

    return max_sum

def longest_subarray_with_ones_after_k_flips(arr, k):
    """
    Find longest subarray of 1s after flipping at most k 0s
    Time: O(n), Space: O(1)
    """
    left = 0
    zeros_count = 0
    max_length = 0

    for right in range(len(arr)):
        if arr[right] == 0:
            zeros_count += 1

        # Shrink window if zeros exceed limit
        while zeros_count > k:
            if arr[left] == 0:
                zeros_count -= 1
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length
```

### 3. Prefix Sum Technique

**When to use**: Range sum queries, subarray sum problems

```python
class PrefixSum:
    """
    Precompute prefix sums for O(1) range queries
    """

    def __init__(self, arr):
        self.prefix = [0]
        for num in arr:
            self.prefix.append(self.prefix[-1] + num)

    def range_sum(self, left, right):
        """Get sum of elements from left to right (inclusive)"""
        return self.prefix[right + 1] - self.prefix[left]

def subarray_sum_equals_k(arr, k):
    """
    Find number of subarrays that sum to k
    Time: O(n), Space: O(n)
    """
    count = 0
    prefix_sum = 0
    sum_frequency = {0: 1}  # Handle subarrays starting from index 0

    for num in arr:
        prefix_sum += num

        # Check if (prefix_sum - k) exists
        # This means there's a subarray ending at current index with sum k
        if prefix_sum - k in sum_frequency:
            count += sum_frequency[prefix_sum - k]

        # Add current prefix sum to frequency map
        sum_frequency[prefix_sum] = sum_frequency.get(prefix_sum, 0) + 1

    return count
```

### 4. Dutch National Flag (3-way Partitioning)

**When to use**: Sorting with 3 categories, color sorting

```python
def sort_colors(arr):
    """
    Sort array with 0s, 1s, and 2s in one pass
    Time: O(n), Space: O(1)
    """
    left = 0      # Boundary for 0s
    current = 0   # Current pointer
    right = len(arr) - 1  # Boundary for 2s

    while current <= right:
        if arr[current] == 0:
            arr[left], arr[current] = arr[current], arr[left]
            left += 1
            current += 1
        elif arr[current] == 1:
            current += 1
        else:  # arr[current] == 2
            arr[current], arr[right] = arr[right], arr[current]
            right -= 1
            # Don't increment current - need to check swapped element
```

---

## 🚀 Advanced Array Algorithms

### 1. Kadane's Algorithm (Maximum Subarray)

```python
def max_subarray_sum(arr):
    """
    Find maximum sum of contiguous subarray
    Time: O(n), Space: O(1)
    """
    max_sum = current_sum = arr[0]

    for i in range(1, len(arr)):
        # Either extend current subarray or start new one
        current_sum = max(arr[i], current_sum + arr[i])
        max_sum = max(max_sum, current_sum)

    return max_sum

def max_subarray_with_indices(arr):
    """
    Return maximum sum and the subarray indices
    """
    max_sum = current_sum = arr[0]
    start = end = 0
    temp_start = 0

    for i in range(1, len(arr)):
        if current_sum < 0:
            current_sum = arr[i]
            temp_start = i
        else:
            current_sum += arr[i]

        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return max_sum, arr[start:end + 1]
```

### 2. Array Rotation Algorithms

```python
def rotate_array_reversal(arr, k):
    """
    Rotate array to right by k positions using reversal
    Time: O(n), Space: O(1)
    """
    n = len(arr)
    k = k % n  # Handle k > n

    def reverse(start, end):
        while start < end:
            arr[start], arr[end] = arr[end], arr[start]
            start += 1
            end -= 1

    # Reverse entire array
    reverse(0, n - 1)
    # Reverse first k elements
    reverse(0, k - 1)
    # Reverse remaining elements
    reverse(k, n - 1)

def rotate_array_cyclic(arr, k):
    """
    Rotate using cyclic replacement
    Time: O(n), Space: O(1)
    """
    n = len(arr)
    k = k % n
    count = 0

    start = 0
    while count < n:
        current = start
        prev = arr[start]

        while True:
            next_idx = (current + k) % n
            arr[next_idx], prev = prev, arr[next_idx]
            current = next_idx
            count += 1

            if start == current:
                break

        start += 1
```

### 3. Next Greater Element

```python
def next_greater_elements(arr):
    """
    Find next greater element for each element
    Time: O(n), Space: O(n)
    """
    result = [-1] * len(arr)
    stack = []  # Stack stores indices

    for i, num in enumerate(arr):
        # Process all elements that are smaller than current
        while stack and arr[stack[-1]] < num:
            result[stack.pop()] = num

        stack.append(i)

    return result

def next_greater_elements_circular(arr):
    """
    Next greater element in circular array
    """
    n = len(arr)
    result = [-1] * n
    stack = []

    # Process array twice to handle circular nature
    for i in range(2 * n):
        while stack and arr[stack[-1]] < arr[i % n]:
            result[stack.pop()] = arr[i % n]

        if i < n:
            stack.append(i)

    return result
```

---

## 📈 Performance Analysis

### Memory Usage Patterns

```python
import sys

def analyze_memory_usage():
    """
    Analyze memory usage of different array operations
    """
    # Empty list
    empty_list = []
    print(f"Empty list: {sys.getsizeof(empty_list)} bytes")

    # List with elements
    sizes = [1, 10, 100, 1000]
    for size in sizes:
        arr = list(range(size))
        memory = sys.getsizeof(arr)
        per_element = memory / size if size > 0 else 0
        print(f"List with {size} elements: {memory} bytes ({per_element:.1f} per element)")

def measure_operation_time():
    """
    Measure time complexity of different operations
    """
    import time

    sizes = [1000, 10000, 100000]

    for size in sizes:
        arr = list(range(size))

        # Measure append time
        start = time.time()
        for i in range(1000):
            arr.append(i)
        append_time = time.time() - start

        # Measure insert at beginning time
        start = time.time()
        for i in range(100):  # Fewer iterations due to O(n) complexity
            arr.insert(0, i)
        insert_time = time.time() - start

        print(f"Size {size}: Append 1000 items: {append_time:.4f}s, Insert 100 at start: {insert_time:.4f}s")
```

---

## 🎯 Real-World Applications

### 1. Circular Buffer Implementation

```python
class CircularBuffer:
    """
    Fixed-size buffer that overwrites old data when full
    Used in audio processing, logging systems
    """

    def __init__(self, capacity):
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.head = 0
        self.size = 0

    def put(self, item):
        """Add item to buffer"""
        self.buffer[self.head] = item
        self.head = (self.head + 1) % self.capacity

        if self.size < self.capacity:
            self.size += 1

    def get(self):
        """Get oldest item from buffer"""
        if self.size == 0:
            raise ValueError("Buffer is empty")

        tail = (self.head - self.size) % self.capacity
        item = self.buffer[tail]
        self.size -= 1
        return item

    def is_full(self):
        return self.size == self.capacity

    def is_empty(self):
        return self.size == 0
```

### 2. Moving Average Calculator

```python
class MovingAverage:
    """
    Calculate moving average efficiently
    Used in financial analysis, signal processing
    """

    def __init__(self, window_size):
        self.window_size = window_size
        self.window = []
        self.window_sum = 0

    def next(self, val):
        """Add next value and return current average"""
        self.window.append(val)
        self.window_sum += val

        # Remove oldest value if window is full
        if len(self.window) > self.window_size:
            removed = self.window.pop(0)
            self.window_sum -= removed

        return self.window_sum / len(self.window)

# More efficient implementation with deque
from collections import deque

class MovingAverageOptimized:
    def __init__(self, window_size):
        self.window_size = window_size
        self.window = deque()
        self.window_sum = 0

    def next(self, val):
        self.window.append(val)
        self.window_sum += val

        if len(self.window) > self.window_size:
            removed = self.window.popleft()  # O(1) removal from front
            self.window_sum -= removed

        return self.window_sum / len(self.window)
```

---

## 🧪 Practice Problems

### Beginner Level
1. **Find Second Largest**: Find second largest element in array
2. **Array Rotation**: Rotate array by k positions
3. **Missing Number**: Find missing number in array of 1 to n
4. **Duplicate Detection**: Check if array contains duplicates

### Intermediate Level
1. **Maximum Subarray**: Implement Kadane's algorithm
2. **Merge Intervals**: Merge overlapping intervals
3. **Product Except Self**: Calculate product of all elements except current
4. **Container With Most Water**: Two pointers optimization

### Advanced Level
1. **Sliding Window Maximum**: Use deque for O(n) solution
2. **Trapping Rain Water**: Calculate trapped rainwater
3. **Longest Increasing Subsequence**: Dynamic programming solution
4. **Maximum Rectangle in Histogram**: Stack-based algorithm

---

## 💡 Key Takeaways

1. **Memory Layout Matters**: Understanding contiguous memory helps optimize performance
2. **Choose Right Operations**: Prefer append over insert(0) for performance
3. **Pattern Recognition**: Master two pointers, sliding window, and prefix sum patterns
4. **Space-Time Tradeoffs**: Sometimes using extra space improves time complexity
5. **Real-World Applications**: Arrays are fundamental to many system designs

## 📚 Next Steps

- Practice array manipulation problems on LeetCode
- Study sorting algorithms that work with arrays
- Learn about specialized arrays (sparse arrays, bit arrays)
- Explore multi-dimensional arrays and matrices
- Understand how arrays relate to other data structures