# Python Dictionaries - Hash Table Mastery

## 🎯 Learning Objectives

Master Python dictionaries through:
- Understanding hash table internals and collision resolution
- Mastering all dictionary methods and operations
- Recognizing hash-based problem patterns
- Optimizing dictionary performance
- Advanced dictionary manipulation techniques

---

## 📋 Dictionary Internals Deep Dive

Python dictionaries are implemented as **hash tables** with open addressing and a combination of techniques for optimal performance.

### Hash Table Structure
```python
# Simplified Python dict structure
class PyDictObject:
    def __init__(self):
        self.ma_used = 0        # Number of used entries
        self.ma_size = 8        # Size of the hash table
        self.ma_table = [None] * 8  # Hash table array
        self.ma_keys = []       # Compact key storage
        self.ma_values = []     # Compact value storage

# Memory layout example:
"""
Hash Table: [None, Entry1, None, Entry2, None, None, Entry3, None]
Indices:    [  0,    1,    2,    3,    4,    5,    6,    7  ]

Each Entry contains:
- hash: cached hash value
- key: reference to key object
- value: reference to value object
"""
```

### Hash Function & Collision Resolution
```python
# Python's hash function (simplified)
def python_hash(obj):
    # For strings: uses SipHash for security
    # For integers: identity for small numbers
    # For custom objects: based on id() by default
    return hash(obj)

# Collision resolution: Open addressing with perturbation
def find_slot(hash_value, table_size):
    perturb = hash_value
    i = hash_value & (table_size - 1)  # Initial slot

    while table[i] is not None:
        perturb >>= 5
        i = (5*i + 1 + perturb) & (table_size - 1)

    return i
```

---

## 🔧 Complete Dictionary Operations

### 1. Creation and Initialization

```python
# Empty dictionary
empty_dict = {}
empty_dict = dict()

# Dictionary with initial values
student = {'name': 'Alice', 'age': 20, 'grade': 'A'}
mixed_types = {1: 'one', 'two': 2, (3, 4): 'tuple_key'}

# Dictionary comprehension
squares = {x: x**2 for x in range(5)}
word_lengths = {word: len(word) for word in ['hello', 'world', 'python']}

# From sequences
pairs = [('a', 1), ('b', 2), ('c', 3)]
from_pairs = dict(pairs)

# Using zip
keys = ['name', 'age', 'city']
values = ['Bob', 25, 'NYC']
zipped_dict = dict(zip(keys, values))

# From keyword arguments
person = dict(name='Charlie', age=30, city='SF')

# Default values with dict.fromkeys()
default_dict = dict.fromkeys(['a', 'b', 'c'], 0)  # All values set to 0
```

### 2. Access Operations

```python
student = {'name': 'Alice', 'age': 20, 'grade': 'A'}

# Direct access - KeyError if key doesn't exist
name = student['name']      # 'Alice'
# missing = student['height']  # KeyError

# Safe access with get()
age = student.get('age')         # 20
height = student.get('height')   # None
height = student.get('height', 0)  # 0 (default value)

# Check key existence
has_name = 'name' in student     # True
no_height = 'height' not in student  # True

# Get with setdefault - returns value or sets default if missing
student.setdefault('height', 170)  # Sets height to 170 if not exists
student.setdefault('age', 25)      # Returns existing age (20)
```

### 3. Modification Operations

```python
student = {'name': 'Alice', 'age': 20}

# Add/update single key
student['grade'] = 'A'           # Add new key
student['age'] = 21              # Update existing key

# Update multiple keys
student.update({'city': 'NYC', 'major': 'CS'})
student.update(gpa=3.8, year=2)  # Using keyword arguments

# Update from another dict
other_info = {'email': 'alice@email.com', 'phone': '123-456-7890'}
student.update(other_info)

# Merge dictionaries (Python 3.9+)
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
merged = dict1 | dict2           # New dict: {'a': 1, 'b': 2, 'c': 3, 'd': 4}
dict1 |= dict2                   # In-place update
```

