# Python Lists - Complete Mastery Guide

## 🎯 Learning Objectives

Master Python lists through:
- Understanding list internals and memory management
- Mastering all list methods and operations
- Recognizing list-based problem patterns
- Optimizing list performance
- Advanced list manipulation techniques

---

## 📋 Python Lists Deep Dive

Python lists are **dynamic arrays** implemented in C, offering powerful features beyond basic arrays.

### Internal Structure
```python
# Python list internal structure (simplified)
class PyListObject:
    def __init__(self):
        self.ob_size = 0        # Number of elements
        self.allocated = 0      # Allocated capacity
        self.ob_item = None     # Pointer to array of elements

# Memory layout for list [1, 2, 3]:
"""
PyListObject:
├── ob_size: 3
├── allocated: 4
└── ob_item: → [ptr1, ptr2, ptr3, NULL]
                 ↓     ↓     ↓
               PyInt  PyInt  PyInt
                (1)    (2)    (3)
"""
```

### Key Characteristics
- **Heterogeneous**: Can store different types
- **Mutable**: Can be modified after creation
- **Ordered**: Maintains insertion order
- **Dynamic**: Automatically resizes
- **Indexed**: Zero-based indexing

---

## 🔧 Complete List Operations Reference

### 1. Creation and Initialization

```python
# Empty list creation
empty_list = []
empty_list = list()

# List with initial values
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, [1, 2]]

# List comprehension
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]

# List from other iterables
from_string = list("hello")        # ['h', 'e', 'l', 'l', 'o']
from_tuple = list((1, 2, 3))       # [1, 2, 3]
from_range = list(range(5))        # [0, 1, 2, 3, 4]

# Repeated elements
zeros = [0] * 5                    # [0, 0, 0, 0, 0]
nested = [[]] * 3                  # [[], [], []] - CAREFUL: same object!
nested_safe = [[] for _ in range(3)]  # [[], [], []] - different objects
```

### 2. Access and Indexing

```python
lst = [10, 20, 30, 40, 50]

# Positive indexing
first = lst[0]      # 10
last = lst[4]       # 50

# Negative indexing
last = lst[-1]      # 50
second_last = lst[-2]  # 40

# Slicing
subset = lst[1:4]   # [20, 30, 40]
first_three = lst[:3]  # [10, 20, 30]
last_two = lst[-2:]    # [40, 50]
every_second = lst[::2]  # [10, 30, 50]
reversed_list = lst[::-1]  # [50, 40, 30, 20, 10]

# Advanced slicing
lst[1:4:2]          # [20, 40] - start:stop:step
lst[4:1:-1]         # [50, 40, 30] - reverse slice
```

### 3. Modification Operations

```python
lst = [1, 2, 3, 4, 5]

# Single element assignment
lst[0] = 100        # [100, 2, 3, 4, 5]

# Slice assignment
lst[1:3] = [20, 30]    # [100, 20, 30, 4, 5]
lst[1:1] = [15]        # [100, 15, 20, 30, 4, 5] - insertion
lst[1:3] = []          # [100, 30, 4, 5] - deletion

# Multiple assignment
lst[0], lst[-1] = lst[-1], lst[0]  # Swap first and last
```

### 4. Adding Elements

```python
lst = [1, 2, 3]

# Append to end - O(1) amortized
lst.append(4)           # [1, 2, 3, 4]

# Insert at specific position - O(n)
lst.insert(1, 1.5)      # [1, 1.5, 2, 3, 4]
lst.insert(0, 0)        # [0, 1, 1.5, 2, 3, 4] - insert at beginning
lst.insert(len(lst), 5) # [0, 1, 1.5, 2, 3, 4, 5] - same as append

# Extend with multiple elements - O(k) where k is number of elements
lst.extend([6, 7, 8])   # [0, 1, 1.5, 2, 3, 4, 5, 6, 7, 8]
lst.extend("abc")       # [0, 1, 1.5, 2, 3, 4, 5, 6, 7, 8, 'a', 'b', 'c']

# Concatenation (creates new list)
new_lst = lst + [9, 10]  # Original lst unchanged
lst += [9, 10]           # Same as lst.extend([9, 10])
```

### 5. Removing Elements

