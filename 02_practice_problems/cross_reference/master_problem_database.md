# Master Problem Database - Cross-Referenced Matrix System

## Problem Entry Template

Each problem is tagged with multiple dimensions for maximum accessibility:

```python
problem_entry = {
    "id": "P001",
    "title": "Two Sum",
    "leetcode_number": 1,
    "difficulty": {
        "base": "Easy",
        "granular": "Easy+",  # Has optimization challenges
        "interview_frequency": "Very High"
    },
    "data_structures": ["Array", "Hash Table"],
    "algorithms": ["Hash Table Lookup", "Two Pointers"],
    "patterns": ["Complement Search", "Target Finding"],
    "companies": ["Google", "Amazon", "Facebook", "Microsoft", "Apple"],
    "topics": ["Searching", "Space-Time Tradeoff"],
    "follow_ups": ["Three Sum", "Two Sum II", "Two Sum BST"],
    "prerequisites": ["Hash Table Basics", "Array Traversal"],
    "time_complexity": "O(n)",
    "space_complexity": "O(n)",
    "industry_applications": ["Database Indexing", "Caching", "Recommendation Systems"],
    "learning_objectives": ["Hash Table Usage", "Space-Time Tradeoffs", "Problem Transformation"],
    "visual_elements": ["Hash Table Animation", "Array Scanning", "Memory Layout"]
}
```

## Complete Problem Categories (200+ Problems)

### 🔢 ARRAYS/LISTS (40 Problems)

#### Foundation Level (Easy-, Easy)

**P001: Two Sum**
- **LeetCode**: #1
- **Difficulty**: Easy+ (High Interview Frequency)
- **Pattern**: Complement Search, Hash Table Lookup
- **Companies**: Google, Amazon, Facebook, Microsoft, Apple
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Hash Table Basics, Array Traversal
- **Industry Applications**: Database Indexing, Caching, Recommendation Systems
- **Visual Elements**: Hash table filling animation, array scanning visualization, memory layout diagram
- **Follow-ups**: Three Sum, Two Sum II, Two Sum BST
- **Learning Objectives**: Hash table usage, space-time tradeoffs, problem transformation
- **Code Template**:
```python
def two_sum(nums, target):
    """
    Visual Process:
    1. Create empty hash table
    2. Scan array left to right
    3. For each element, check if complement exists
    4. If found, return indices; else store current element
    """
    seen = {}  # Hash table to store {value: index}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []
```

**P002: Remove Duplicates from Sorted Array**
- **LeetCode**: #26
- **Difficulty**: Easy
- **Pattern**: Two Pointers, In-place Modification
- **Companies**: Microsoft, Adobe, Bloomberg
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Array Manipulation, Two Pointers
- **Industry Applications**: Data Deduplication, Stream Processing
- **Visual Elements**: Pointer movement animation, array modification steps
- **Follow-ups**: Remove Duplicates II, Remove Element
- **Learning Objectives**: In-place algorithms, two-pointer technique
- **Code Template**:
```python
def remove_duplicates(nums):
    """
    Visual Process:
    1. Two pointers: slow (unique position), fast (scanning)
    2. Fast pointer scans array
    3. When different element found, move to slow pointer
    4. Increment slow pointer
    """
    if not nums:
        return 0

    slow = 0  # Points to position for next unique element

    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]

    return slow + 1
```