### 4. Removal Operations

```python
student = {'name': 'Alice', 'age': 21, 'grade': 'A', 'city': 'NYC'}

# Remove specific key - KeyError if key doesn't exist
del student['city']              # Removes 'city' key

# Pop with return value
age = student.pop('age')         # Returns 21, removes 'age'
height = student.pop('height', 0)  # Returns 0 (default), no error

# Pop arbitrary item (insertion order in Python 3.7+)
key, value = student.popitem()   # Returns and removes last inserted item

# Clear all items
student.clear()                  # {}
```

### 5. View Operations

```python
student = {'name': 'Alice', 'age': 21, 'grade': 'A'}

# Get views (dynamic - reflect changes to original dict)
keys_view = student.keys()       # dict_keys(['name', 'age', 'grade'])
values_view = student.values()   # dict_values(['Alice', 21, 'A'])
items_view = student.items()     # dict_items([('name', 'Alice'), ...])

# Convert views to lists
keys_list = list(student.keys())
values_list = list(student.values())
items_list = list(student.items())

# Views are dynamic
student['new_key'] = 'new_value'
print(keys_view)  # Now includes 'new_key'

# Iterate over dictionary
for key in student:                    # Iterate over keys
    print(key, student[key])

for value in student.values():         # Iterate over values
    print(value)

for key, value in student.items():     # Iterate over key-value pairs
    print(f"{key}: {value}")
```

---

## 🎯 Advanced Dictionary Patterns

### 1. Dictionary as Counter

```python
from collections import Counter, defaultdict

# Manual counting
def count_characters(text):
    char_count = {}
    for char in text:
        char_count[char] = char_count.get(char, 0) + 1
    return char_count

# Using setdefault
def count_characters_setdefault(text):
    char_count = {}
    for char in text:
        char_count.setdefault(char, 0)
        char_count[char] += 1
    return char_count

# Using defaultdict
def count_characters_defaultdict(text):
    char_count = defaultdict(int)
    for char in text:
        char_count[char] += 1
    return dict(char_count)

# Using Counter (most Pythonic)
def count_characters_counter(text):
    return dict(Counter(text))

# Example usage
text = "hello world"
counts = count_characters_counter(text)
# {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1}
```

### 2. Dictionary as Graph Representation

```python
# Adjacency list representation
def build_graph(edges):
    """Build graph from edge list"""
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)  # For undirected graph
    return dict(graph)

# Example: Social network
friendships = [('Alice', 'Bob'), ('Bob', 'Charlie'), ('Alice', 'Charlie')]
social_graph = build_graph(friendships)
# {'Alice': ['Bob', 'Charlie'], 'Bob': ['Alice', 'Charlie'], 'Charlie': ['Bob', 'Alice']}

# Weighted graph
def build_weighted_graph(edges):
    """Build weighted graph from edge list with weights"""
    graph = defaultdict(dict)
    for u, v, weight in edges:
        graph[u][v] = weight
        graph[v][u] = weight  # For undirected graph
    return dict(graph)
```

### 3. Dictionary as Cache/Memoization

```python
# Simple memoization decorator
def memoize(func):
    cache = {}

    def wrapper(*args):
        if args in cache:
            return cache[args]

        result = func(*args)
        cache[args] = result
        return result

    wrapper.cache = cache  # Expose cache for inspection
    return wrapper

@memoize
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# LRU Cache implementation
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key in self.cache:
            # Move to end (most recent)
            self.cache.move_to_end(key)
            return self.cache[key]
        return -1

    def put(self, key, value):
        if key in self.cache:
            # Update existing key
            self.cache.move_to_end(key)
        elif len(self.cache) >= self.capacity:
            # Remove least recently used (first item)
            self.cache.popitem(last=False)

        self.cache[key] = value
```

### 4. Nested Dictionary Operations