```python
lst = [1, 2, 3, 2, 4, 2, 5]

# Remove by value - O(n)
lst.remove(2)           # [1, 3, 2, 4, 2, 5] - removes first occurrence

# Remove by index - O(n) for beginning/middle, O(1) for end
last = lst.pop()        # Returns 5, lst becomes [1, 3, 2, 4, 2]
first = lst.pop(0)      # Returns 1, lst becomes [3, 2, 4, 2]
middle = lst.pop(1)     # Returns 2, lst becomes [3, 4, 2]

# Delete by index or slice - O(n)
del lst[0]              # [4, 2]
del lst[:]              # [] - clear all elements

# Clear all elements - O(1)
lst = [1, 2, 3, 4, 5]
lst.clear()             # []
```

### 6. Search and Count Operations

```python
lst = [1, 2, 3, 2, 4, 2, 5]

# Membership testing - O(n)
exists = 3 in lst       # True
not_exists = 10 not in lst  # True

# Find index - O(n)
index = lst.index(2)    # Returns 1 (first occurrence)
# lst.index(2, 2)      # Search starting from index 2
# lst.index(2, 2, 5)   # Search in slice [2:5]

# Count occurrences - O(n)
count = lst.count(2)    # Returns 3

# Find all indices of element
def find_all_indices(lst, element):
    return [i for i, x in enumerate(lst) if x == element]

indices = find_all_indices(lst, 2)  # [1, 3, 5]
```

### 7. Sorting and Reversing

```python
lst = [3, 1, 4, 1, 5, 9, 2, 6]

# In-place sorting - O(n log n)
lst.sort()              # [1, 1, 2, 3, 4, 5, 6, 9]
lst.sort(reverse=True)  # [9, 6, 5, 4, 3, 2, 1, 1]

# Custom sorting
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
students.sort(key=lambda x: x[1])  # Sort by grade
students.sort(key=lambda x: x[0])  # Sort by name

# Create sorted copy (original unchanged)
original = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_copy = sorted(original)

# Reverse in-place - O(n)
lst = [1, 2, 3, 4, 5]
lst.reverse()           # [5, 4, 3, 2, 1]

# Create reversed copy
reversed_copy = list(reversed(lst))
```

---

## 🎯 Advanced List Patterns

### 1. List Comprehensions

```python
# Basic list comprehension
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(20) if x % 2 == 0]

# Nested comprehension
matrix = [[i*j for j in range(3)] for i in range(3)]
# [[0, 0, 0], [0, 1, 2], [0, 2, 4]]

# Flattening nested list
nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [item for sublist in nested for item in sublist]
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Complex transformations
words = ["hello", "world", "python"]
lengths = [len(word) for word in words]
upper_long = [word.upper() for word in words if len(word) > 4]

# Dictionary from list
squares_dict = {x: x**2 for x in range(5)}
```

### 2. Unpacking and Packing

```python
# Basic unpacking
lst = [1, 2, 3]
a, b, c = lst           # a=1, b=2, c=3

# Extended unpacking (Python 3+)
lst = [1, 2, 3, 4, 5]
first, *middle, last = lst  # first=1, middle=[2,3,4], last=5
first, second, *rest = lst  # first=1, second=2, rest=[3,4,5]

# Function arguments unpacking
def func(a, b, c):
    return a + b + c

args = [1, 2, 3]
result = func(*args)    # Equivalent to func(1, 2, 3)

# Swapping variables
a, b = b, a

# Multiple assignment
lst = []
lst[:] = [1, 2, 3]      # Same as lst = [1, 2, 3] but modifies existing list
```

### 3. Itertools Integration

```python
import itertools

# Chain multiple lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
chained = list(itertools.chain(list1, list2))  # [1, 2, 3, 4, 5, 6]

# Permutations and combinations
lst = [1, 2, 3]
perms = list(itertools.permutations(lst))       # All permutations
combs = list(itertools.combinations(lst, 2))    # All 2-combinations

# Grouping
data = [1, 1, 2, 2, 2, 3, 3]
grouped = [(k, list(g)) for k, g in itertools.groupby(data)]
# [(1, [1, 1]), (2, [2, 2, 2]), (3, [3, 3])]

# Accumulate (running totals)
numbers = [1, 2, 3, 4, 5]
running_sum = list(itertools.accumulate(numbers))  # [1, 3, 6, 10, 15]
```

---

## 🚀 Performance Optimization Techniques

### 1. Memory Efficiency

