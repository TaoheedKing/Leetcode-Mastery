# Algorithm Patterns for LeetCode

## Table of Contents
1. [Two Pointers Pattern](#two-pointers-pattern)
2. [Sliding Window Pattern](#sliding-window-pattern)
3. [Fast & Slow Pointers](#fast--slow-pointers)
4. [Merge Intervals Pattern](#merge-intervals-pattern)
5. [Cyclic Sort Pattern](#cyclic-sort-pattern)
6. [Tree Traversal Patterns](#tree-traversal-patterns)
7. [Dynamic Programming Patterns](#dynamic-programming-patterns)
8. [Backtracking Patterns](#backtracking-patterns)
9. [Graph Patterns](#graph-patterns)
10. [Binary Search Patterns](#binary-search-patterns)

---

## Two Pointers Pattern

**When to use**: Arrays/strings where you need to compare or combine elements from different positions.

### Template
```python
def two_pointers_template(arr):
    left, right = 0, len(arr) - 1

    while left < right:
        # Process current pair
        if condition_met(arr[left], arr[right]):
            # Found solution or move both pointers
            left += 1
            right -= 1
        elif need_larger_sum:
            left += 1  # Move left pointer right
        else:
            right -= 1  # Move right pointer left

    return result
```

### Example Problems

#### 1. Two Sum (Sorted Array)
```python
def two_sum_sorted(numbers, target):
    """
    LeetCode 167: Two Sum II - Input array is sorted
    """
    left, right = 0, len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return [left + 1, right + 1]  # 1-indexed
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return []
```

#### 2. Remove Duplicates
```python
def remove_duplicates(nums):
    """
    LeetCode 26: Remove Duplicates from Sorted Array
    """
    if not nums:
        return 0

    write_index = 1

    for read_index in range(1, len(nums)):
        if nums[read_index] != nums[read_index - 1]:
            nums[write_index] = nums[read_index]
            write_index += 1

    return write_index
```

#### 3. 3Sum
```python
def three_sum(nums):
    """
    LeetCode 15: 3Sum
    """
    nums.sort()
    result = []

    for i in range(len(nums) - 2):
        # Skip duplicates for first number
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left, right = i + 1, len(nums) - 1

        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]

            if current_sum == 0:
                result.append([nums[i], nums[left], nums[right]])

                # Skip duplicates
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1

                left += 1
                right -= 1
            elif current_sum < 0:
                left += 1
            else:
                right -= 1

    return result
```

### Practice Problems
- Valid Palindrome (LeetCode 125)
- Container With Most Water (LeetCode 11)
- Trapping Rain Water (LeetCode 42)
- 4Sum (LeetCode 18)

---

## Sliding Window Pattern

**When to use**: Arrays/strings where you need to find optimal subarray/substring.

### Fixed Size Window Template
```python
def sliding_window_fixed(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)

    return max_sum
```

### Variable Size Window Template
```python
def sliding_window_variable(arr, target):
    left = 0
    window_sum = 0
    result = float('inf')

    for right in range(len(arr)):
        window_sum += arr[right]

        while window_sum >= target:
            result = min(result, right - left + 1)
            window_sum -= arr[left]
            left += 1

    return result if result != float('inf') else 0
```

### Example Problems

#### 1. Maximum Average Subarray
```python
def find_max_average(nums, k):
    """
    LeetCode 643: Maximum Average Subarray I
    """
    window_sum = sum(nums[:k])
    max_sum = window_sum

    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)

    return max_sum / k
```

#### 2. Longest Substring Without Repeating Characters
```python
def length_of_longest_substring(s):
    """
    LeetCode 3: Longest Substring Without Repeating Characters
    """
    char_index = {}
    left = 0
    max_length = 0

    for right in range(len(s)):
        if s[right] in char_index and char_index[s[right]] >= left:
            left = char_index[s[right]] + 1

        char_index[s[right]] = right
        max_length = max(max_length, right - left + 1)

    return max_length
```

#### 3. Minimum Window Substring
```python
def min_window(s, t):
    """
    LeetCode 76: Minimum Window Substring
    """
    from collections import Counter, defaultdict

    if not s or not t:
        return ""

    # Count of characters in t
    dict_t = Counter(t)
    required = len(dict_t)

    # Left and right pointers
    left = right = 0

    # How many unique characters in current window match frequency in t
    formed = 0

    # Dictionary to keep count of characters in current window
    window_counts = defaultdict(int)

    # Answer tuple (window length, left, right)
    ans = float('inf'), None, None

    while right < len(s):
        # Add character from right to window
        character = s[right]
        window_counts[character] += 1

        # Check if frequency matches
        if character in dict_t and window_counts[character] == dict_t[character]:
            formed += 1

        # Try to contract window until it ceases to be desirable
        while left <= right and formed == required:
            character = s[left]

            # Save smallest window
            if right - left + 1 < ans[0]:
                ans = (right - left + 1, left, right)

            # Remove from left
            window_counts[character] -= 1
            if character in dict_t and window_counts[character] < dict_t[character]:
                formed -= 1

            left += 1

        right += 1

    return "" if ans[0] == float('inf') else s[ans[1]:ans[2] + 1]
```

### Practice Problems
- Fruit Into Baskets (LeetCode 904)
- Permutation in String (LeetCode 567)
- Sliding Window Maximum (LeetCode 239)

---

## Fast & Slow Pointers

**When to use**: Linked lists or arrays where you need to find cycles or middle elements.

### Template
```python
def fast_slow_pointers(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            # Cycle detected
            return True

    return False
```

### Example Problems

#### 1. Linked List Cycle
```python
def has_cycle(head):
    """
    LeetCode 141: Linked List Cycle
    """
    if not head or not head.next:
        return False

    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False
```

#### 2. Find Middle of Linked List
```python
def find_middle(head):
    """
    LeetCode 876: Middle of the Linked List
    """
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow
```

#### 3. Happy Number
```python
def is_happy(n):
    """
    LeetCode 202: Happy Number
    """
    def get_next(num):
        total_sum = 0
        while num > 0:
            digit = num % 10
            total_sum += digit ** 2
            num //= 10
        return total_sum

    slow = fast = n

    while True:
        slow = get_next(slow)
        fast = get_next(get_next(fast))

        if fast == 1:
            return True
        if slow == fast:
            return False
```

---

## Merge Intervals Pattern

**When to use**: Problems involving overlapping intervals.

### Template
```python
def merge_intervals(intervals):
    if not intervals:
        return []

    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for current in intervals[1:]:
        last_merged = merged[-1]

        if current[0] <= last_merged[1]:
            # Overlapping intervals, merge
            merged[-1] = [last_merged[0], max(last_merged[1], current[1])]
        else:
            # Non-overlapping interval
            merged.append(current)

    return merged
```

### Example Problems

#### 1. Merge Intervals
```python
def merge(intervals):
    """
    LeetCode 56: Merge Intervals
    """
    if not intervals:
        return []

    intervals.sort()
    merged = [intervals[0]]

    for current in intervals[1:]:
        if current[0] <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], current[1])
        else:
            merged.append(current)

    return merged
```

#### 2. Insert Interval
```python
def insert(intervals, new_interval):
    """
    LeetCode 57: Insert Interval
    """
    result = []
    i = 0

    # Add all intervals before new_interval
    while i < len(intervals) and intervals[i][1] < new_interval[0]:
        result.append(intervals[i])
        i += 1

    # Merge overlapping intervals with new_interval
    while i < len(intervals) and intervals[i][0] <= new_interval[1]:
        new_interval[0] = min(new_interval[0], intervals[i][0])
        new_interval[1] = max(new_interval[1], intervals[i][1])
        i += 1

    result.append(new_interval)

    # Add remaining intervals
    while i < len(intervals):
        result.append(intervals[i])
        i += 1

    return result
```

---

## Dynamic Programming Patterns

### 1. Linear DP
```python
def linear_dp_template(arr):
    """
    Template for 1D DP problems
    """
    n = len(arr)
    dp = [0] * n

    # Base case
    dp[0] = arr[0]

    for i in range(1, n):
        dp[i] = max(dp[i-1], arr[i])  # Example transition

    return dp[n-1]
```

#### Example: House Robber
```python
def rob(nums):
    """
    LeetCode 198: House Robber
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]

    prev1 = nums[0]
    prev2 = max(nums[0], nums[1])

    for i in range(2, len(nums)):
        current = max(prev2, prev1 + nums[i])
        prev1 = prev2
        prev2 = current

    return prev2
```

### 2. Grid DP
```python
def grid_dp_template(grid):
    """
    Template for 2D DP problems
    """
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]

    # Base cases
    dp[0][0] = grid[0][0]

    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                continue

            from_top = dp[i-1][j] if i > 0 else float('inf')
            from_left = dp[i][j-1] if j > 0 else float('inf')

            dp[i][j] = grid[i][j] + min(from_top, from_left)

    return dp[m-1][n-1]
```

### 3. Subsequence DP
```python
def longest_increasing_subsequence(nums):
    """
    LeetCode 300: Longest Increasing Subsequence
    """
    if not nums:
        return 0

    dp = [1] * len(nums)

    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)
```

---

## Backtracking Patterns

### Template
```python
def backtrack_template(candidates, target):
    result = []

    def backtrack(path, remaining, start):
        # Base case
        if remaining == 0:
            result.append(path[:])
            return

        for i in range(start, len(candidates)):
            # Skip duplicates
            if i > start and candidates[i] == candidates[i-1]:
                continue

            # Early termination
            if candidates[i] > remaining:
                break

            # Choose
            path.append(candidates[i])

            # Explore
            backtrack(path, remaining - candidates[i], i + 1)

            # Unchoose
            path.pop()

    backtrack([], target, 0)
    return result
```

### Example Problems

#### 1. Combination Sum
```python
def combination_sum(candidates, target):
    """
    LeetCode 39: Combination Sum
    """
    result = []

    def backtrack(path, remaining, start):
        if remaining == 0:
            result.append(path[:])
            return

        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                continue

            path.append(candidates[i])
            backtrack(path, remaining - candidates[i], i)  # Can reuse same number
            path.pop()

    backtrack([], target, 0)
    return result
```

#### 2. Generate Parentheses
```python
def generate_parentheses(n):
    """
    LeetCode 22: Generate Parentheses
    """
    result = []

    def backtrack(path, open_count, close_count):
        if len(path) == 2 * n:
            result.append(path)
            return

        if open_count < n:
            backtrack(path + "(", open_count + 1, close_count)

        if close_count < open_count:
            backtrack(path + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return result
```

---

## Problem-Solving Strategy

### Step-by-Step Approach
1. **Identify the pattern** - Look for keywords and problem structure
2. **Choose the right template** - Match to the appropriate pattern
3. **Adapt the template** - Modify for specific requirements
4. **Optimize** - Consider time/space complexity improvements
5. **Test** - Verify with edge cases

### Pattern Recognition Cheat Sheet
- **Two Pointers**: "Two elements", "pairs", "sorted array"
- **Sliding Window**: "substring", "subarray", "consecutive elements"
- **Fast/Slow**: "cycle", "middle", "linked list"
- **Intervals**: "overlapping", "merge", "schedule"
- **DP**: "optimal", "count ways", "maximum/minimum"
- **Backtracking**: "all combinations", "generate all", "permutations"

This comprehensive guide provides templates and examples for the most common algorithmic patterns in LeetCode problems. Master these patterns to solve 80% of coding interview questions efficiently.