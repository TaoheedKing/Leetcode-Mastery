# Python Sets: Complete Mastery Guide

## Table of Contents
1. [Introduction to Sets](#introduction-to-sets)
2. [Set Fundamentals](#set-fundamentals)
3. [Internal Structure and Memory](#internal-structure-and-memory)
4. [Complete Method Reference](#complete-method-reference)
5. [Set Operations Deep Dive](#set-operations-deep-dive)
6. [Essential Patterns and Algorithms](#essential-patterns-and-algorithms)
7. [Performance Analysis](#performance-analysis)
8. [Real-World Applications](#real-world-applications)
9. [Common Pitfalls and Best Practices](#common-pitfalls-and-best-practices)
10. [Advanced Set Techniques](#advanced-set-techniques)

---

## Introduction to Sets

### What is a Set?

A **set** is an unordered collection of unique elements. Think of it like a mathematical set - no duplicates allowed, and order doesn't matter.

**Real-world analogy**: Imagine a bag of unique marbles. You can't have two identical marbles, and the order you put them in doesn't matter.

### Key Characteristics
- **Unordered**: Elements have no index or position
- **Unique**: No duplicate elements allowed
- **Mutable**: You can add/remove elements (but elements themselves must be immutable)
- **Iterable**: You can loop through elements

### Why Use Sets?
```python
# Problem: Remove duplicates from a list
numbers = [1, 2, 2, 3, 3, 3, 4]

# Without sets (inefficient)
unique_numbers = []
for num in numbers:
    if num not in unique_numbers:  # O(n) operation each time!
        unique_numbers.append(num)

# With sets (efficient)
unique_numbers = list(set(numbers))  # O(n) total!
```

---

## Set Fundamentals

### Creating Sets

#### Method 1: Set Literal (Curly Braces)
```python
# Basic set creation
fruits = {"apple", "banana", "orange"}
print(fruits)  # {'banana', 'orange', 'apple'} - order may vary!

# Mixed data types (but all must be immutable)
mixed_set = {1, "hello", 3.14, True}
print(mixed_set)  # {1, 3.14, 'hello'} - True becomes 1 due to bool/int equivalence
```

#### Method 2: set() Constructor
```python
# From a list
numbers = set([1, 2, 3, 2, 1])  # Duplicates automatically removed
print(numbers)  # {1, 2, 3}

# From a string
letters = set("hello")
print(letters)  # {'h', 'e', 'l', 'o'} - duplicates removed

# Empty set (IMPORTANT: {} creates a dict, not a set!)
empty_set = set()  # Correct way
# empty_dict = {}  # This is a dictionary!
```

#### Method 3: Set Comprehension
```python
# Create set of squares
squares = {x**2 for x in range(5)}
print(squares)  # {0, 1, 4, 9, 16}

# Create set of even numbers
evens = {x for x in range(10) if x % 2 == 0}
print(evens)  # {0, 2, 4, 6, 8}
```

### Set vs Other Data Structures

| Feature | Set | List | Dict | Tuple |
|---------|-----|------|------|-------|
| Ordered | ❌ | ✅ | ✅ (Python 3.7+) | ✅ |
| Duplicates | ❌ | ✅ | ❌ (keys) | ✅ |
| Mutable | ✅ | ✅ | ✅ | ❌ |
| Indexed | ❌ | ✅ | ✅ (by key) | ✅ |
| Lookup Speed | O(1) avg | O(n) | O(1) avg | O(n) |

---

## Internal Structure and Memory

### How Sets Work Internally

Sets in Python are implemented using **hash tables**, similar to dictionaries but simpler.

```
Visual Representation of Set Internal Structure:

Hash Table for set {10, 25, 30}:
┌─────┬─────────────┐
│ 0   │             │
├─────┼─────────────┤
│ 1   │             │
├─────┼─────────────┤
│ 2   │    10       │ ← hash(10) % table_size = 2
├─────┼─────────────┤
│ 3   │             │
├─────┼─────────────┤
│ 4   │    25       │ ← hash(25) % table_size = 4
├─────┼─────────────┤
│ 5   │    30       │ ← hash(30) % table_size = 5
├─────┼─────────────┤
│ 6   │             │
├─────┼─────────────┤
│ 7   │             │
└─────┴─────────────┘
```

### Hash Function Requirements

Elements in sets must be **hashable** (immutable):

```python
# Valid set elements (immutable/hashable)
valid_set = {
    42,           # int
    3.14,         # float
    "hello",      # string
    (1, 2, 3),    # tuple
    True,         # bool
    frozenset([1, 2])  # frozenset
}

# Invalid set elements (mutable/unhashable)
try:
    invalid_set = {[1, 2, 3]}  # list - ERROR!
except TypeError as e:
    print(f"Error: {e}")  # unhashable type: 'list'

try:
    invalid_set = {{1, 2, 3}}  # set - ERROR!
except TypeError as e:
    print(f"Error: {e}")  # unhashable type: 'set'
```

### Memory Efficiency

```python
import sys

# Compare memory usage
my_list = [1, 2, 3, 4, 5] * 1000  # 5000 elements with duplicates
my_set = set(my_list)              # 5 unique elements

print(f"List size: {sys.getsizeof(my_list)} bytes")
print(f"Set size: {sys.getsizeof(my_set)} bytes")
print(f"List length: {len(my_list)}")
print(f"Set length: {len(my_set)}")
```

---

## Complete Method Reference

### Basic Operations

#### Adding Elements

```python
fruits = {"apple", "banana"}

# add() - Add single element
fruits.add("orange")
print(fruits)  # {'apple', 'banana', 'orange'}

# Adding duplicate does nothing
fruits.add("apple")  # No error, no change
print(fruits)  # {'apple', 'banana', 'orange'}

# update() - Add multiple elements
fruits.update(["grape", "mango"])
print(fruits)  # {'apple', 'banana', 'orange', 'grape', 'mango'}

# update() can take any iterable
fruits.update("kiwi")  # Adds 'k', 'i', 'w', 'i' → 'k', 'i', 'w'
print(fruits)
```

#### Removing Elements

```python
numbers = {1, 2, 3, 4, 5}

# remove() - Remove element (raises KeyError if not found)
numbers.remove(3)
print(numbers)  # {1, 2, 4, 5}

try:
    numbers.remove(10)  # KeyError!
except KeyError:
    print("Element not found!")

# discard() - Remove element (no error if not found)
numbers.discard(4)     # Removes 4
numbers.discard(10)    # No error, no change
print(numbers)  # {1, 2, 5}

# pop() - Remove and return arbitrary element
element = numbers.pop()
print(f"Removed: {element}")
print(f"Remaining: {numbers}")

# clear() - Remove all elements
numbers.clear()
print(numbers)  # set()
```

### Set Theory Operations

#### Union (|, union())
Combines all unique elements from both sets:

```python
set1 = {1, 2, 3}
set2 = {3, 4, 5}

# Method 1: Using | operator
result1 = set1 | set2
print(result1)  # {1, 2, 3, 4, 5}

# Method 2: Using union() method
result2 = set1.union(set2)
print(result2)  # {1, 2, 3, 4, 5}

# Union with multiple sets
set3 = {5, 6, 7}
result3 = set1.union(set2, set3)
print(result3)  # {1, 2, 3, 4, 5, 6, 7}

# Visual representation:
"""
set1: {1, 2, 3}
set2:    {3, 4, 5}
         ▼
union: {1, 2, 3, 4, 5}
"""
```

#### Intersection (&, intersection())
Elements common to both sets:

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Method 1: Using & operator
common = set1 & set2
print(common)  # {3, 4}

# Method 2: Using intersection() method
common2 = set1.intersection(set2)
print(common2)  # {3, 4}

# Intersection with multiple sets
set3 = {4, 5, 6, 7}
common3 = set1.intersection(set2, set3)
print(common3)  # {4}

# Visual representation:
"""
set1: {1, 2, 3, 4}
set2:       {3, 4, 5, 6}
            ▼
intersection: {3, 4}
"""
```

#### Difference (-, difference())
Elements in first set but not in second:

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Method 1: Using - operator
diff = set1 - set2
print(diff)  # {1, 2}

# Method 2: Using difference() method
diff2 = set1.difference(set2)
print(diff2)  # {1, 2}

# Note: Order matters!
diff3 = set2 - set1
print(diff3)  # {5, 6}

# Visual representation:
"""
set1: {1, 2, 3, 4}
set2:       {3, 4, 5, 6}
            ▼
set1 - set2: {1, 2}
set2 - set1: {5, 6}
"""
```

#### Symmetric Difference (^, symmetric_difference())
Elements in either set, but not in both:

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Method 1: Using ^ operator
sym_diff = set1 ^ set2
print(sym_diff)  # {1, 2, 5, 6}

# Method 2: Using symmetric_difference() method
sym_diff2 = set1.symmetric_difference(set2)
print(sym_diff2)  # {1, 2, 5, 6}

# Equivalent to: (set1 - set2) | (set2 - set1)
equivalent = (set1 - set2) | (set2 - set1)
print(equivalent)  # {1, 2, 5, 6}

# Visual representation:
"""
set1: {1, 2, 3, 4}
set2:       {3, 4, 5, 6}
            ▼
symmetric_difference: {1, 2, 5, 6}
"""
```

### Update Operations (In-Place)

```python
set1 = {1, 2, 3}
set2 = {3, 4, 5}

# update() / |= - In-place union
set1 |= set2  # Same as set1.update(set2)
print(set1)  # {1, 2, 3, 4, 5}

set1 = {1, 2, 3}
# intersection_update() / &= - In-place intersection
set1 &= set2  # Same as set1.intersection_update(set2)
print(set1)  # {3}

set1 = {1, 2, 3}
# difference_update() / -= - In-place difference
set1 -= set2  # Same as set1.difference_update(set2)
print(set1)  # {1, 2}

set1 = {1, 2, 3}
# symmetric_difference_update() / ^= - In-place symmetric difference
set1 ^= set2  # Same as set1.symmetric_difference_update(set2)
print(set1)  # {1, 2, 4, 5}
```

### Subset and Superset Tests

```python
set1 = {1, 2}
set2 = {1, 2, 3, 4}
set3 = {1, 2, 5}

# issubset() / <= - Check if subset
print(set1.issubset(set2))    # True (set1 ⊆ set2)
print(set1 <= set2)           # True

# issuperset() / >= - Check if superset
print(set2.issuperset(set1))  # True (set2 ⊇ set1)
print(set2 >= set1)           # True

# Proper subset/superset (< and >)
print(set1 < set2)            # True (proper subset)
print(set1 < set1)            # False (not proper)

# isdisjoint() - Check if no common elements
print(set1.isdisjoint(set3))  # False (they share {1, 2})
print(set2.isdisjoint({5, 6}))  # True (no common elements)

# Visual representation:
"""
set1: {1, 2}      ⊆ subset of set2
set2: {1, 2, 3, 4} ⊇ superset of set1
set3: {1, 2, 5}    ⊄ not disjoint with set1
"""
```

---

## Essential Patterns and Algorithms

### Pattern 1: Duplicate Detection and Removal

```python
def find_duplicates(arr):
    """Find all duplicate elements in an array."""
    seen = set()
    duplicates = set()

    for item in arr:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return list(duplicates)

# Example usage
numbers = [1, 2, 3, 2, 4, 5, 3, 6, 1]
dups = find_duplicates(numbers)
print(f"Duplicates: {dups}")  # [1, 2, 3]

def remove_duplicates_preserve_order(arr):
    """Remove duplicates while preserving first occurrence order."""
    seen = set()
    result = []

    for item in arr:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result

# Example usage
unique_ordered = remove_duplicates_preserve_order(numbers)
print(f"Unique (ordered): {unique_ordered}")  # [1, 2, 3, 4, 5, 6]
```

### Pattern 2: Set-Based Lookups

```python
def filter_by_whitelist(items, allowed_items):
    """Filter items to only include those in whitelist."""
    allowed_set = set(allowed_items)  # O(1) lookups
    return [item for item in items if item in allowed_set]

def filter_by_blacklist(items, forbidden_items):
    """Filter items to exclude those in blacklist."""
    forbidden_set = set(forbidden_items)  # O(1) lookups
    return [item for item in items if item not in forbidden_set]

# Example usage
all_items = ["apple", "banana", "orange", "grape", "kiwi"]
allowed = ["apple", "orange", "kiwi"]
forbidden = ["banana", "grape"]

whitelist_result = filter_by_whitelist(all_items, allowed)
blacklist_result = filter_by_blacklist(all_items, forbidden)

print(f"Whitelist result: {whitelist_result}")  # ['apple', 'orange', 'kiwi']
print(f"Blacklist result: {blacklist_result}")  # ['apple', 'orange', 'kiwi']
```

### Pattern 3: Two-Set Problems

```python
def find_intersection_of_arrays(arr1, arr2):
    """Find common elements between two arrays."""
    return list(set(arr1) & set(arr2))

def find_unique_to_each(arr1, arr2):
    """Find elements unique to each array."""
    set1, set2 = set(arr1), set(arr2)

    unique_to_first = list(set1 - set2)
    unique_to_second = list(set2 - set1)

    return unique_to_first, unique_to_second

def find_all_differences(arr1, arr2):
    """Find all elements that are not common."""
    set1, set2 = set(arr1), set(arr2)
    return list(set1 ^ set2)  # Symmetric difference

# Example usage
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

intersection = find_intersection_of_arrays(list1, list2)
unique1, unique2 = find_unique_to_each(list1, list2)
all_diff = find_all_differences(list1, list2)

print(f"Intersection: {intersection}")     # [4, 5]
print(f"Unique to first: {unique1}")      # [1, 2, 3]
print(f"Unique to second: {unique2}")     # [6, 7, 8]
print(f"All differences: {all_diff}")     # [1, 2, 3, 6, 7, 8]
```

### Pattern 4: Set-Based Grouping

```python
def group_anagrams(words):
    """Group words that are anagrams of each other."""
    groups = {}

    for word in words:
        # Use sorted characters as key
        key = ''.join(sorted(word.lower()))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)

    return list(groups.values())

def find_words_with_unique_letters(words):
    """Find words where all letters are unique."""
    result = []

    for word in words:
        if len(word) == len(set(word.lower())):
            result.append(word)

    return result

# Example usage
word_list = ["eat", "tea", "tan", "ate", "nat", "bat", "tab"]
anagram_groups = group_anagrams(word_list)
print(f"Anagram groups: {anagram_groups}")

words = ["hello", "world", "python", "unique", "aabbcc"]
unique_letter_words = find_words_with_unique_letters(words)
print(f"Words with unique letters: {unique_letter_words}")
```

---

## Performance Analysis

### Time Complexity

| Operation | Average Case | Worst Case | Notes |
|-----------|-------------|------------|-------|
| `in` (membership) | O(1) | O(n) | Hash collision worst case |
| `add()` | O(1) | O(n) | May trigger resize |
| `remove()` / `discard()` | O(1) | O(n) | Hash collision worst case |
| `pop()` | O(1) | O(1) | Arbitrary element |
| `clear()` | O(1) | O(1) | Just resets table |
| `union()` | O(len(s1) + len(s2)) | O(len(s1) + len(s2)) | |
| `intersection()` | O(min(len(s1), len(s2))) | O(len(s1) * len(s2)) | |
| `difference()` | O(len(s1)) | O(len(s1) * len(s2)) | |

### Space Complexity
- **Storage**: O(n) where n is number of elements
- **Load Factor**: Python maintains ~2/3 load factor
- **Memory Overhead**: ~3x the size of stored elements due to hash table structure

### Performance Benchmarks

```python
import time

def benchmark_membership_test():
    """Compare membership testing: list vs set."""
    size = 10000
    test_list = list(range(size))
    test_set = set(range(size))
    target = size - 1  # Worst case for list

    # List membership test
    start = time.time()
    for _ in range(1000):
        result = target in test_list
    list_time = time.time() - start

    # Set membership test
    start = time.time()
    for _ in range(1000):
        result = target in test_set
    set_time = time.time() - start

    print(f"List membership test: {list_time:.6f} seconds")
    print(f"Set membership test: {set_time:.6f} seconds")
    print(f"Set is {list_time / set_time:.1f}x faster")

benchmark_membership_test()
```

---

## Real-World Applications

### Application 1: User Permission Systems

```python
class User:
    def __init__(self, username):
        self.username = username
        self.permissions = set()

    def grant_permission(self, permission):
        """Grant a permission to user."""
        self.permissions.add(permission)

    def revoke_permission(self, permission):
        """Revoke a permission from user."""
        self.permissions.discard(permission)

    def has_permission(self, permission):
        """Check if user has specific permission."""
        return permission in self.permissions

    def has_all_permissions(self, required_permissions):
        """Check if user has all required permissions."""
        return set(required_permissions).issubset(self.permissions)

    def has_any_permission(self, permissions_list):
        """Check if user has any of the given permissions."""
        return not set(permissions_list).isdisjoint(self.permissions)

# Example usage
user = User("alice")
user.grant_permission("read")
user.grant_permission("write")
user.grant_permission("execute")

# Check permissions
print(user.has_permission("read"))                    # True
print(user.has_all_permissions(["read", "write"]))    # True
print(user.has_all_permissions(["read", "admin"]))    # False
print(user.has_any_permission(["admin", "delete"]))   # False
```

### Application 2: Data Validation and Cleaning

```python
class DataValidator:
    def __init__(self):
        self.valid_countries = {
            "US", "CA", "UK", "DE", "FR", "JP", "AU", "IN", "BR", "MX"
        }
        self.valid_currencies = {
            "USD", "EUR", "GBP", "JPY", "CAD", "AUD", "INR", "BRL"
        }

    def validate_records(self, records):
        """Validate a list of records and return valid/invalid sets."""
        valid_records = []
        invalid_records = []
        errors = []

        for i, record in enumerate(records):
            record_errors = []

            # Validate country
            if record.get("country") not in self.valid_countries:
                record_errors.append(f"Invalid country: {record.get('country')}")

            # Validate currency
            if record.get("currency") not in self.valid_currencies:
                record_errors.append(f"Invalid currency: {record.get('currency')}")

            if record_errors:
                invalid_records.append((i, record))
                errors.extend(record_errors)
            else:
                valid_records.append(record)

        return valid_records, invalid_records, errors

    def get_missing_countries(self, data_countries):
        """Find countries in data that aren't in valid set."""
        data_set = set(data_countries)
        return data_set - self.valid_countries

    def suggest_valid_countries(self, invalid_country):
        """Suggest valid countries similar to invalid one."""
        # Simple suggestion based on first letter
        suggestions = {
            country for country in self.valid_countries
            if country[0] == invalid_country[0]
        }
        return suggestions

# Example usage
validator = DataValidator()
sample_data = [
    {"country": "US", "currency": "USD", "amount": 100},
    {"country": "XX", "currency": "USD", "amount": 200},  # Invalid country
    {"country": "UK", "currency": "ZZZ", "amount": 150},  # Invalid currency
]

valid, invalid, errors = validator.validate_records(sample_data)
print(f"Valid records: {len(valid)}")
print(f"Invalid records: {len(invalid)}")
print(f"Errors: {errors}")
```

### Application 3: Social Network Analysis

```python
class SocialNetwork:
    def __init__(self):
        self.friendships = {}  # user -> set of friends

    def add_user(self, user):
        """Add a new user to the network."""
        if user not in self.friendships:
            self.friendships[user] = set()

    def add_friendship(self, user1, user2):
        """Add bidirectional friendship."""
        self.add_user(user1)
        self.add_user(user2)
        self.friendships[user1].add(user2)
        self.friendships[user2].add(user1)

    def remove_friendship(self, user1, user2):
        """Remove bidirectional friendship."""
        self.friendships[user1].discard(user2)
        self.friendships[user2].discard(user1)

    def get_mutual_friends(self, user1, user2):
        """Find mutual friends between two users."""
        friends1 = self.friendships.get(user1, set())
        friends2 = self.friendships.get(user2, set())
        return friends1 & friends2

    def suggest_friends(self, user):
        """Suggest friends based on mutual connections."""
        if user not in self.friendships:
            return set()

        user_friends = self.friendships[user]
        suggestions = set()

        # Find friends of friends
        for friend in user_friends:
            friends_of_friend = self.friendships[friend]
            suggestions.update(friends_of_friend)

        # Remove user themselves and existing friends
        suggestions.discard(user)
        suggestions -= user_friends

        return suggestions

    def find_isolated_users(self):
        """Find users with no friends."""
        return {user for user, friends in self.friendships.items()
                if len(friends) == 0}

# Example usage
network = SocialNetwork()

# Build network
users = ["Alice", "Bob", "Charlie", "David", "Eve"]
for user in users:
    network.add_user(user)

# Add friendships
friendships = [
    ("Alice", "Bob"), ("Alice", "Charlie"),
    ("Bob", "Charlie"), ("Bob", "David"),
    ("Charlie", "David")
]

for user1, user2 in friendships:
    network.add_friendship(user1, user2)

# Analyze network
mutual = network.get_mutual_friends("Alice", "David")
suggestions = network.suggest_friends("Eve")
isolated = network.find_isolated_users()

print(f"Mutual friends of Alice and David: {mutual}")  # {'Bob', 'Charlie'}
print(f"Friend suggestions for Eve: {suggestions}")     # set() (no connections)
print(f"Isolated users: {isolated}")                    # {'Eve'}
```

---

## Common Pitfalls and Best Practices

### Pitfall 1: Trying to Add Mutable Elements

```python
# ❌ WRONG - This will cause an error
try:
    my_set = {[1, 2, 3]}  # Lists are mutable!
except TypeError as e:
    print(f"Error: {e}")

# ✅ CORRECT - Use tuples instead
my_set = {(1, 2, 3)}  # Tuples are immutable
print(my_set)

# ❌ WRONG - Modifying elements after adding
coordinates = [(0, 0), (1, 1), (2, 2)]
coord_set = set(coordinates)
# coordinates[0] = (3, 3)  # If this was possible, it would break the set!

# ✅ CORRECT - Use frozenset for nested collections
nested_sets = {frozenset([1, 2]), frozenset([3, 4])}
print(nested_sets)
```

### Pitfall 2: Assuming Order is Preserved

```python
# ❌ WRONG - Assuming sets maintain insertion order
def get_first_element_wrong(my_set):
    # This is unreliable - sets are unordered!
    return list(my_set)[0]

# ✅ CORRECT - If you need order, use different approach
def get_first_added_element(items):
    """If you need to track insertion order, keep a separate list."""
    seen = set()
    ordered_unique = []

    for item in items:
        if item not in seen:
            seen.add(item)
            ordered_unique.append(item)

    return ordered_unique[0] if ordered_unique else None

# Example
items = [3, 1, 4, 1, 5, 9, 2, 6, 5]
first_unique = get_first_added_element(items)
print(f"First unique element: {first_unique}")  # 3
```

### Pitfall 3: Modifying Set During Iteration

```python
# ❌ WRONG - Modifying set while iterating
numbers = {1, 2, 3, 4, 5}
# for num in numbers:
#     if num % 2 == 0:
#         numbers.remove(num)  # RuntimeError!

# ✅ CORRECT - Create copy or collect items to remove
numbers = {1, 2, 3, 4, 5}

# Method 1: Iterate over copy
for num in numbers.copy():
    if num % 2 == 0:
        numbers.remove(num)

# Method 2: Collect items to remove
numbers = {1, 2, 3, 4, 5}
to_remove = {num for num in numbers if num % 2 == 0}
numbers -= to_remove

print(numbers)  # {1, 3, 5}
```

### Best Practice 1: Use Set Operations Instead of Loops

```python
# ❌ SLOW - Using loops for set operations
def find_common_elements_slow(list1, list2):
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common

# ✅ FAST - Using set operations
def find_common_elements_fast(list1, list2):
    return list(set(list1) & set(list2))

# Benchmark the difference
import time

large_list1 = list(range(10000))
large_list2 = list(range(5000, 15000))

start = time.time()
result1 = find_common_elements_slow(large_list1, large_list2)
slow_time = time.time() - start

start = time.time()
result2 = find_common_elements_fast(large_list1, large_list2)
fast_time = time.time() - start

print(f"Slow method: {slow_time:.4f} seconds")
print(f"Fast method: {fast_time:.4f} seconds")
print(f"Speedup: {slow_time / fast_time:.1f}x")
```

### Best Practice 2: Use frozenset for Immutable Sets

```python
# When you need an immutable set (e.g., as dict key or set element)
def create_user_groups():
    """Create groups that can be used as dict keys."""
    admin_group = frozenset(["alice", "bob"])
    user_group = frozenset(["charlie", "david", "eve"])
    guest_group = frozenset(["frank"])

    # Can use frozensets as dictionary keys
    permissions = {
        admin_group: {"read", "write", "delete", "admin"},
        user_group: {"read", "write"},
        guest_group: {"read"}
    }

    return permissions

groups = create_user_groups()
print(groups)

# Can also nest frozensets in sets
group_combinations = {
    frozenset(["admin", "user"]),
    frozenset(["user", "guest"]),
    frozenset(["admin", "guest"])
}
print(group_combinations)
```

---

## Advanced Set Techniques

### Technique 1: Set-Based Caching

```python
class MemoizedFunction:
    """Use sets to cache function results and track computed inputs."""

    def __init__(self, func):
        self.func = func
        self.computed_inputs = set()
        self.cache = {}

    def __call__(self, *args):
        # Convert args to something hashable
        key = args if all(isinstance(arg, (int, str, tuple)) for arg in args) else str(args)

        if key not in self.computed_inputs:
            result = self.func(*args)
            self.cache[key] = result
            self.computed_inputs.add(key)
            print(f"Computed for {args}")
        else:
            print(f"Retrieved from cache for {args}")

        return self.cache[key]

    def get_cache_stats(self):
        return {
            "total_calls": len(self.computed_inputs),
            "cached_inputs": list(self.computed_inputs)
        }

# Example usage
@MemoizedFunction
def expensive_computation(n):
    """Simulate expensive computation."""
    time.sleep(0.1)  # Simulate work
    return n ** 2

# Test caching
print(expensive_computation(5))  # Computed
print(expensive_computation(3))  # Computed
print(expensive_computation(5))  # Retrieved from cache
print(expensive_computation.get_cache_stats())
```

### Technique 2: Set-Based State Machines

```python
class StateMachine:
    """Use sets to define valid state transitions."""

    def __init__(self, initial_state, valid_states, transitions):
        self.current_state = initial_state
        self.valid_states = set(valid_states)
        self.transitions = {}

        # Convert transitions to sets for fast lookup
        for from_state, to_states in transitions.items():
            self.transitions[from_state] = set(to_states)

    def can_transition_to(self, new_state):
        """Check if transition is valid."""
        if self.current_state not in self.transitions:
            return False
        return new_state in self.transitions[self.current_state]

    def transition_to(self, new_state):
        """Attempt to transition to new state."""
        if not self.can_transition_to(new_state):
            raise ValueError(f"Invalid transition from {self.current_state} to {new_state}")

        old_state = self.current_state
        self.current_state = new_state
        print(f"Transitioned from {old_state} to {new_state}")

    def get_valid_transitions(self):
        """Get all valid transitions from current state."""
        return self.transitions.get(self.current_state, set())

# Example: Document workflow state machine
states = ["draft", "review", "approved", "published", "archived"]
transitions = {
    "draft": ["review", "archived"],
    "review": ["draft", "approved", "archived"],
    "approved": ["published", "archived"],
    "published": ["archived"],
    "archived": []  # Terminal state
}

document = StateMachine("draft", states, transitions)

# Test transitions
print(f"Current state: {document.current_state}")
print(f"Valid transitions: {document.get_valid_transitions()}")

document.transition_to("review")
document.transition_to("approved")
document.transition_to("published")

try:
    document.transition_to("draft")  # Invalid!
except ValueError as e:
    print(f"Error: {e}")
```

### Technique 3: Set-Based Data Synchronization

```python
class DataSynchronizer:
    """Use sets to efficiently sync data between sources."""

    def __init__(self):
        self.local_data = set()
        self.remote_data = set()

    def update_local(self, data):
        """Update local dataset."""
        self.local_data = set(data)

    def update_remote(self, data):
        """Update remote dataset."""
        self.remote_data = set(data)

    def get_sync_operations(self):
        """Calculate what operations needed to sync local with remote."""
        to_add = self.remote_data - self.local_data      # In remote, not local
        to_remove = self.local_data - self.remote_data   # In local, not remote
        unchanged = self.local_data & self.remote_data   # In both

        return {
            "add": list(to_add),
            "remove": list(to_remove),
            "unchanged": list(unchanged),
            "total_operations": len(to_add) + len(to_remove)
        }

    def sync_local_to_remote(self):
        """Sync local data to match remote."""
        operations = self.get_sync_operations()

        # Simulate sync operations
        for item in operations["add"]:
            print(f"Adding: {item}")
            self.local_data.add(item)

        for item in operations["remove"]:
            print(f"Removing: {item}")
            self.local_data.discard(item)

        print(f"Sync complete. {operations['total_operations']} operations performed.")
        return operations

# Example usage
syncer = DataSynchronizer()

# Initial state
syncer.update_local([1, 2, 3, 4, 5])
syncer.update_remote([3, 4, 5, 6, 7, 8])

print("Before sync:")
print(f"Local: {sorted(syncer.local_data)}")
print(f"Remote: {sorted(syncer.remote_data)}")

# Calculate and perform sync
operations = syncer.sync_local_to_remote()

print("\nAfter sync:")
print(f"Local: {sorted(syncer.local_data)}")
print(f"Remote: {sorted(syncer.remote_data)}")
print(f"Are they equal? {syncer.local_data == syncer.remote_data}")
```

---

## Summary and Key Takeaways

### When to Use Sets
1. **Removing duplicates** from collections
2. **Fast membership testing** (O(1) average case)
3. **Set theory operations** (union, intersection, difference)
4. **Tracking unique items** in algorithms
5. **Permission and access control** systems
6. **Data validation and filtering**

### Performance Benefits
- **Membership testing**: O(1) vs O(n) for lists
- **Set operations**: More efficient than manual loops
- **Memory efficiency**: No duplicates stored

### Key Differences from Other Collections
- **Unordered**: No indexing or guaranteed order
- **Unique elements**: Automatic duplicate removal
- **Hashable elements only**: Immutable types required
- **Mutable**: Can add/remove elements

### Best Practices Summary
1. Use set operations instead of manual loops
2. Convert to set for fast membership testing
3. Use frozenset for immutable sets
4. Be careful with mutable elements
5. Don't modify sets during iteration
6. Consider sets for caching and state tracking

Sets are a powerful tool for any Python programmer working with collections where uniqueness and fast lookups are important. Master these patterns and you'll write more efficient, cleaner code!