```python
# Avoid repeated concatenation - O(n²)
# BAD:
result = []
for i in range(1000):
    result = result + [i]  # Creates new list each time

# GOOD:
result = []
for i in range(1000):
    result.append(i)       # O(1) amortized

# Or even better:
result = list(range(1000))

# Pre-allocate when size is known
def create_list_bad(n):
    lst = []
    for i in range(n):
        lst.append(0)      # Multiple resizing operations
    return lst

def create_list_good(n):
    return [0] * n         # Single allocation

# Use generators for large datasets
def large_sequence_bad():
    return [x**2 for x in range(1000000)]  # Uses lots of memory

def large_sequence_good():
    return (x**2 for x in range(1000000))  # Generator - lazy evaluation
```

### 2. Algorithm Optimization

```python
# Efficient element removal
def remove_elements_bad(lst, to_remove):
    """O(n*m) where n=list size, m=elements to remove"""
    for element in to_remove:
        while element in lst:
            lst.remove(element)

def remove_elements_good(lst, to_remove):
    """O(n) using list comprehension"""
    to_remove_set = set(to_remove)  # O(1) lookup
    return [x for x in lst if x not in to_remove_set]

# Efficient membership testing
def find_common_bad(list1, list2):
    """O(n*m) nested loops"""
    common = []
    for item in list1:
        if item in list2:  # O(m) for each item
            common.append(item)
    return common

def find_common_good(list1, list2):
    """O(n+m) using sets"""
    set2 = set(list2)     # O(m) conversion
    return [item for item in list1 if item in set2]  # O(1) lookup
```

### 3. Memory Profiling

```python
import sys
import tracemalloc

def profile_memory_usage():
    """Profile memory usage of different list operations"""

    # Start tracing
    tracemalloc.start()

    # Different list creation methods
    methods = {
        'list_multiplication': lambda n: [0] * n,
        'list_comprehension': lambda n: [0 for _ in range(n)],
        'append_loop': lambda n: [lst.append(0) for lst in [[]] for _ in range(n)][0],
    }

    for name, method in methods.items():
        snapshot1 = tracemalloc.take_snapshot()

        large_list = method(100000)

        snapshot2 = tracemalloc.take_snapshot()
        top_stats = snapshot2.compare_to(snapshot1, 'lineno')

        print(f"{name}: {top_stats[0].size_diff} bytes")

        del large_list  # Clean up

def analyze_list_growth():
    """Analyze how list capacity grows"""
    lst = []
    prev_id = id(lst)
    capacities = []

    for i in range(20):
        lst.append(i)
        current_id = id(lst)

        # Check if list was reallocated
        if current_id != prev_id:
            print(f"Reallocated at size {len(lst)}")
            prev_id = current_id

        # Estimate capacity (not directly accessible in Python)
        capacity = len(lst)
        if hasattr(lst, '__sizeof__'):
            # Rough estimation based on memory size
            base_size = sys.getsizeof([])
            item_size = sys.getsizeof([None]) - base_size
            capacity = (sys.getsizeof(lst) - base_size) // item_size

        capacities.append((len(lst), capacity))

    return capacities
```

---

## 🎯 Advanced List Algorithms

### 1. In-Place Array Rearrangement

```python
def rotate_array_left(arr, k):
    """
    Rotate array left by k positions in-place
    Time: O(n), Space: O(1)
    """
    n = len(arr)
    k = k % n

    def reverse(start, end):
        while start < end:
            arr[start], arr[end] = arr[end], arr[start]
            start += 1
            end -= 1

    # Reverse first k elements
    reverse(0, k - 1)
    # Reverse remaining elements
    reverse(k, n - 1)
    # Reverse entire array
    reverse(0, n - 1)

def move_zeros_to_end(arr):
    """
    Move all zeros to end while maintaining relative order
    Time: O(n), Space: O(1)
    """
    write_index = 0

    # Move all non-zero elements to front
    for read_index in range(len(arr)):
        if arr[read_index] != 0:
            arr[write_index] = arr[read_index]
            write_index += 1

    # Fill remaining positions with zeros
    while write_index < len(arr):
        arr[write_index] = 0
        write_index += 1

def dutch_flag_partition(arr, pivot):
    """
    Partition array into three sections: <pivot, =pivot, >pivot
    Time: O(n), Space: O(1)
    """
    low = 0           # Elements < pivot
    mid = 0           # Elements = pivot
    high = len(arr) - 1  # Elements > pivot

    while mid <= high:
        if arr[mid] < pivot:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == pivot:
            mid += 1
        else:  # arr[mid] > pivot
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
            # Don't increment mid - need to check swapped element
```