```python
# Safe nested dictionary access
def safe_get(nested_dict, keys, default=None):
    """Safely get value from nested dictionary"""
    current = nested_dict
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current

# Example usage
data = {
    'users': {
        'alice': {
            'profile': {
                'age': 25,
                'city': 'NYC'
            }
        }
    }
}

age = safe_get(data, ['users', 'alice', 'profile', 'age'])  # 25
missing = safe_get(data, ['users', 'bob', 'profile', 'age'], 0)  # 0

# Auto-vivification (automatically create nested structure)
class AutoVivification(dict):
    def __missing__(self, key):
        value = self[key] = type(self)()
        return value

# Usage
nested = AutoVivification()
nested['level1']['level2']['level3'] = 'value'
# Automatically creates the nested structure
```

---

## 🚀 Performance Optimization

### 1. Hash Function Optimization

```python
# Good hash function properties
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __hash__(self):
        # Combine hashes of components
        return hash((self.x, self.y))

    def __eq__(self, other):
        # Must implement __eq__ if implementing __hash__
        return isinstance(other, Point) and self.x == other.x and self.y == other.y

# Custom hash for better distribution
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id

    def __hash__(self):
        # Use hash of immutable components
        return hash((self.name, self.student_id))

    def __eq__(self, other):
        return (isinstance(other, Student) and
                self.name == other.name and
                self.student_id == other.student_id)
```

### 2. Memory Efficiency

```python
import sys

def compare_memory_usage():
    """Compare memory usage of different dict implementations"""

    # Regular dict
    regular_dict = {i: i**2 for i in range(1000)}
    regular_size = sys.getsizeof(regular_dict)

    # Dict with pre-allocated size (not directly possible in Python)
    # But we can minimize resizing by creating with expected size
    large_dict = dict.fromkeys(range(1000))
    for i in range(1000):
        large_dict[i] = i**2
    large_size = sys.getsizeof(large_dict)

    print(f"Regular dict: {regular_size} bytes")
    print(f"Pre-sized dict: {large_size} bytes")

# Use __slots__ for objects used as dict keys frequently
class SlottedPoint:
    __slots__ = ['x', 'y']

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __hash__(self):
        return hash((self.x, self.y))

    def __eq__(self, other):
        return isinstance(other, SlottedPoint) and self.x == other.x and self.y == other.y
```

### 3. Algorithm Optimization

```python
# Efficient dictionary operations
def group_by_key(items, key_func):
    """Group items by key function result"""
    groups = defaultdict(list)
    for item in items:
        groups[key_func(item)].append(item)
    return dict(groups)

def invert_dictionary(d):
    """Invert dictionary (values become keys)"""
    # Handle case where multiple keys map to same value
    inverted = defaultdict(list)
    for key, value in d.items():
        inverted[value].append(key)
    return dict(inverted)

def merge_dictionaries(*dicts):
    """Merge multiple dictionaries efficiently"""
    result = {}
    for d in dicts:
        result.update(d)
    return result

# For Python 3.9+, use union operator
def merge_dictionaries_modern(*dicts):
    result = {}
    for d in dicts:
        result |= d
    return result

# Dictionary filtering
def filter_dict(d, predicate):
    """Filter dictionary by predicate function"""
    return {k: v for k, v in d.items() if predicate(k, v)}

# Example usage
students = {'alice': 85, 'bob': 92, 'charlie': 78, 'diana': 95}
high_scorers = filter_dict(students, lambda k, v: v >= 90)
# {'bob': 92, 'diana': 95}
```

---

## 🎯 Common Dictionary Algorithms

### 1. Two Sum Problem

```python
def two_sum(nums, target):
    """
    Find two numbers that add up to target
    Time: O(n), Space: O(n)
    """
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []

def two_sum_all_pairs(nums, target):
    """Find all pairs that sum to target"""
    seen = defaultdict(list)
    pairs = []

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            for j in seen[complement]:
                pairs.append([j, i])
        seen[num].append(i)

    return pairs
```

### 2. Anagram Detection