**P003: Maximum Subarray (Kadane's Algorithm)**
- **LeetCode**: #53
- **Difficulty**: Easy+
- **Pattern**: Dynamic Programming, Kadane's Algorithm
- **Companies**: Amazon, LinkedIn, Microsoft
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Dynamic Programming Basics
- **Industry Applications**: Stock Profit Analysis, Signal Processing
- **Visual Elements**: Running sum visualization, decision tree, profit/loss chart
- **Follow-ups**: Maximum Product Subarray, Maximum Circular Subarray
- **Learning Objectives**: Greedy algorithms, optimization thinking
- **Code Template**:
```python
def max_subarray(nums):
    """
    Visual Process:
    1. Track current_sum and max_sum
    2. At each element, decide: extend subarray or start new
    3. Update maximum seen so far
    4. Visualize as profit/loss over time
    """
    max_sum = current_sum = nums[0]

    for num in nums[1:]:
        # Decision: start new subarray or extend current?
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum
```

**P004: Plus One**
- **LeetCode**: #66
- **Difficulty**: Easy
- **Pattern**: Carry Propagation, Array Manipulation
- **Companies**: Google, Apple, Facebook
- **Time/Space**: O(n)/O(1) amortized
- **Prerequisites**: Basic Arithmetic, Array Operations
- **Industry Applications**: Version Numbering, Increment Operations
- **Visual Elements**: Digit manipulation animation, carry propagation
- **Follow-ups**: Add Binary, Multiply Strings
- **Learning Objectives**: Edge case handling, carry operations
- **Code Template**:
```python
def plus_one(digits):
    """
    Visual Process:
    1. Start from rightmost digit
    2. Add 1, handle carry if >= 10
    3. Propagate carry leftward
    4. Handle overflow case (all 9s)
    """
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0

    # All digits were 9, need new array
    return [1] + digits
```

**P005: Merge Sorted Array**
- **LeetCode**: #88
- **Difficulty**: Easy+
- **Pattern**: Two Pointers, In-place Merging
- **Companies**: Facebook, Uber, Amazon
- **Time/Space**: O(m+n)/O(1)
- **Prerequisites**: Merge Sort Concept, Two Pointers
- **Industry Applications**: Database Joins, Data Integration
- **Visual Elements**: Merge process animation, pointer movement
- **Follow-ups**: Merge Two Sorted Lists, Merge k Sorted Arrays
- **Learning Objectives**: In-place algorithms, optimization thinking
- **Code Template**:
```python
def merge_sorted_arrays(nums1, m, nums2, n):
    """
    Visual Process:
    1. Start from end of both arrays (avoid overwriting)
    2. Compare elements, place larger at end of nums1
    3. Move pointers backward
    4. Handle remaining elements
    """
    # Pointers for nums1, nums2, and merged position
    i, j, k = m - 1, n - 1, m + n - 1

    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1
```

#### Application Level (Easy+, Medium-)

**P006: Best Time to Buy and Sell Stock**
- **LeetCode**: #121
- **Difficulty**: Easy+
- **Pattern**: Single Pass, Min/Max Tracking
- **Companies**: Goldman Sachs, Bloomberg, Amazon
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Array Traversal, Min/Max Concepts
- **Industry Applications**: Trading Algorithms, Price Analysis
- **Visual Elements**: Price chart with optimal buy/sell points, profit calculation
- **Follow-ups**: Stock II, Stock III, Stock with Cooldown
- **Learning Objectives**: Greedy algorithms, profit optimization
- **Code Template**:
```python
def max_profit(prices):
    """
    Visual Process:
    1. Track minimum price seen so far
    2. At each price, calculate profit if selling today
    3. Update maximum profit
    4. Visualize as price chart with annotations
    """
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        # Update minimum price
        min_price = min(min_price, price)
        # Calculate profit if selling today
        max_profit = max(max_profit, price - min_price)

    return max_profit
```

**P007: Container With Most Water**
- **LeetCode**: #11
- **Difficulty**: Medium-
- **Pattern**: Two Pointers Optimization
- **Companies**: Amazon, Google, Facebook
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Two Pointers, Optimization Logic
- **Industry Applications**: Resource Allocation, Capacity Planning
- **Visual Elements**: Water container visualization, area calculation
- **Follow-ups**: Trapping Rain Water, Largest Rectangle
- **Learning Objectives**: Greedy optimization, two-pointer strategy
- **Code Template**:
```python
def max_area(height):
    """
    Visual Process:
    1. Two pointers at start and end
    2. Calculate area with current container
    3. Move pointer with smaller height (optimization insight)
    4. Visualize water level and area calculation
    """
    left, right = 0, len(height) - 1
    max_water = 0

    while left < right:
        # Area = width × min(height)
        width = right - left
        area = width * min(height[left], height[right])
        max_water = max(max_water, area)

        # Move pointer with smaller height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water
```

**P008: Three Sum**
- **LeetCode**: #15
- **Difficulty**: Medium
- **Pattern**: Sorted Two Pointers, Duplicate Handling
- **Companies**: Facebook, Microsoft, Amazon
- **Time/Space**: O(n²)/O(1)
- **Prerequisites**: Two Sum, Sorting, Duplicate Handling
- **Industry Applications**: Chemistry Compound Analysis, Constraint Satisfaction
- **Visual Elements**: Triplet finding animation, sorting visualization
- **Follow-ups**: Three Sum Closest, Four Sum, K Sum
- **Learning Objectives**: Algorithm extension, duplicate handling
- **Code Template**:
```python
def three_sum(nums):
    """
    Visual Process:
    1. Sort array first
    2. Fix first element, use two pointers for remaining
    3. Skip duplicates at all levels
    4. Visualize triplet search space
    """
    nums.sort()
    result = []

    for i in range(len(nums) - 2):
        # Skip duplicates for first element
        if i > 0 and nums[i] == nums[i-1]:
            continue

        left, right = i + 1, len(nums) - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            if total == 0:
                result.append([nums[i], nums[left], nums[right]])

                # Skip duplicates
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1

                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1

    return result
```

**P009: Product of Array Except Self**
- **LeetCode**: #238
- **Difficulty**: Medium
- **Pattern**: Prefix/Suffix Products
- **Companies**: Google, Lyft, Amazon
- **Time/Space**: O(n)/O(1) extra space
- **Prerequisites**: Array Manipulation, Prefix Concepts
- **Industry Applications**: Analytics Dashboards, Statistical Calculations
- **Visual Elements**: Forward/backward pass visualization, product accumulation
- **Follow-ups**: Product of Array Including Self, Range Product Queries
- **Learning Objectives**: Space optimization, bidirectional processing
- **Code Template**:
```python
def product_except_self(nums):
    """
    Visual Process:
    1. Forward pass: accumulate left products
    2. Backward pass: multiply with right products
    3. Use output array to save space
    4. Visualize product accumulation
    """
    result = [1] * len(nums)

    # Forward pass: left products
    for i in range(1, len(nums)):
        result[i] = result[i-1] * nums[i-1]

    # Backward pass: multiply with right products
    right_product = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= right_product
        right_product *= nums[i]

    return result
```

**P010: Rotate Array**
- **LeetCode**: #189
- **Difficulty**: Medium-
- **Pattern**: Reversal Algorithm, Cyclic Replacement
- **Companies**: Amazon, Netflix, Microsoft
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: Array Manipulation, Modular Arithmetic
- **Industry Applications**: Circular Buffers, Data Streaming
- **Visual Elements**: Array rotation steps, reversal process
- **Follow-ups**: Rotate Array Right, Rotate Matrix
- **Learning Objectives**: In-place algorithms, clever transformations
- **Code Template**:
```python
def rotate_array(nums, k):
    """
    Visual Process:
    1. Handle k > len(nums) with modulo
    2. Reverse entire array
    3. Reverse first k elements
    4. Reverse remaining elements
    """
    k = k % len(nums)

    def reverse(start, end):
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1

    # Reverse entire array
    reverse(0, len(nums) - 1)
    # Reverse first k elements
    reverse(0, k - 1)
    # Reverse remaining elements
    reverse(k, len(nums) - 1)
```

#### Optimization Level (Medium, Medium+)

**P011: Find Peak Element**
- **LeetCode**: #162
- **Difficulty**: Medium
- **Pattern**: Binary Search Variant
- **Companies**: Microsoft, Oracle, Google
- **Time/Space**: O(log n)/O(1)
- **Prerequisites**: Binary Search, Array Properties
- **Industry Applications**: Signal Processing, Local Optimization
- **Visual Elements**: Peak detection graph, binary search space
- **Follow-ups**: Find Peak Element II (2D), Multiple Peaks
- **Learning Objectives**: Binary search adaptation, problem transformation
- **Code Template**:
```python
def find_peak_element(nums):
    """
    Visual Process:
    1. Binary search on array
    2. Compare mid with neighbors
    3. Move toward higher neighbor (guaranteed peak)
    4. Visualize search space reduction
    """
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        if nums[mid] < nums[mid + 1]:
            # Peak is on the right side
            left = mid + 1
        else:
            # Peak is on the left side (including mid)
            right = mid

    return left
```

**P012: Search in Rotated Sorted Array**
- **LeetCode**: #33
- **Difficulty**: Medium+
- **Pattern**: Modified Binary Search
- **Companies**: Facebook, Uber, Amazon
- **Time/Space**: O(log n)/O(1)
- **Prerequisites**: Binary Search, Rotation Properties
- **Industry Applications**: Log File Analysis, Circular Data Structures
- **Visual Elements**: Rotation point detection, search space visualization
- **Follow-ups**: Search in Rotated Array II, Find Minimum
- **Learning Objectives**: Binary search modifications, edge case handling
- **Code Template**:
```python
def search_rotated_array(nums, target):
    """
    Visual Process:
    1. Binary search with rotation awareness
    2. Determine which half is sorted
    3. Check if target is in sorted half
    4. Visualize rotation point and search space
    """
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        # Determine which half is sorted
        if nums[left] <= nums[mid]:  # Left half is sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # Right half is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1
```

**P013: Majority Element**
- **LeetCode**: #169
- **Difficulty**: Easy+ (Multiple Solutions)
- **Pattern**: Boyer-Moore Voting, Hash Counting
- **Companies**: Google, Twitter, Amazon
- **Time/Space**: O(n)/O(1) for voting algorithm
- **Prerequisites**: Voting Algorithms, Hash Tables
- **Industry Applications**: Election Systems, Data Analysis
- **Visual Elements**: Vote counting process, candidate tracking
- **Follow-ups**: Majority Element II, Find Mode
- **Learning Objectives**: Space optimization, algorithm selection
- **Code Template**:
```python
def majority_element(nums):
    """
    Boyer-Moore Voting Algorithm
    Visual Process:
    1. Maintain candidate and count
    2. If count becomes 0, change candidate
    3. Increment for same, decrement for different
    4. Visualize vote counting process
    """
    candidate = None
    count = 0

    # Phase 1: Find potential candidate
    for num in nums:
        if count == 0:
            candidate = num
            count = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1

    # Phase 2: Verify (not needed if majority guaranteed)
    return candidate
```

### 🗂️ DICTIONARIES/HASH TABLES (35 Problems)

#### Foundation Level

**P026: Valid Anagram**
- **LeetCode**: #242
- **Difficulty**: Easy
- **Pattern**: Character Frequency Count
- **Companies**: Amazon, Microsoft, Facebook
- **Time/Space**: O(n)/O(1) - constant alphabet size
- **Prerequisites**: Hash Tables, Character Counting
- **Industry Applications**: Spell Checkers, Word Games
- **Visual Elements**: Character counting table, frequency comparison
- **Follow-ups**: Group Anagrams, Find Anagrams in String
- **Learning Objectives**: Hash table usage, frequency analysis
- **Code Template**:
```python
def is_anagram(s, t):
    """
    Visual Process:
    1. Count character frequencies in both strings
    2. Compare frequency maps
    3. Alternative: sort both strings
    4. Visualize character distribution
    """
    if len(s) != len(t):
        return False

    # Method 1: Using hash map
    char_count = {}

    for char in s:
        char_count[char] = char_count.get(char, 0) + 1

    for char in t:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] == 0:
            del char_count[char]

    return len(char_count) == 0
```

**P027: Group Anagrams**
- **LeetCode**: #49
- **Difficulty**: Medium-
- **Pattern**: Hash Key Generation, Grouping
- **Companies**: Amazon, Uber, Google
- **Time/Space**: O(n*k*log k)/O(n*k) where k is max string length
- **Prerequisites**: Anagram Detection, Hash Tables
- **Industry Applications**: Data Clustering, Text Processing
- **Visual Elements**: Grouping process, key generation
- **Follow-ups**: Group Shifted Strings, Find Anagrams
- **Learning Objectives**: Key design, data grouping
- **Code Template**:
```python
def group_anagrams(strs):
    """
    Visual Process:
    1. Generate unique key for each anagram group
    2. Use sorted string as key (or character frequency)
    3. Group strings by their keys
    4. Visualize grouping process
    """
    from collections import defaultdict

    groups = defaultdict(list)

    for s in strs:
        # Method 1: Sort as key
        key = ''.join(sorted(s))

        # Method 2: Character frequency as key
        # key = [0] * 26
        # for char in s:
        #     key[ord(char) - ord('a')] += 1
        # key = tuple(key)

        groups[key].append(s)

    return list(groups.values())
```

#### Application Level

**P031: Top K Frequent Elements**
- **LeetCode**: #347
- **Difficulty**: Medium
- **Pattern**: Frequency Count + Heap/Bucket Sort
- **Companies**: Amazon, Facebook, Google
- **Time/Space**: O(n log k)/O(n) for heap, O(n)/O(n) for bucket sort
- **Prerequisites**: Hash Tables, Heaps, Bucket Sort
- **Industry Applications**: Trending Algorithms, Analytics
- **Visual Elements**: Frequency histogram, heap operations
- **Follow-ups**: Top K Frequent Words, Kth Largest Element
- **Learning Objectives**: Multiple solution approaches, optimization
- **Code Template**:
```python
import heapq
from collections import Counter

def top_k_frequent(nums, k):
    """
    Visual Process:
    1. Count frequencies using hash map
    2. Use min-heap of size k OR bucket sort
    3. Extract top k elements
    4. Visualize frequency distribution
    """
    # Method 1: Using heap
    freq_map = Counter(nums)

    # Min heap: keep only k largest frequencies
    heap = []
    for num, freq in freq_map.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k:
            heapq.heappop(heap)

    return [num for freq, num in heap]

def top_k_frequent_bucket(nums, k):
    """
    Method 2: Bucket Sort - O(n) time
    Visual Process:
    1. Count frequencies
    2. Create buckets for each frequency
    3. Fill buckets with numbers
    4. Extract from highest frequency buckets
    """
    freq_map = Counter(nums)

    # Create buckets: index = frequency, value = list of numbers
    buckets = [[] for _ in range(len(nums) + 1)]

    for num, freq in freq_map.items():
        buckets[freq].append(num)

    result = []
    # Start from highest frequency
    for i in range(len(buckets) - 1, -1, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result

    return result
```

#### Integration Level

**P036: LRU Cache**
- **LeetCode**: #146
- **Difficulty**: Medium+
- **Pattern**: Hash Map + Doubly Linked List
- **Companies**: Google, Amazon, Facebook
- **Time/Space**: O(1) for all operations/O(capacity)
- **Prerequisites**: Hash Tables, Linked Lists, System Design
- **Industry Applications**: System Caching, Memory Management
- **Visual Elements**: Cache operation animation, data structure interaction
- **Follow-ups**: LFU Cache, LRU Cache with TTL
- **Learning Objectives**: System design, data structure combination
- **Code Template**:
```python
class LRUCache:
    """
    Visual Process:
    1. Hash map for O(1) access
    2. Doubly linked list for O(1) insertion/deletion
    3. Maintain order: most recent at head
    4. Visualize cache operations and eviction
    """

    class Node:
        def __init__(self, key=0, val=0):
            self.key = key
            self.val = val
            self.prev = None
            self.next = None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> node

        # Create dummy head and tail
        self.head = self.Node()
        self.tail = self.Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _add_node(self, node):
        """Add node right after head"""
        node.prev = self.head
        node.next = self.head.next

        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node):
        """Remove an existing node"""
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    def _move_to_head(self, node):
        """Move node to head (mark as recently used)"""
        self._remove_node(node)
        self._add_node(node)

    def _pop_tail(self):
        """Remove last node (least recently used)"""
        last_node = self.tail.prev
        self._remove_node(last_node)
        return last_node

    def get(self, key: int) -> int:
        node = self.cache.get(key)

        if node:
            # Move to head (mark as recently used)
            self._move_to_head(node)
            return node.val

        return -1

    def put(self, key: int, value: int) -> None:
        node = self.cache.get(key)

        if node:
            # Update existing node
            node.val = value
            self._move_to_head(node)
        else:
            # Add new node
            new_node = self.Node(key, value)

            if len(self.cache) >= self.capacity:
                # Remove least recently used
                tail = self._pop_tail()
                del self.cache[tail.key]

            self.cache[key] = new_node
            self._add_node(new_node)
```

### 🔢 SETS (20 Problems)

#### Foundation Level

**P051: Contains Duplicate**
- **LeetCode**: #217
- **Difficulty**: Easy
- **Pattern**: Set Membership Testing
- **Companies**: Amazon, Apple, Microsoft
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Set Operations, Hash Tables
- **Industry Applications**: Data Validation, Uniqueness Checking
- **Visual Elements**: Set insertion process, membership testing
- **Follow-ups**: Contains Duplicate II, Contains Duplicate III
- **Learning Objectives**: Set properties, early termination
- **Code Template**:
```python
def contains_duplicate(nums):
    """
    Visual Process:
    1. Use set to track seen elements
    2. Check membership before insertion
    3. Return True on first duplicate
    4. Visualize set growth and membership testing
    """
    seen = set()

    for num in nums:
        if num in seen:
            return True
        seen.add(num)

    return False

# Alternative: One-liner using set properties
def contains_duplicate_v2(nums):
    return len(set(nums)) != len(nums)
```

**P056: Longest Consecutive Sequence**
- **LeetCode**: #128
- **Difficulty**: Medium
- **Pattern**: Set-based Sequence Building
- **Companies**: Google, Facebook, Amazon
- **Time/Space**: O(n)/O(n)
- **Prerequisites**: Set Operations, Sequence Logic
- **Industry Applications**: Data Range Analysis, Sequence Detection
- **Visual Elements**: Sequence building visualization, set operations
- **Follow-ups**: Longest Consecutive Sequence II, Binary Tree Longest Consecutive
- **Learning Objectives**: Set-based algorithms, sequence optimization
- **Code Template**:
```python
def longest_consecutive(nums):
    """
    Visual Process:
    1. Convert to set for O(1) lookup
    2. For each number, check if it's start of sequence
    3. If start, extend sequence as far as possible
    4. Visualize sequence building process
    """
    if not nums:
        return 0

    num_set = set(nums)
    longest = 0

    for num in num_set:
        # Check if this is the start of a sequence
        if num - 1 not in num_set:
            current_num = num
            current_length = 1

            # Extend sequence
            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1

            longest = max(longest, current_length)

    return longest
```

### 📝 STRINGS (40 Problems)

#### Foundation Level

**P066: Valid Palindrome**
- **LeetCode**: #125
- **Difficulty**: Easy
- **Pattern**: Two Pointers, Character Processing
- **Companies**: Facebook, Microsoft, Amazon
- **Time/Space**: O(n)/O(1)
- **Prerequisites**: String Processing, Two Pointers
- **Industry Applications**: Data Validation, Text Processing
- **Visual Elements**: Pointer convergence, character comparison
- **Follow-ups**: Valid Palindrome II, Palindrome Partitioning
- **Learning Objectives**: String manipulation, character filtering
- **Code Template**:
```python
def is_palindrome(s):
    """
    Visual Process:
    1. Two pointers from start and end
    2. Skip non-alphanumeric characters
    3. Compare characters (case-insensitive)
    4. Visualize pointer movement and comparisons
    """
    left, right = 0, len(s) - 1

    while left < right:
        # Skip non-alphanumeric from left
        while left < right and not s[left].isalnum():
            left += 1

        # Skip non-alphanumeric from right
        while left < right and not s[right].isalnum():
            right -= 1

        # Compare characters
        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True
```

#### Advanced Pattern Matching

**P091: KMP Pattern Matching Implementation**
- **LeetCode**: #28 (Implement strStr)
- **Difficulty**: Medium+ (Advanced Algorithm)
- **Pattern**: Failure Function, Pattern Preprocessing
- **Companies**: Google, Microsoft, Amazon
- **Time/Space**: O(n+m)/O(m)
- **Prerequisites**: String Algorithms, Prefix Functions
- **Industry Applications**: Text Searching, Bioinformatics
- **Visual Elements**: Failure function computation, pattern matching process
- **Follow-ups**: Z Algorithm, Aho-Corasick
- **Learning Objectives**: Advanced string algorithms, preprocessing optimization
- **Code Template**:
```python
def kmp_search(text, pattern):
    """
    Knuth-Morris-Pratt Algorithm
    Visual Process:
    1. Compute failure function (LPS array)
    2. Use failure function to avoid unnecessary comparisons
    3. Linear time pattern matching
    4. Visualize pattern sliding and jump optimization
    """

    def compute_lps(pattern):
        """Compute Longest Proper Prefix which is also Suffix"""
        lps = [0] * len(pattern)
        length = 0  # Length of previous longest prefix suffix
        i = 1

        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    # Use previously computed LPS value
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1

        return lps

    if not pattern:
        return 0

    lps = compute_lps(pattern)
    i = j = 0  # i for text, j for pattern

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == len(pattern):
            return i - j  # Found at index i-j
        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]  # Use failure function
            else:
                i += 1

    return -1
```

**P092: Rabin-Karp Rolling Hash**
- **LeetCode**: #1044 (Longest Duplicate Substring)
- **Difficulty**: Hard
- **Pattern**: Polynomial Rolling Hash, Binary Search
- **Companies**: Amazon, Google, Facebook
- **Time/Space**: O(n log n)/O(n) average case
- **Prerequisites**: Hash Functions, Modular Arithmetic
- **Industry Applications**: Plagiarism Detection, Duplicate Finding
- **Visual Elements**: Hash computation, rolling process
- **Follow-ups**: Repeated DNA Sequences, Find Duplicate File
- **Learning Objectives**: Rolling hash, probabilistic algorithms
- **Code Template**:
```python
def rabin_karp_search(text, pattern):
    """
    Rabin-Karp Algorithm with Rolling Hash
    Visual Process:
    1. Compute hash of pattern
    2. Compute rolling hash of text substrings
    3. Compare hashes, verify on match
    4. Visualize hash computation and rolling
    """
    if len(pattern) > len(text):
        return -1

    # Hash parameters
    base = 256
    mod = 10**9 + 7

    pattern_len = len(pattern)
    pattern_hash = 0
    text_hash = 0

    # Compute base^(pattern_len-1) % mod
    h = 1
    for i in range(pattern_len - 1):
        h = (h * base) % mod

    # Compute initial hashes
    for i in range(pattern_len):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % mod
        text_hash = (text_hash * base + ord(text[i])) % mod

    # Slide pattern over text
    for i in range(len(text) - pattern_len + 1):
        # Check hash values
        if pattern_hash == text_hash:
            # Verify actual string match
            if text[i:i + pattern_len] == pattern:
                return i

        # Compute next hash (rolling)
        if i < len(text) - pattern_len:
            text_hash = (base * (text_hash - ord(text[i]) * h) + ord(text[i + pattern_len])) % mod
            if text_hash < 0:
                text_hash += mod

    return -1
```

### 🔄 TUPLES/INTERVALS (15 Problems)

**P096: Merge Intervals**
- **LeetCode**: #56
- **Difficulty**: Medium
- **Pattern**: Sorting + Interval Merging
- **Companies**: Google, Facebook, Amazon
- **Time/Space**: O(n log n)/O(1) excluding output
- **Prerequisites**: Sorting, Interval Logic
- **Industry Applications**: Calendar Scheduling, Resource Allocation
- **Visual Elements**: Interval merging process, timeline visualization
- **Follow-ups**: Insert Interval, Non-overlapping Intervals
- **Learning Objectives**: Interval algorithms, greedy merging
- **Code Template**:
```python
def merge_intervals(intervals):
    """
    Visual Process:
    1. Sort intervals by start time
    2. Iterate and merge overlapping intervals
    3. Compare current interval with last merged
    4. Visualize timeline and merging process
    """
    if not intervals:
        return []

    # Sort by start time
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for current in intervals[1:]:
        last_merged = merged[-1]

        if current[0] <= last_merged[1]:
            # Overlapping intervals - merge
            last_merged[1] = max(last_merged[1], current[1])
        else:
            # Non-overlapping - add new interval
            merged.append(current)

    return merged
```

**P099: Meeting Rooms II**
- **LeetCode**: #253
- **Difficulty**: Medium+
- **Pattern**: Priority Queue, Event Processing
- **Companies**: Google, Amazon, Facebook
- **Time/Space**: O(n log n)/O(n)
- **Prerequisites**: Priority Queues, Event Sorting
- **Industry Applications**: Resource Management, Scheduling Systems
- **Visual Elements**: Room allocation timeline, priority queue operations
- **Follow-ups**: Meeting Rooms III, Exam Room
- **Learning Objectives**: Resource allocation, event-driven algorithms
- **Code Template**:
```python
import heapq

def min_meeting_rooms(intervals):
    """
    Visual Process:
    1. Sort meetings by start time
    2. Use min-heap to track room end times
    3. For each meeting, check if room available
    4. Visualize room allocation and timeline
    """
    if not intervals:
        return 0

    # Sort by start time
    intervals.sort(key=lambda x: x[0])

    # Min heap to store end times of ongoing meetings
    heap = []

    for start, end in intervals:
        # If earliest meeting has ended, reuse room
        if heap and heap[0] <= start:
            heapq.heappop(heap)

        # Add current meeting's end time
        heapq.heappush(heap, end)

    return len(heap)

# Alternative: Event-based approach
def min_meeting_rooms_events(intervals):
    """
    Visual Process:
    1. Create events for start (+1) and end (-1)
    2. Sort events by time
    3. Process events and track active meetings
    4. Visualize event processing timeline
    """
    events = []

    for start, end in intervals:
        events.append((start, 1))    # Meeting starts
        events.append((end, -1))     # Meeting ends

    # Sort by time, end events before start events for same time
    events.sort(key=lambda x: (x[0], x[1]))

    active_meetings = 0
    max_rooms = 0

    for time, event_type in events:
        active_meetings += event_type
        max_rooms = max(max_rooms, active_meetings)

    return max_rooms
```