### 2. Subarray Algorithms

```python
def max_subarray_kadane(arr):
    """
    Find maximum sum contiguous subarray (Kadane's algorithm)
    Time: O(n), Space: O(1)
    """
    max_sum = current_sum = arr[0]

    for i in range(1, len(arr)):
        current_sum = max(arr[i], current_sum + arr[i])
        max_sum = max(max_sum, current_sum)

    return max_sum

def longest_increasing_subsequence(arr):
    """
    Find length of longest increasing subsequence
    Time: O(n log n), Space: O(n)
    """
    if not arr:
        return 0

    import bisect

    # tails[i] = smallest ending element of increasing subsequence of length i+1
    tails = []

    for num in arr:
        # Binary search for insertion position
        pos = bisect.bisect_left(tails, num)

        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num

    return len(tails)

def subarray_sum_equals_k(arr, k):
    """
    Count number of subarrays with sum equal to k
    Time: O(n), Space: O(n)
    """
    count = 0
    prefix_sum = 0
    sum_count = {0: 1}  # Handle subarrays starting from index 0

    for num in arr:
        prefix_sum += num

        # Check if (prefix_sum - k) exists
        if prefix_sum - k in sum_count:
            count += sum_count[prefix_sum - k]

        # Update count of current prefix sum
        sum_count[prefix_sum] = sum_count.get(prefix_sum, 0) + 1

    return count
```

### 3. Advanced Sorting Techniques

```python
def counting_sort(arr, max_val):
    """
    Counting sort for integers in range [0, max_val]
    Time: O(n + k), Space: O(k) where k = max_val
    """
    # Count occurrences
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1

    # Reconstruct sorted array
    sorted_arr = []
    for i, freq in enumerate(count):
        sorted_arr.extend([i] * freq)

    return sorted_arr

def bucket_sort(arr, num_buckets=10):
    """
    Bucket sort for floating point numbers in [0, 1)
    Time: O(n + k), Space: O(n + k) on average
    """
    if not arr:
        return arr

    # Create buckets
    buckets = [[] for _ in range(num_buckets)]

    # Distribute elements into buckets
    for num in arr:
        bucket_index = int(num * num_buckets)
        if bucket_index >= num_buckets:
            bucket_index = num_buckets - 1
        buckets[bucket_index].append(num)

    # Sort individual buckets and concatenate
    sorted_arr = []
    for bucket in buckets:
        sorted_arr.extend(sorted(bucket))

    return sorted_arr

def radix_sort(arr):
    """
    Radix sort for non-negative integers
    Time: O(d * (n + k)) where d = digits, k = radix
    """
    if not arr:
        return arr

    # Find maximum number to determine number of digits
    max_num = max(arr)

    # Sort by each digit position
    exp = 1
    while max_num // exp > 0:
        counting_sort_by_digit(arr, exp)
        exp *= 10

    return arr

def counting_sort_by_digit(arr, exp):
    """Helper function for radix sort"""
    n = len(arr)
    output = [0] * n
    count = [0] * 10

    # Count occurrences of each digit
    for num in arr:
        digit = (num // exp) % 10
        count[digit] += 1

    # Calculate cumulative count
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Build output array
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1

    # Copy output to original array
    for i in range(n):
        arr[i] = output[i]
```

---

## 🎯 Real-World Applications

### 1. Cache Implementation

```python
class LRUCache:
    """
    Least Recently Used Cache using list + dict
    """
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # key -> [value, timestamp]
        self.access_order = []  # Track access order

    def get(self, key):
        if key in self.cache:
            # Move to end (most recent)
            self.access_order.remove(key)
            self.access_order.append(key)
            return self.cache[key][0]
        return -1

    def put(self, key, value):
        if key in self.cache:
            # Update existing key
            self.cache[key][0] = value
            self.access_order.remove(key)
            self.access_order.append(key)
        else:
            # Add new key
            if len(self.cache) >= self.capacity:
                # Remove least recently used
                lru_key = self.access_order.pop(0)
                del self.cache[lru_key]

            self.cache[key] = [value, 0]
            self.access_order.append(key)
```