```python
def is_anagram(s1, s2):
    """Check if two strings are anagrams"""
    if len(s1) != len(s2):
        return False

    char_count = {}

    # Count characters in first string
    for char in s1:
        char_count[char] = char_count.get(char, 0) + 1

    # Subtract characters from second string
    for char in s2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] == 0:
            del char_count[char]

    return len(char_count) == 0

def group_anagrams(words):
    """Group words that are anagrams of each other"""
    anagram_groups = defaultdict(list)

    for word in words:
        # Use sorted string as key
        key = ''.join(sorted(word))
        anagram_groups[key].append(word)

    return list(anagram_groups.values())

# Example
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = group_anagrams(words)
# [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

### 3. Frequency Analysis

```python
def most_frequent_k(items, k):
    """Find k most frequent items"""
    from collections import Counter
    import heapq

    # Count frequencies
    freq = Counter(items)

    # Use heap to find top k
    return heapq.nlargest(k, freq.items(), key=lambda x: x[1])

def frequency_sort(items):
    """Sort items by frequency (descending)"""
    freq = Counter(items)
    return sorted(items, key=lambda x: (-freq[x], x))

def first_non_repeating_char(s):
    """Find first non-repeating character"""
    char_count = {}

    # Count all characters
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1

    # Find first character with count 1
    for char in s:
        if char_count[char] == 1:
            return char

    return None
```

### 4. Subset and Subarray Problems

```python
def subarray_sum_equals_k(nums, k):
    """Count subarrays with sum equal to k"""
    count = 0
    prefix_sum = 0
    sum_count = {0: 1}  # Handle subarrays starting from index 0

    for num in nums:
        prefix_sum += num

        # Check if (prefix_sum - k) exists
        if prefix_sum - k in sum_count:
            count += sum_count[prefix_sum - k]

        # Update count of current prefix sum
        sum_count[prefix_sum] = sum_count.get(prefix_sum, 0) + 1

    return count

def longest_substring_without_repeating(s):
    """Find length of longest substring without repeating characters"""
    char_index = {}
    max_length = 0
    start = 0

    for end, char in enumerate(s):
        if char in char_index and char_index[char] >= start:
            # Move start to after the repeating character
            start = char_index[char] + 1

        char_index[char] = end
        max_length = max(max_length, end - start + 1)

    return max_length
```

---

## 🎯 Real-World Applications

### 1. Configuration Management

```python
class ConfigManager:
    """Hierarchical configuration with overrides"""

    def __init__(self):
        self.configs = {}
        self.defaults = {}

    def set_default(self, key, value):
        """Set default configuration value"""
        self.defaults[key] = value

    def set_config(self, section, key, value):
        """Set configuration value for specific section"""
        if section not in self.configs:
            self.configs[section] = {}
        self.configs[section][key] = value

    def get_config(self, section, key):
        """Get configuration value with fallback to defaults"""
        if section in self.configs and key in self.configs[section]:
            return self.configs[section][key]
        return self.defaults.get(key)

    def get_all_configs(self, section):
        """Get all configs for section with defaults"""
        result = self.defaults.copy()
        if section in self.configs:
            result.update(self.configs[section])
        return result
```

### 2. Database Query Builder

```python
class QueryBuilder:
    """SQL query builder using dictionary for conditions"""

    def __init__(self, table):
        self.table = table
        self.conditions = {}
        self.fields = []
        self.order_by = []
        self.limit_value = None

    def select(self, *fields):
        """Select specific fields"""
        self.fields.extend(fields)
        return self

    def where(self, **conditions):
        """Add WHERE conditions"""
        self.conditions.update(conditions)
        return self

    def order(self, field, direction='ASC'):
        """Add ORDER BY clause"""
        self.order_by.append(f"{field} {direction}")
        return self

    def limit(self, count):
        """Add LIMIT clause"""
        self.limit_value = count
        return self

    def build(self):
        """Build the SQL query string"""
        # SELECT clause
        if self.fields:
            select_clause = f"SELECT {', '.join(self.fields)}"
        else:
            select_clause = "SELECT *"

        # FROM clause
        from_clause = f"FROM {self.table}"

        # WHERE clause
        where_clause = ""
        if self.conditions:
            conditions = [f"{k} = '{v}'" for k, v in self.conditions.items()]
            where_clause = f"WHERE {' AND '.join(conditions)}"

        # ORDER BY clause
        order_clause = ""
        if self.order_by:
            order_clause = f"ORDER BY {', '.join(self.order_by)}"

        # LIMIT clause
        limit_clause = ""
        if self.limit_value:
            limit_clause = f"LIMIT {self.limit_value}"

        # Combine all clauses
        query_parts = [select_clause, from_clause, where_clause, order_clause, limit_clause]
        return ' '.join(part for part in query_parts if part)