### 2. Undo/Redo System

```python
class UndoRedoManager:
    """
    Command pattern implementation using lists
    """
    def __init__(self):
        self.history = []
        self.current_index = -1

    def execute_command(self, command):
        """Execute command and add to history"""
        command.execute()

        # Remove any redo history if we're not at the end
        if self.current_index < len(self.history) - 1:
            self.history = self.history[:self.current_index + 1]

        self.history.append(command)
        self.current_index += 1

    def undo(self):
        """Undo last command"""
        if self.current_index >= 0:
            self.history[self.current_index].undo()
            self.current_index -= 1

    def redo(self):
        """Redo next command"""
        if self.current_index < len(self.history) - 1:
            self.current_index += 1
            self.history[self.current_index].execute()

class Command:
    def execute(self):
        pass

    def undo(self):
        pass
```

---

## 💡 Common Pitfalls and Best Practices

### 1. Mutable Default Arguments

```python
# BAD: Mutable default argument
def add_item_bad(item, target_list=[]):
    target_list.append(item)
    return target_list

# First call works as expected
result1 = add_item_bad(1)  # [1]
# Second call has unexpected behavior
result2 = add_item_bad(2)  # [1, 2] - not [2]!

# GOOD: Use None as default
def add_item_good(item, target_list=None):
    if target_list is None:
        target_list = []
    target_list.append(item)
    return target_list
```

### 2. Shallow vs Deep Copy

```python
import copy

# Shallow copy issues with nested lists
original = [[1, 2, 3], [4, 5, 6]]
shallow = original.copy()  # or list(original) or original[:]

shallow[0].append(4)  # Modifies original too!
print(original)  # [[1, 2, 3, 4], [4, 5, 6]]

# Deep copy for nested structures
original = [[1, 2, 3], [4, 5, 6]]
deep = copy.deepcopy(original)

deep[0].append(4)
print(original)  # [[1, 2, 3], [4, 5, 6]] - unchanged
```

### 3. Performance Considerations

```python
# Avoid repeated list operations in loops
# BAD: O(n²) due to repeated insertions at beginning
def reverse_bad(lst):
    result = []
    for item in lst:
        result.insert(0, item)  # O(n) each time
    return result

# GOOD: O(n) using reverse or slicing
def reverse_good(lst):
    return lst[::-1]  # or list(reversed(lst))

# Use appropriate data structures
# BAD: Using list for frequent membership testing
def process_items_bad(items, blacklist_list):
    result = []
    for item in items:
        if item not in blacklist_list:  # O(n) lookup
            result.append(item)
    return result

# GOOD: Convert to set for O(1) lookup
def process_items_good(items, blacklist_list):
    blacklist_set = set(blacklist_list)
    return [item for item in items if item not in blacklist_set]
```

---

## 🧪 Practice Problems

### Beginner Level
1. **List Rotation**: Rotate list elements left/right by k positions
2. **Remove Duplicates**: Remove duplicates while preserving order
3. **Merge Sorted Lists**: Merge two sorted lists into one
4. **Find Missing Number**: Find missing number in sequence

### Intermediate Level
1. **Subarray Sum**: Find subarrays with given sum
2. **Sliding Window Maximum**: Maximum in each window of size k
3. **Spiral Matrix**: Generate or traverse matrix in spiral order
4. **Valid Parentheses**: Check balanced parentheses using list as stack

### Advanced Level
1. **Minimum Window Substring**: Sliding window with conditions
2. **Merge Intervals**: Merge overlapping intervals
3. **Trapping Rain Water**: Calculate trapped water between buildings
4. **Longest Increasing Subsequence**: Dynamic programming solution

---

## 📚 Key Takeaways

1. **Understand Internals**: Know how Python lists work under the hood
2. **Choose Right Operations**: Append vs insert performance implications
3. **Memory Awareness**: Shallow vs deep copy, mutable defaults
4. **Performance Optimization**: Use appropriate algorithms and data structures
5. **Pattern Recognition**: Master common list manipulation patterns

---

## 📈 Next Steps

- Practice list-based LeetCode problems
- Study advanced algorithms (merge sort, quick sort)
- Learn about specialized list types (deque, array.array)
- Explore functional programming with lists (map, filter, reduce)
- Understand list applications in real-world systems