# Usage
query = (QueryBuilder('users')
         .select('name', 'email')
         .where(age=25, city='NYC')
         .order('name')
         .limit(10)
         .build())
```

---

## 💡 Common Pitfalls and Best Practices

### 1. Mutable Keys

```python
# BAD: Using mutable objects as keys
lst = [1, 2, 3]
d = {lst: 'value'}  # TypeError: unhashable type: 'list'

# GOOD: Use immutable objects as keys
tup = (1, 2, 3)
d = {tup: 'value'}  # OK

# Convert mutable to immutable
def make_hashable(obj):
    """Convert mutable object to hashable equivalent"""
    if isinstance(obj, dict):
        return tuple(sorted(obj.items()))
    elif isinstance(obj, list):
        return tuple(obj)
    elif isinstance(obj, set):
        return frozenset(obj)
    return obj
```

### 2. Dictionary Iteration Safety

```python
# BAD: Modifying dictionary during iteration
d = {'a': 1, 'b': 2, 'c': 3}
for key in d:
    if d[key] > 1:
        del d[key]  # RuntimeError: dictionary changed size during iteration

# GOOD: Create copy of keys for iteration
d = {'a': 1, 'b': 2, 'c': 3}
for key in list(d.keys()):  # Convert to list first
    if d[key] > 1:
        del d[key]

# Or use dictionary comprehension
d = {k: v for k, v in d.items() if v <= 1}
```

### 3. Performance Considerations

```python
# Avoid repeated dictionary access
# BAD: Multiple lookups
if 'key' in d:
    value = d['key']
    process(value)

# GOOD: Single lookup with exception handling
try:
    value = d['key']
    process(value)
except KeyError:
    handle_missing_key()

# Or use get() with default
value = d.get('key')
if value is not None:
    process(value)
```

---

## 🧪 Practice Problems

### Beginner Level
1. **Word Count**: Count frequency of words in text
2. **Two Sum**: Find two numbers that add to target
3. **Anagram Check**: Determine if two strings are anagrams
4. **Group By**: Group items by a specific attribute

### Intermediate Level
1. **Subarray Sum**: Find subarrays with given sum using prefix sums
2. **Longest Substring**: Longest substring without repeating characters
3. **Top K Frequent**: Find k most frequent elements
4. **Valid Sudoku**: Check if Sudoku board is valid

### Advanced Level
1. **LRU Cache**: Implement Least Recently Used cache
2. **Word Ladder**: Transform one word to another using dictionary
3. **Alien Dictionary**: Determine order of characters in alien language
4. **Design Twitter**: Implement basic Twitter functionality

---

## 💡 Key Takeaways

1. **Hash Table Mastery**: Understand how dictionaries work internally
2. **Key Design**: Choose appropriate keys for optimal performance
3. **Pattern Recognition**: Master dictionary-based algorithms
4. **Performance Awareness**: Know when to use dictionaries vs other structures
5. **Real-World Applications**: Dictionaries are fundamental to many systems

## 📚 Next Steps

- Practice hash table problems on LeetCode
- Study advanced hashing techniques (consistent hashing, bloom filters)
- Learn about dictionary variants (OrderedDict, defaultdict, Counter)
- Explore dictionary applications in databases and caching
- Understand dictionary role in Python's object system (__dict__)