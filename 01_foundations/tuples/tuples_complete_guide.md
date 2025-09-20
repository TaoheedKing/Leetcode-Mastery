# Python Tuples: Complete Mastery Guide

## Table of Contents
1. [Introduction to Tuples](#introduction-to-tuples)
2. [Tuple Fundamentals](#tuple-fundamentals)
3. [Internal Structure and Memory](#internal-structure-and-memory)
4. [Complete Method Reference](#complete-method-reference)
5. [Tuple Operations Deep Dive](#tuple-operations-deep-dive)
6. [Essential Patterns and Algorithms](#essential-patterns-and-algorithms)
7. [Performance Analysis](#performance-analysis)
8. [Real-World Applications](#real-world-applications)
9. [Common Pitfalls and Best Practices](#common-pitfalls-and-best-practices)
10. [Advanced Tuple Techniques](#advanced-tuple-techniques)

---

## Introduction to Tuples

### What is a Tuple?

A **tuple** is an ordered collection of items that cannot be changed (immutable). Think of it as a list that's frozen in place - you can read from it, but you can't modify it after creation.

**Real-world analogy**: A tuple is like coordinates on a map (latitude, longitude). Once you define a location, those coordinates don't change. You can read them, but the location itself is fixed.

### Key Characteristics
- **Immutable**: Cannot be changed after creation
- **Ordered**: Items have a defined sequence and index
- **Allow duplicates**: Same value can appear multiple times
- **Heterogeneous**: Can contain different data types
- **Hashable**: Can be used as dictionary keys or set elements

### Why Use Tuples?
```python
# Tuples ensure data integrity
def get_coordinates():
    return (40.7128, -74.0060)  # NYC coordinates - immutable!

# Lists might be accidentally modified
def get_coordinates_list():
    return [40.7128, -74.0060]  # Mutable - could be changed!

# Usage
coordinates = get_coordinates()
# coordinates[0] = 50  # This would cause an error - good!

coordinates_list = get_coordinates_list()
coordinates_list[0] = 50  # This works but might not be intended!
```

---

## Tuple Fundamentals

### Creating Tuples

#### Method 1: Parentheses (Recommended)
```python
# Basic tuple creation
colors = ("red", "green", "blue")
numbers = (1, 2, 3, 4, 5)
mixed = (1, "hello", 3.14, True)

# Empty tuple
empty_tuple = ()
print(f"Empty tuple: {empty_tuple}, length: {len(empty_tuple)}")

# Single element tuple - IMPORTANT: Comma is required!
single_element = (42,)  # Note the comma!
not_a_tuple = (42)      # This is just an integer in parentheses!

print(f"Single element tuple: {single_element}, type: {type(single_element)}")
print(f"Not a tuple: {not_a_tuple}, type: {type(not_a_tuple)}")
```

#### Method 2: Without Parentheses (Tuple Packing)
```python
# Parentheses are optional in many cases
coordinates = 40.7128, -74.0060  # This creates a tuple!
rgb = 255, 128, 0                # RGB color values
person = "Alice", 30, "Engineer" # Name, age, profession

print(f"Coordinates: {coordinates}")
print(f"RGB: {rgb}")
print(f"Person: {person}")

# Single element without parentheses
single = 42,  # Comma makes it a tuple
print(f"Single: {single}, type: {type(single)}")
```

#### Method 3: tuple() Constructor
```python
# From a list
list_data = [1, 2, 3, 4]
tuple_from_list = tuple(list_data)
print(f"From list: {tuple_from_list}")

# From a string
string_data = "hello"
tuple_from_string = tuple(string_data)
print(f"From string: {tuple_from_string}")  # ('h', 'e', 'l', 'l', 'o')

# From a range
tuple_from_range = tuple(range(5))
print(f"From range: {tuple_from_range}")  # (0, 1, 2, 3, 4)

# From any iterable
tuple_from_generator = tuple(x**2 for x in range(5))
print(f"From generator: {tuple_from_generator}")  # (0, 1, 4, 9, 16)
```

### Accessing Tuple Elements

#### Basic Indexing
```python
fruits = ("apple", "banana", "orange", "grape", "kiwi")
#          0       1         2        3       4      (positive indices)
#         -5      -4        -3       -2      -1      (negative indices)

# Accessing elements
print(f"First fruit: {fruits[0]}")      # apple
print(f"Last fruit: {fruits[-1]}")      # kiwi
print(f"Third fruit: {fruits[2]}")      # orange

# Index out of bounds raises IndexError
try:
    print(fruits[10])
except IndexError as e:
    print(f"Error: {e}")
```

#### Tuple Slicing
```python
numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)

# Basic slicing: tuple[start:end:step]
print(f"First 5: {numbers[:5]}")        # (0, 1, 2, 3, 4)
print(f"Last 5: {numbers[-5:]}")        # (5, 6, 7, 8, 9)
print(f"Middle: {numbers[3:7]}")        # (3, 4, 5, 6)
print(f"Every 2nd: {numbers[::2]}")     # (0, 2, 4, 6, 8)
print(f"Reverse: {numbers[::-1]}")      # (9, 8, 7, 6, 5, 4, 3, 2, 1, 0)

# Advanced slicing
print(f"Every 3rd from index 1: {numbers[1::3]}")  # (1, 4, 7)
print(f"Reverse every 2nd: {numbers[::-2]}")       # (9, 7, 5, 3, 1)
```

### Tuple Unpacking and Packing

#### Basic Unpacking
```python
# Tuple packing
point = (3, 4)
person = ("Alice", 25, "Engineer")

# Tuple unpacking
x, y = point
name, age, job = person

print(f"Point: x={x}, y={y}")
print(f"Person: {name} is {age} years old and works as {job}")

# Swapping variables using tuples
a = 10
b = 20
print(f"Before swap: a={a}, b={b}")

a, b = b, a  # Elegant swapping!
print(f"After swap: a={a}, b={b}")
```

#### Advanced Unpacking with *
```python
# Using * to collect multiple elements
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# Unpack first, last, and middle
first, *middle, last = numbers
print(f"First: {first}")
print(f"Middle: {middle}")  # This becomes a list!
print(f"Last: {last}")

# Unpack first two and rest
first, second, *rest = numbers
print(f"First two: {first}, {second}")
print(f"Rest: {rest}")

# Unpack with specific positions
first, *middle, second_last, last = numbers
print(f"First: {first}")
print(f"Middle: {middle}")
print(f"Second last: {second_last}")
print(f"Last: {last}")

# Ignoring values with _
coordinates_3d = (10, 20, 30)
x, y, _ = coordinates_3d  # Ignore z coordinate
print(f"2D coordinates: x={x}, y={y}")
```

---

## Internal Structure and Memory

### How Tuples Work Internally

Tuples are implemented as arrays with additional optimizations for immutability:

```
Tuple (1, 2, 3, 4) internal representation:
┌──────────────────────────────────────────────┐
│ PyTupleObject                                │
├─────────────┬────────────────────────────────┤
│ ob_refcnt   │ Reference count                │
├─────────────┼────────────────────────────────┤
│ ob_type     │ Pointer to tuple type          │
├─────────────┼────────────────────────────────┤
│ ob_size     │ 4 (number of elements)         │
├─────────────┼────────────────────────────────┤
│ ob_item[0]  │ Pointer to integer object 1    │
├─────────────┼────────────────────────────────┤
│ ob_item[1]  │ Pointer to integer object 2    │
├─────────────┼────────────────────────────────┤
│ ob_item[2]  │ Pointer to integer object 3    │
├─────────────┼────────────────────────────────┤
│ ob_item[3]  │ Pointer to integer object 4    │
└─────────────┴────────────────────────────────┘
```

### Memory Efficiency

```python
import sys

# Compare memory usage
empty_tuple = ()
small_tuple = (1, 2, 3)
large_tuple = tuple(range(1000))

# Compare with lists
empty_list = []
small_list = [1, 2, 3]
large_list = list(range(1000))

print("Memory usage comparison:")
print(f"Empty tuple: {sys.getsizeof(empty_tuple)} bytes")
print(f"Empty list:  {sys.getsizeof(empty_list)} bytes")
print()
print(f"Small tuple (3 items): {sys.getsizeof(small_tuple)} bytes")
print(f"Small list (3 items):  {sys.getsizeof(small_list)} bytes")
print()
print(f"Large tuple (1000 items): {sys.getsizeof(large_tuple)} bytes")
print(f"Large list (1000 items):  {sys.getsizeof(large_list)} bytes")

# Tuples are generally more memory efficient
```

### Tuple Caching and Optimization

```python
# Python caches small tuples for efficiency
tuple1 = (1, 2)
tuple2 = (1, 2)
print(f"Small tuples are same object: {tuple1 is tuple2}")  # Often True

# Empty tuples are always the same object
empty1 = ()
empty2 = tuple()
print(f"Empty tuples are same object: {empty1 is empty2}")  # Always True

# Large tuples are not cached
large1 = tuple(range(100))
large2 = tuple(range(100))
print(f"Large tuples are same object: {large1 is large2}")  # Always False

# Demonstrate singleton empty tuple
print(f"Empty tuple ID: {id(empty1)}")
print(f"Another empty tuple ID: {id(())}")  # Same ID
```

---

## Complete Method Reference

### Basic Methods

Tuples have fewer methods than lists because they're immutable:

```python
numbers = (1, 2, 3, 2, 4, 2, 5)
fruits = ("apple", "banana", "apple", "orange")

# count() - Count occurrences of a value
print(f"Count of 2 in numbers: {numbers.count(2)}")  # 3
print(f"Count of 'apple' in fruits: {fruits.count('apple')}")  # 2
print(f"Count of 'grape' in fruits: {fruits.count('grape')}")  # 0

# index() - Find first occurrence index
print(f"First index of 2: {numbers.index(2)}")  # 1
print(f"First index of 'apple': {fruits.index('apple')}")  # 0

# index() with start and end parameters
print(f"Index of 2 after position 2: {numbers.index(2, 2)}")  # 3
print(f"Index of 2 between positions 4-6: {numbers.index(2, 4, 7)}")  # 5

# index() raises ValueError if not found
try:
    print(numbers.index(10))
except ValueError as e:
    print(f"Error: {e}")
```

### Length and Membership

```python
data = (10, 20, 30, 40, 50)

# len() - Get tuple length
print(f"Length: {len(data)}")  # 5

# in / not in - Membership testing
print(f"20 in tuple: {20 in data}")          # True
print(f"25 in tuple: {25 in data}")          # False
print(f"60 not in tuple: {60 not in data}")  # True

# Testing with different types
mixed = (1, "hello", 3.14, [1, 2, 3])
print(f"'hello' in mixed: {'hello' in mixed}")  # True
print(f"[1, 2, 3] in mixed: {[1, 2, 3] in mixed}")  # True
```

### Built-in Functions with Tuples

```python
numbers = (5, 2, 8, 1, 9, 3)

# Mathematical functions
print(f"Sum: {sum(numbers)}")          # 28
print(f"Min: {min(numbers)}")          # 1
print(f"Max: {max(numbers)}")          # 9
print(f"Sorted: {sorted(numbers)}")    # [1, 2, 3, 5, 8, 9] - returns list!

# Other useful functions
print(f"Any: {any(numbers)}")          # True (all elements are truthy)
print(f"All: {all(numbers)}")          # True (all elements are truthy)

# With boolean values
booleans = (True, False, True)
print(f"Any boolean: {any(booleans)}")  # True
print(f"All boolean: {all(booleans)}")  # False

# enumerate() and zip()
colors = ("red", "green", "blue")
for i, color in enumerate(colors):
    print(f"Index {i}: {color}")

# zip() with tuples
sizes = ("small", "medium", "large")
prices = (10, 15, 20)
for color, size, price in zip(colors, sizes, prices):
    print(f"{size} {color} shirt: ${price}")
```

---

## Essential Patterns and Algorithms

### Pattern 1: Coordinate and Point Operations

```python
class Point:
    """Represent a 2D point using tuples."""

    def __init__(self, x, y):
        self.coordinates = (x, y)  # Store as tuple for immutability

    @property
    def x(self):
        return self.coordinates[0]

    @property
    def y(self):
        return self.coordinates[1]

    def distance_to(self, other):
        """Calculate distance to another point."""
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

    def midpoint_with(self, other):
        """Find midpoint with another point."""
        mid_x = (self.x + other.x) / 2
        mid_y = (self.y + other.y) / 2
        return Point(mid_x, mid_y)

    def __repr__(self):
        return f"Point{self.coordinates}"

def find_closest_pair(points):
    """Find the closest pair of points."""
    min_distance = float('inf')
    closest_pair = None

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            distance = points[i].distance_to(points[j])
            if distance < min_distance:
                min_distance = distance
                closest_pair = (points[i], points[j])

    return closest_pair, min_distance

# Example usage
points = [
    Point(0, 0), Point(1, 1), Point(2, 2),
    Point(5, 5), Point(1, 0), Point(0, 1)
]

closest, distance = find_closest_pair(points)
print(f"Closest pair: {closest[0]} and {closest[1]}")
print(f"Distance: {distance:.2f}")

# Calculate area of triangle using three points
def triangle_area(p1, p2, p3):
    """Calculate area using the cross product formula."""
    # Area = 0.5 * |x1(y2-y3) + x2(y3-y1) + x3(y1-y2)|
    area = abs(p1.x*(p2.y - p3.y) + p2.x*(p3.y - p1.y) + p3.x*(p1.y - p2.y)) / 2
    return area

triangle_points = [Point(0, 0), Point(4, 0), Point(2, 3)]
area = triangle_area(*triangle_points)
print(f"Triangle area: {area}")
```

### Pattern 2: Multiple Return Values

```python
def analyze_numbers(numbers):
    """Analyze a list of numbers and return multiple statistics."""
    if not numbers:
        return None, None, None, None, None

    total = sum(numbers)
    count = len(numbers)
    average = total / count
    minimum = min(numbers)
    maximum = max(numbers)

    # Return multiple values as a tuple
    return total, count, average, minimum, maximum

def parse_name(full_name):
    """Parse a full name into components."""
    parts = full_name.strip().split()

    if len(parts) == 1:
        return parts[0], "", ""  # first, middle, last
    elif len(parts) == 2:
        return parts[0], "", parts[1]
    elif len(parts) >= 3:
        return parts[0], " ".join(parts[1:-1]), parts[-1]
    else:
        return "", "", ""

def get_file_info(file_path):
    """Get file information."""
    import os
    from datetime import datetime

    if not os.path.exists(file_path):
        return None, None, None, None

    stat = os.stat(file_path)
    size = stat.st_size
    modified = datetime.fromtimestamp(stat.st_mtime)
    is_directory = os.path.isdir(file_path)
    extension = os.path.splitext(file_path)[1]

    return size, modified, is_directory, extension

# Example usage
test_numbers = [1, 5, 3, 9, 2, 7, 4, 8, 6]
total, count, avg, min_val, max_val = analyze_numbers(test_numbers)
print(f"Numbers analysis:")
print(f"  Total: {total}, Count: {count}, Average: {avg:.2f}")
print(f"  Range: {min_val} to {max_val}")

# Parse names
names = ["John Doe", "Mary Jane Smith", "Prince", "Jean-Luc Picard"]
for name in names:
    first, middle, last = parse_name(name)
    print(f"'{name}' -> First: '{first}', Middle: '{middle}', Last: '{last}'")
```

### Pattern 3: Configuration and Settings

```python
# Using named tuples for better readability
from collections import namedtuple

# Define configuration structures
DatabaseConfig = namedtuple('DatabaseConfig', ['host', 'port', 'username', 'password', 'database'])
ServerConfig = namedtuple('ServerConfig', ['host', 'port', 'debug', 'workers'])
CacheConfig = namedtuple('CacheConfig', ['enabled', 'ttl', 'max_size'])

class ConfigManager:
    """Manage application configuration using tuples."""

    def __init__(self):
        self.configs = {}

    def add_config(self, name, config_tuple):
        """Add a configuration."""
        self.configs[name] = config_tuple

    def get_config(self, name):
        """Get a configuration."""
        return self.configs.get(name)

    def load_from_dict(self, config_dict):
        """Load configurations from dictionary."""
        if 'database' in config_dict:
            db_config = DatabaseConfig(**config_dict['database'])
            self.add_config('database', db_config)

        if 'server' in config_dict:
            server_config = ServerConfig(**config_dict['server'])
            self.add_config('server', server_config)

        if 'cache' in config_dict:
            cache_config = CacheConfig(**config_dict['cache'])
            self.add_config('cache', cache_config)

    def to_dict(self):
        """Convert all configurations to dictionary."""
        return {name: config._asdict() for name, config in self.configs.items()}

# Example usage
config_data = {
    'database': {
        'host': 'localhost',
        'port': 5432,
        'username': 'admin',
        'password': 'secret',
        'database': 'myapp'
    },
    'server': {
        'host': '0.0.0.0',
        'port': 8000,
        'debug': True,
        'workers': 4
    },
    'cache': {
        'enabled': True,
        'ttl': 3600,
        'max_size': 1000
    }
}

manager = ConfigManager()
manager.load_from_dict(config_data)

# Access configurations
db_config = manager.get_config('database')
print(f"Database: {db_config.host}:{db_config.port}/{db_config.database}")

server_config = manager.get_config('server')
print(f"Server running on {server_config.host}:{server_config.port}")
print(f"Debug mode: {server_config.debug}")

# Demonstrate immutability benefit
try:
    db_config.host = 'newhost'  # This would fail!
except AttributeError as e:
    print(f"Configuration is immutable: {e}")
```

### Pattern 4: Data Validation and Processing

```python
def validate_record(record):
    """Validate a record tuple and return status."""
    # Expected format: (id, name, age, email, salary)

    if len(record) != 5:
        return False, f"Expected 5 fields, got {len(record)}"

    record_id, name, age, email, salary = record

    # Validate ID
    if not isinstance(record_id, int) or record_id <= 0:
        return False, "ID must be a positive integer"

    # Validate name
    if not isinstance(name, str) or not name.strip():
        return False, "Name must be a non-empty string"

    # Validate age
    if not isinstance(age, int) or not 18 <= age <= 100:
        return False, "Age must be between 18 and 100"

    # Validate email
    if not isinstance(email, str) or '@' not in email:
        return False, "Email must contain @"

    # Validate salary
    if not isinstance(salary, (int, float)) or salary < 0:
        return False, "Salary must be non-negative number"

    return True, "Valid record"

def process_records(records):
    """Process a list of record tuples."""
    valid_records = []
    invalid_records = []

    for i, record in enumerate(records):
        is_valid, message = validate_record(record)

        if is_valid:
            valid_records.append(record)
        else:
            invalid_records.append((i, record, message))

    return valid_records, invalid_records

def calculate_statistics(records):
    """Calculate statistics from valid records."""
    if not records:
        return None

    ages = [record[2] for record in records]
    salaries = [record[4] for record in records]

    return {
        'total_records': len(records),
        'average_age': sum(ages) / len(ages),
        'average_salary': sum(salaries) / len(salaries),
        'age_range': (min(ages), max(ages)),
        'salary_range': (min(salaries), max(salaries))
    }

# Example usage
test_records = [
    (1, "Alice Johnson", 28, "alice@email.com", 75000),
    (2, "Bob Smith", 35, "bob@email.com", 85000),
    (3, "", 25, "invalid@email.com", 60000),  # Invalid: empty name
    (4, "Carol Davis", 150, "carol@email.com", 70000),  # Invalid: age too high
    (5, "David Wilson", 30, "david@email.com", 90000),
    (-1, "Eve Brown", 27, "eve@email.com", 65000),  # Invalid: negative ID
]

valid, invalid = process_records(test_records)

print(f"Valid records: {len(valid)}")
for record in valid:
    print(f"  {record}")

print(f"\nInvalid records: {len(invalid)}")
for index, record, error in invalid:
    print(f"  Record {index}: {error}")

# Calculate statistics
stats = calculate_statistics(valid)
if stats:
    print(f"\nStatistics:")
    for key, value in stats.items():
        if isinstance(value, tuple):
            print(f"  {key}: {value[0]} to {value[1]}")
        elif isinstance(value, float):
            print(f"  {key}: {value:.2f}")
        else:
            print(f"  {key}: {value}")
```

---

## Performance Analysis

### Time Complexity

| Operation | Time Complexity | Notes |
|-----------|----------------|-------|
| `len(t)` | O(1) | Length stored in tuple object |
| `t[i]` | O(1) | Direct array access |
| `t[i:j]` | O(j-i) | Creates new tuple with slice |
| `item in t` | O(n) | Linear search |
| `t.count(item)` | O(n) | Must check every element |
| `t.index(item)` | O(n) | Linear search |
| `tuple(iterable)` | O(n) | Must process each element |

### Space Complexity

```python
import sys

def analyze_tuple_memory():
    """Analyze memory usage patterns of tuples."""

    # Compare tuple vs list memory usage
    sizes = [0, 1, 10, 100, 1000]

    print("Memory usage comparison (Tuple vs List):")
    print("Size\tTuple\tList\tDifference")
    print("-" * 40)

    for size in sizes:
        if size == 0:
            t = ()
            l = []
        else:
            t = tuple(range(size))
            l = list(range(size))

        tuple_size = sys.getsizeof(t)
        list_size = sys.getsizeof(l)
        difference = list_size - tuple_size

        print(f"{size}\t{tuple_size}\t{list_size}\t{difference}")

analyze_tuple_memory()

# Performance comparison: tuple vs list access
def benchmark_access():
    """Compare access time for tuples vs lists."""
    import time

    size = 100000
    t = tuple(range(size))
    l = list(range(size))

    # Benchmark tuple access
    start = time.time()
    for _ in range(10000):
        _ = t[size // 2]
    tuple_time = time.time() - start

    # Benchmark list access
    start = time.time()
    for _ in range(10000):
        _ = l[size // 2]
    list_time = time.time() - start

    print(f"\nAccess time comparison (10,000 accesses):")
    print(f"Tuple: {tuple_time:.6f} seconds")
    print(f"List:  {list_time:.6f} seconds")
    print(f"Difference: {abs(tuple_time - list_time):.6f} seconds")

benchmark_access()
```

---

## Real-World Applications

### Application 1: Database Records and Results

```python
from collections import namedtuple
import sqlite3

# Define record structures
User = namedtuple('User', ['id', 'username', 'email', 'created_at'])
Order = namedtuple('Order', ['id', 'user_id', 'product', 'quantity', 'total'])

class DatabaseManager:
    """Manage database operations using tuples for records."""

    def __init__(self, db_path=':memory:'):
        self.conn = sqlite3.connect(db_path)
        self.setup_tables()

    def setup_tables(self):
        """Create example tables."""
        self.conn.execute('''
            CREATE TABLE users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                email TEXT,
                created_at TEXT
            )
        ''')

        self.conn.execute('''
            CREATE TABLE orders (
                id INTEGER PRIMARY KEY,
                user_id INTEGER,
                product TEXT,
                quantity INTEGER,
                total REAL
            )
        ''')

        # Insert sample data
        users = [
            (1, 'alice', 'alice@example.com', '2023-01-15'),
            (2, 'bob', 'bob@example.com', '2023-02-20'),
            (3, 'carol', 'carol@example.com', '2023-03-10')
        ]

        orders = [
            (1, 1, 'Laptop', 1, 999.99),
            (2, 1, 'Mouse', 2, 49.98),
            (3, 2, 'Keyboard', 1, 79.99),
            (4, 3, 'Monitor', 1, 299.99),
            (5, 2, 'Laptop', 1, 999.99)
        ]

        self.conn.executemany('INSERT INTO users VALUES (?, ?, ?, ?)', users)
        self.conn.executemany('INSERT INTO orders VALUES (?, ?, ?, ?, ?)', orders)
        self.conn.commit()

    def get_all_users(self):
        """Get all users as User namedtuples."""
        cursor = self.conn.execute('SELECT * FROM users')
        return [User(*row) for row in cursor.fetchall()]

    def get_user_orders(self, user_id):
        """Get orders for a specific user."""
        cursor = self.conn.execute('SELECT * FROM orders WHERE user_id = ?', (user_id,))
        return [Order(*row) for row in cursor.fetchall()]

    def get_order_summary(self):
        """Get order summary with user information."""
        query = '''
            SELECT u.username, u.email, o.product, o.quantity, o.total
            FROM users u JOIN orders o ON u.id = o.user_id
            ORDER BY o.total DESC
        '''
        cursor = self.conn.execute(query)

        # Return as tuples with descriptive names
        OrderSummary = namedtuple('OrderSummary', ['username', 'email', 'product', 'quantity', 'total'])
        return [OrderSummary(*row) for row in cursor.fetchall()]

    def get_user_statistics(self):
        """Calculate statistics for each user."""
        query = '''
            SELECT u.username, COUNT(o.id) as order_count, SUM(o.total) as total_spent
            FROM users u LEFT JOIN orders o ON u.id = o.user_id
            GROUP BY u.id, u.username
        '''
        cursor = self.conn.execute(query)

        UserStats = namedtuple('UserStats', ['username', 'order_count', 'total_spent'])
        return [UserStats(*row) for row in cursor.fetchall()]

# Example usage
db = DatabaseManager()

print("All Users:")
users = db.get_all_users()
for user in users:
    print(f"  {user.username} ({user.email}) - joined {user.created_at}")

print("\nOrder Summary:")
orders = db.get_order_summary()
for order in orders:
    print(f"  {order.username}: {order.product} x{order.quantity} = ${order.total}")

print("\nUser Statistics:")
stats = db.get_user_statistics()
for stat in stats:
    total = stat.total_spent or 0  # Handle None values
    print(f"  {stat.username}: {stat.order_count} orders, ${total:.2f} total")
```

### Application 2: Immutable Configuration Systems

```python
from collections import namedtuple
from typing import Union
import json

# Define configuration schemas
AppConfig = namedtuple('AppConfig', ['name', 'version', 'debug', 'secret_key'])
DatabaseConfig = namedtuple('DatabaseConfig', ['host', 'port', 'name', 'user', 'password'])
EmailConfig = namedtuple('EmailConfig', ['smtp_host', 'smtp_port', 'username', 'password', 'use_tls'])

class ImmutableConfigManager:
    """Manage immutable application configuration."""

    def __init__(self):
        self._configs = {}
        self._default_configs = {
            'app': AppConfig('MyApp', '1.0.0', False, 'default-secret'),
            'database': DatabaseConfig('localhost', 5432, 'myapp', 'user', ''),
            'email': EmailConfig('localhost', 587, '', '', True)
        }

    def load_from_file(self, config_file):
        """Load configuration from JSON file."""
        try:
            with open(config_file, 'r') as f:
                config_data = json.load(f)

            self._load_from_dict(config_data)
            return True, "Configuration loaded successfully"

        except FileNotFoundError:
            return False, f"Configuration file not found: {config_file}"
        except json.JSONDecodeError as e:
            return False, f"Invalid JSON in configuration file: {e}"
        except Exception as e:
            return False, f"Error loading configuration: {e}"

    def _load_from_dict(self, config_dict):
        """Load configuration from dictionary."""
        # Load app config
        if 'app' in config_dict:
            app_data = config_dict['app']
            self._configs['app'] = AppConfig(
                app_data.get('name', self._default_configs['app'].name),
                app_data.get('version', self._default_configs['app'].version),
                app_data.get('debug', self._default_configs['app'].debug),
                app_data.get('secret_key', self._default_configs['app'].secret_key)
            )

        # Load database config
        if 'database' in config_dict:
            db_data = config_dict['database']
            self._configs['database'] = DatabaseConfig(
                db_data.get('host', self._default_configs['database'].host),
                db_data.get('port', self._default_configs['database'].port),
                db_data.get('name', self._default_configs['database'].name),
                db_data.get('user', self._default_configs['database'].user),
                db_data.get('password', self._default_configs['database'].password)
            )

        # Load email config
        if 'email' in config_dict:
            email_data = config_dict['email']
            self._configs['email'] = EmailConfig(
                email_data.get('smtp_host', self._default_configs['email'].smtp_host),
                email_data.get('smtp_port', self._default_configs['email'].smtp_port),
                email_data.get('username', self._default_configs['email'].username),
                email_data.get('password', self._default_configs['email'].password),
                email_data.get('use_tls', self._default_configs['email'].use_tls)
            )

    def get_config(self, config_type: str):
        """Get configuration by type."""
        return self._configs.get(config_type, self._default_configs.get(config_type))

    def get_database_url(self):
        """Generate database URL from configuration."""
        db_config = self.get_config('database')
        if db_config.password:
            return f"postgresql://{db_config.user}:{db_config.password}@{db_config.host}:{db_config.port}/{db_config.name}"
        else:
            return f"postgresql://{db_config.user}@{db_config.host}:{db_config.port}/{db_config.name}"

    def validate_configuration(self):
        """Validate all configurations."""
        errors = []

        # Validate app config
        app_config = self.get_config('app')
        if not app_config.name:
            errors.append("App name cannot be empty")
        if not app_config.secret_key or app_config.secret_key == 'default-secret':
            errors.append("Secret key must be set and not default")

        # Validate database config
        db_config = self.get_config('database')
        if not 1 <= db_config.port <= 65535:
            errors.append(f"Database port must be between 1-65535, got {db_config.port}")
        if not db_config.name:
            errors.append("Database name cannot be empty")

        # Validate email config
        email_config = self.get_config('email')
        if not 1 <= email_config.smtp_port <= 65535:
            errors.append(f"SMTP port must be between 1-65535, got {email_config.smtp_port}")

        return len(errors) == 0, errors

    def export_config(self):
        """Export current configuration to dictionary."""
        result = {}
        for config_type, config in self._configs.items():
            result[config_type] = config._asdict()
        return result

# Example usage
config_manager = ImmutableConfigManager()

# Sample configuration
sample_config = {
    "app": {
        "name": "Production App",
        "version": "2.1.0",
        "debug": False,
        "secret_key": "super-secret-production-key"
    },
    "database": {
        "host": "db.example.com",
        "port": 5432,
        "name": "production_db",
        "user": "app_user",
        "password": "secure_password"
    },
    "email": {
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587,
        "username": "app@example.com",
        "password": "email_password",
        "use_tls": True
    }
}

# Load configuration
config_manager._load_from_dict(sample_config)

# Access configurations
app_config = config_manager.get_config('app')
print(f"App: {app_config.name} v{app_config.version}")
print(f"Debug mode: {app_config.debug}")

db_url = config_manager.get_database_url()
print(f"Database URL: {db_url}")

# Validate configuration
is_valid, errors = config_manager.validate_configuration()
print(f"Configuration valid: {is_valid}")
if errors:
    for error in errors:
        print(f"  Error: {error}")

# Demonstrate immutability
try:
    app_config.debug = True  # This will fail!
except AttributeError as e:
    print(f"Configuration is immutable: {e}")
```

### Application 3: Scientific Computing with Coordinates

```python
import math
from collections import namedtuple

# Define coordinate types
Point2D = namedtuple('Point2D', ['x', 'y'])
Point3D = namedtuple('Point3D', ['x', 'y', 'z'])
Vector2D = namedtuple('Vector2D', ['x', 'y'])
Vector3D = namedtuple('Vector3D', ['x', 'y', 'z'])

class GeometryCalculator:
    """Perform geometric calculations using tuples."""

    @staticmethod
    def distance_2d(p1: Point2D, p2: Point2D) -> float:
        """Calculate Euclidean distance between two 2D points."""
        return math.sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2)

    @staticmethod
    def distance_3d(p1: Point3D, p2: Point3D) -> float:
        """Calculate Euclidean distance between two 3D points."""
        return math.sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2 + (p2.z - p1.z)**2)

    @staticmethod
    def midpoint_2d(p1: Point2D, p2: Point2D) -> Point2D:
        """Find midpoint between two 2D points."""
        return Point2D((p1.x + p2.x) / 2, (p1.y + p2.y) / 2)

    @staticmethod
    def centroid(points):
        """Calculate centroid of multiple points."""
        if not points:
            return None

        if isinstance(points[0], Point2D):
            sum_x = sum(p.x for p in points)
            sum_y = sum(p.y for p in points)
            return Point2D(sum_x / len(points), sum_y / len(points))

        elif isinstance(points[0], Point3D):
            sum_x = sum(p.x for p in points)
            sum_y = sum(p.y for p in points)
            sum_z = sum(p.z for p in points)
            return Point3D(sum_x / len(points), sum_y / len(points), sum_z / len(points))

    @staticmethod
    def vector_add(v1, v2):
        """Add two vectors."""
        if isinstance(v1, Vector2D) and isinstance(v2, Vector2D):
            return Vector2D(v1.x + v2.x, v1.y + v2.y)
        elif isinstance(v1, Vector3D) and isinstance(v2, Vector3D):
            return Vector3D(v1.x + v2.x, v1.y + v2.y, v1.z + v2.z)
        else:
            raise ValueError("Vectors must be the same dimension")

    @staticmethod
    def vector_magnitude(v):
        """Calculate vector magnitude."""
        if isinstance(v, Vector2D):
            return math.sqrt(v.x**2 + v.y**2)
        elif isinstance(v, Vector3D):
            return math.sqrt(v.x**2 + v.y**2 + v.z**2)

    @staticmethod
    def dot_product(v1, v2):
        """Calculate dot product of two vectors."""
        if isinstance(v1, Vector2D) and isinstance(v2, Vector2D):
            return v1.x * v2.x + v1.y * v2.y
        elif isinstance(v1, Vector3D) and isinstance(v2, Vector3D):
            return v1.x * v2.x + v1.y * v2.y + v1.z * v2.z
        else:
            raise ValueError("Vectors must be the same dimension")

    @staticmethod
    def cross_product(v1: Vector3D, v2: Vector3D) -> Vector3D:
        """Calculate cross product of two 3D vectors."""
        return Vector3D(
            v1.y * v2.z - v1.z * v2.y,
            v1.z * v2.x - v1.x * v2.z,
            v1.x * v2.y - v1.y * v2.x
        )

class Polygon:
    """Represent a polygon using tuple of points."""

    def __init__(self, vertices):
        """Initialize polygon with list of Point2D vertices."""
        if len(vertices) < 3:
            raise ValueError("Polygon must have at least 3 vertices")
        self.vertices = tuple(vertices)  # Store as immutable tuple

    def perimeter(self):
        """Calculate perimeter of polygon."""
        calc = GeometryCalculator()
        total = 0

        for i in range(len(self.vertices)):
            current = self.vertices[i]
            next_vertex = self.vertices[(i + 1) % len(self.vertices)]
            total += calc.distance_2d(current, next_vertex)

        return total

    def area(self):
        """Calculate area using shoelace formula."""
        n = len(self.vertices)
        area = 0

        for i in range(n):
            j = (i + 1) % n
            area += self.vertices[i].x * self.vertices[j].y
            area -= self.vertices[j].x * self.vertices[i].y

        return abs(area) / 2

    def centroid(self):
        """Calculate centroid of polygon."""
        return GeometryCalculator.centroid(self.vertices)

    def is_convex(self):
        """Check if polygon is convex."""
        n = len(self.vertices)
        if n < 3:
            return False

        def cross_product_sign(o, a, b):
            return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x)

        sign = None
        for i in range(n):
            o = self.vertices[i]
            a = self.vertices[(i + 1) % n]
            b = self.vertices[(i + 2) % n]

            cross = cross_product_sign(o, a, b)
            if cross != 0:
                if sign is None:
                    sign = cross > 0
                elif (cross > 0) != sign:
                    return False

        return True

# Example usage
calc = GeometryCalculator()

# 2D Points and calculations
p1 = Point2D(0, 0)
p2 = Point2D(3, 4)
p3 = Point2D(6, 0)

print("2D Geometry:")
print(f"Distance from {p1} to {p2}: {calc.distance_2d(p1, p2):.2f}")
print(f"Midpoint of {p1} and {p2}: {calc.midpoint_2d(p1, p2)}")
print(f"Centroid of triangle: {calc.centroid([p1, p2, p3])}")

# 3D Points and vectors
point_3d_1 = Point3D(1, 2, 3)
point_3d_2 = Point3D(4, 5, 6)

vector_1 = Vector3D(1, 0, 0)
vector_2 = Vector3D(0, 1, 0)

print(f"\n3D Geometry:")
print(f"3D Distance: {calc.distance_3d(point_3d_1, point_3d_2):.2f}")
print(f"Dot product: {calc.dot_product(vector_1, vector_2)}")
print(f"Cross product: {calc.cross_product(vector_1, vector_2)}")

# Polygon calculations
square = Polygon([Point2D(0, 0), Point2D(1, 0), Point2D(1, 1), Point2D(0, 1)])
print(f"\nSquare:")
print(f"Perimeter: {square.perimeter()}")
print(f"Area: {square.area()}")
print(f"Centroid: {square.centroid()}")
print(f"Is convex: {square.is_convex()}")

# Triangle
triangle = Polygon([Point2D(0, 0), Point2D(3, 0), Point2D(1.5, 2)])
print(f"\nTriangle:")
print(f"Perimeter: {triangle.perimeter():.2f}")
print(f"Area: {triangle.area():.2f}")
print(f"Centroid: {triangle.centroid()}")
```

---

## Common Pitfalls and Best Practices

### Pitfall 1: Single Element Tuple Syntax

```python
# ❌ WRONG - This is not a tuple!
not_a_tuple = (42)
print(f"Type: {type(not_a_tuple)}")  # <class 'int'>

# ✅ CORRECT - Comma makes it a tuple
single_tuple = (42,)
print(f"Type: {type(single_tuple)}")  # <class 'tuple'>

# Also correct without parentheses
another_single = 42,
print(f"Type: {type(another_single)}")  # <class 'tuple'>

# Common mistake in functions
def get_single_coordinate_wrong():
    return (42)  # Returns int, not tuple!

def get_single_coordinate_correct():
    return (42,)  # Returns tuple with one element

# Test the difference
wrong_result = get_single_coordinate_wrong()
correct_result = get_single_coordinate_correct()

print(f"Wrong: {wrong_result}, type: {type(wrong_result)}")
print(f"Correct: {correct_result}, type: {type(correct_result)}")

# This matters when unpacking
try:
    x, = wrong_result  # This will fail!
except TypeError as e:
    print(f"Unpacking error: {e}")

x, = correct_result  # This works
print(f"Unpacked value: {x}")
```

### Pitfall 2: Mutable Objects in Tuples

```python
# ❌ DANGEROUS - Tuple contains mutable objects
tuple_with_list = (1, 2, [3, 4, 5])
print(f"Original: {tuple_with_list}")

# The tuple itself is immutable, but the list inside can change!
tuple_with_list[2].append(6)
print(f"After modifying list: {tuple_with_list}")

# This can lead to unexpected behavior
def process_data(data_tuple):
    """Function that might unexpectedly modify data."""
    # Assume this function should not modify the input
    if isinstance(data_tuple[2], list):
        data_tuple[2].append("processed")  # Oops! Modified the "immutable" tuple

original_data = (1, 2, [3, 4, 5])
print(f"Before processing: {original_data}")
process_data(original_data)
print(f"After processing: {original_data}")  # Data was modified!

# ✅ CORRECT - Use immutable objects or make copies
def safe_process_data(data_tuple):
    """Safely process data without modifying original."""
    # Create a copy of mutable elements
    if isinstance(data_tuple[2], list):
        safe_list = data_tuple[2].copy()
        safe_list.append("processed")
        return (data_tuple[0], data_tuple[1], safe_list)
    return data_tuple

original_data = (1, 2, [3, 4, 5])
print(f"Before safe processing: {original_data}")
processed_data = safe_process_data(original_data)
print(f"After safe processing - original: {original_data}")
print(f"After safe processing - result: {processed_data}")

# ✅ BEST - Use immutable alternatives
immutable_data = (1, 2, (3, 4, 5))  # Use tuple instead of list
frozen_data = (1, 2, frozenset([3, 4, 5]))  # Use frozenset for unique items
```

### Pitfall 3: Performance Issues with Large Tuples

```python
import time

# ❌ INEFFICIENT - Creating large tuples repeatedly
def build_large_tuple_inefficient(n):
    """Inefficient way to build large tuples."""
    result = ()
    for i in range(n):
        result = result + (i,)  # Creates new tuple each time!
    return result

# ✅ EFFICIENT - Build list first, then convert to tuple
def build_large_tuple_efficient(n):
    """Efficient way to build large tuples."""
    result_list = []
    for i in range(n):
        result_list.append(i)
    return tuple(result_list)

# Even better - use built-in functions
def build_large_tuple_best(n):
    """Best way to build large tuples."""
    return tuple(range(n))

# Benchmark the differences
n = 1000

print("Building tuple with 1000 elements:")

# Inefficient method
start = time.time()
result1 = build_large_tuple_inefficient(n)
time1 = time.time() - start

# Efficient method
start = time.time()
result2 = build_large_tuple_efficient(n)
time2 = time.time() - start

# Best method
start = time.time()
result3 = build_large_tuple_best(n)
time3 = time.time() - start

print(f"Inefficient: {time1:.6f} seconds")
print(f"Efficient:   {time2:.6f} seconds")
print(f"Best:        {time3:.6f} seconds")
print(f"Speedup (efficient vs inefficient): {time1/time2:.1f}x")
print(f"Speedup (best vs inefficient): {time1/time3:.1f}x")

# Verify results are the same
print(f"Results equal: {result1 == result2 == result3}")
```

### Best Practice 1: Use Named Tuples for Better Readability

```python
from collections import namedtuple

# ❌ HARD TO READ - Using regular tuples for complex data
def get_employee_data():
    """Return employee data as regular tuple."""
    return ("Alice Johnson", 28, "Software Engineer", 75000, "2020-01-15")

employee = get_employee_data()
print(f"Employee: {employee[0]}, Age: {employee[1]}")  # Hard to remember indices!

# What does employee[3] represent? Salary? ID? Hard to tell!
if employee[3] > 70000:  # Magic number indexing
    print("High salary employee")

# ✅ READABLE - Using named tuples
Employee = namedtuple('Employee', ['name', 'age', 'position', 'salary', 'hire_date'])

def get_employee_data_named():
    """Return employee data as named tuple."""
    return Employee("Alice Johnson", 28, "Software Engineer", 75000, "2020-01-15")

employee = get_employee_data_named()
print(f"Employee: {employee.name}, Age: {employee.age}")  # Much clearer!

# Self-documenting code
if employee.salary > 70000:  # Clear what we're checking
    print("High salary employee")

# Additional benefits of named tuples
print(f"Employee dict: {employee._asdict()}")  # Convert to dictionary
print(f"Fields: {employee._fields}")  # Get field names

# Can still use like regular tuple when needed
name, age, position, salary, hire_date = employee
print(f"Unpacked: {name}, {age}")
```

### Best Practice 2: Use Tuples for Multiple Return Values

```python
# ✅ GOOD - Return multiple related values as tuple
def analyze_text(text):
    """Analyze text and return multiple statistics."""
    words = text.split()
    sentences = text.split('.')

    word_count = len(words)
    sentence_count = len([s for s in sentences if s.strip()])
    avg_word_length = sum(len(word) for word in words) / len(words) if words else 0

    return word_count, sentence_count, avg_word_length

# Clean unpacking
word_count, sentence_count, avg_length = analyze_text("Hello world. How are you?")
print(f"Words: {word_count}, Sentences: {sentence_count}, Avg length: {avg_length:.1f}")

# ✅ EVEN BETTER - Use named tuple for clarity
from collections import namedtuple

TextStats = namedtuple('TextStats', ['word_count', 'sentence_count', 'avg_word_length'])

def analyze_text_named(text):
    """Analyze text and return named tuple of statistics."""
    words = text.split()
    sentences = text.split('.')

    word_count = len(words)
    sentence_count = len([s for s in sentences if s.strip()])
    avg_word_length = sum(len(word) for word in words) / len(words) if words else 0

    return TextStats(word_count, sentence_count, avg_word_length)

# Self-documenting usage
stats = analyze_text_named("Hello world. How are you?")
print(f"Words: {stats.word_count}")
print(f"Sentences: {stats.sentence_count}")
print(f"Average word length: {stats.avg_word_length:.1f}")

# Can still unpack if needed
word_count, sentence_count, avg_length = stats
```

### Best Practice 3: Use Tuples as Dictionary Keys

```python
# ✅ EXCELLENT - Tuples as immutable dictionary keys
def create_coordinate_cache():
    """Create cache using coordinate tuples as keys."""
    cache = {}

    # Calculate expensive function values and cache them
    def expensive_calculation(x, y):
        # Simulate expensive computation
        return x**2 + y**2 + x*y

    # Use tuples as cache keys
    for x in range(-5, 6):
        for y in range(-5, 6):
            key = (x, y)  # Tuple as key
            cache[key] = expensive_calculation(x, y)

    return cache

# Usage
coord_cache = create_coordinate_cache()
print(f"Value at (3, 4): {coord_cache[(3, 4)]}")
print(f"Value at (-2, 1): {coord_cache[(-2, 1)]}")

# Real-world example: Memoization
def fibonacci_memo():
    """Fibonacci with memoization using tuple keys."""
    cache = {}

    def fib(n):
        if n in cache:
            return cache[n]

        if n <= 1:
            result = n
        else:
            result = fib(n-1) + fib(n-2)

        cache[n] = result
        return result

    return fib

# Multi-parameter memoization
def complex_function_memo():
    """Memoize function with multiple parameters."""
    cache = {}

    def complex_calc(a, b, c):
        key = (a, b, c)  # Tuple key for multiple params

        if key in cache:
            return cache[key]

        # Expensive calculation
        result = a**b + b**c + c**a
        cache[key] = result
        return result

    return complex_calc

# Test memoized functions
fib = fibonacci_memo()
print(f"Fibonacci(10): {fib(10)}")
print(f"Fibonacci(20): {fib(20)}")

calc = complex_function_memo()
print(f"Complex(2, 3, 4): {calc(2, 3, 4)}")
print(f"Complex(2, 3, 4): {calc(2, 3, 4)}")  # Cached result
```

---

## Advanced Tuple Techniques

### Technique 1: Tuple Subclassing

```python
class Point(tuple):
    """Custom Point class that extends tuple."""

    def __new__(cls, x, y):
        """Create new Point instance."""
        return super().__new__(cls, (x, y))

    @property
    def x(self):
        """Get x coordinate."""
        return self[0]

    @property
    def y(self):
        """Get y coordinate."""
        return self[1]

    def distance_to(self, other):
        """Calculate distance to another point."""
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

    def __add__(self, other):
        """Add two points (vector addition)."""
        if isinstance(other, Point):
            return Point(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __mul__(self, scalar):
        """Multiply point by scalar."""
        return Point(self.x * scalar, self.y * scalar)

    def __repr__(self):
        """String representation."""
        return f"Point({self.x}, {self.y})"

class ImmutableRecord(tuple):
    """Base class for immutable records."""

    def __new__(cls, **kwargs):
        """Create new record with named fields."""
        # Get expected fields from class
        fields = getattr(cls, '_fields', [])

        # Validate all required fields are provided
        missing_fields = set(fields) - set(kwargs.keys())
        if missing_fields:
            raise ValueError(f"Missing required fields: {missing_fields}")

        # Create tuple with values in field order
        values = tuple(kwargs[field] for field in fields)
        instance = super().__new__(cls, values)

        # Store field mapping
        instance._field_map = {field: i for i, field in enumerate(fields)}

        return instance

    def __getattr__(self, name):
        """Get field value by name."""
        if hasattr(self, '_field_map') and name in self._field_map:
            return self[self._field_map[name]]
        raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{name}'")

    def _asdict(self):
        """Convert to dictionary."""
        return {field: getattr(self, field) for field in self._fields}

    def _replace(self, **kwargs):
        """Create new instance with replaced values."""
        current_dict = self._asdict()
        current_dict.update(kwargs)
        return self.__class__(**current_dict)

class Employee(ImmutableRecord):
    """Employee record."""
    _fields = ['name', 'age', 'position', 'salary']

# Example usage
p1 = Point(3, 4)
p2 = Point(6, 8)

print(f"Point 1: {p1}")
print(f"Point 2: {p2}")
print(f"Distance: {p1.distance_to(p2):.2f}")
print(f"Sum: {p1 + p2}")
print(f"Scaled: {p1 * 2}")

# Point is still a tuple
print(f"Point as tuple: {tuple(p1)}")
print(f"Point supports indexing: p1[0] = {p1[0]}")

# Employee record
emp = Employee(name="Alice", age=30, position="Engineer", salary=75000)
print(f"Employee: {emp}")
print(f"Name: {emp.name}")
print(f"As dict: {emp._asdict()}")

# Create modified version
senior_emp = emp._replace(position="Senior Engineer", salary=90000)
print(f"Promoted: {senior_emp}")
```

### Technique 2: Tuple-Based State Machines

```python
from collections import namedtuple
from enum import Enum

# Define states and transitions as tuples
State = namedtuple('State', ['name', 'is_final'])
Transition = namedtuple('Transition', ['from_state', 'input_symbol', 'to_state'])

class FiniteStateMachine:
    """Finite state machine using tuples for immutable configuration."""

    def __init__(self, states, transitions, initial_state, alphabet):
        """Initialize FSM with tuple-based configuration."""
        self.states = tuple(states)
        self.transitions = tuple(transitions)
        self.initial_state = initial_state
        self.alphabet = tuple(alphabet)
        self.current_state = initial_state

        # Build transition table for efficient lookup
        self._transition_table = {}
        for transition in transitions:
            key = (transition.from_state, transition.input_symbol)
            self._transition_table[key] = transition.to_state

    def reset(self):
        """Reset to initial state."""
        self.current_state = self.initial_state

    def step(self, input_symbol):
        """Process one input symbol."""
        key = (self.current_state, input_symbol)

        if key not in self._transition_table:
            raise ValueError(f"No transition from {self.current_state} on {input_symbol}")

        self.current_state = self._transition_table[key]
        return self.current_state

    def process_string(self, input_string):
        """Process entire input string."""
        self.reset()
        path = [self.current_state]

        for symbol in input_string:
            self.step(symbol)
            path.append(self.current_state)

        return tuple(path)  # Return immutable path

    def is_accepting(self):
        """Check if current state is accepting."""
        current_state_obj = next(s for s in self.states if s.name == self.current_state)
        return current_state_obj.is_final

    def accepts(self, input_string):
        """Check if string is accepted by FSM."""
        try:
            self.process_string(input_string)
            return self.is_accepting()
        except ValueError:
            return False

# Example: Binary string FSM that accepts strings with even number of 1s
def create_even_ones_fsm():
    """Create FSM that accepts binary strings with even number of 1s."""

    # States
    even_state = State('EVEN', True)   # Even number of 1s (accepting)
    odd_state = State('ODD', False)    # Odd number of 1s (non-accepting)

    states = [even_state, odd_state]

    # Transitions
    transitions = [
        Transition('EVEN', '0', 'EVEN'),  # 0 doesn't change parity
        Transition('EVEN', '1', 'ODD'),   # 1 changes even to odd
        Transition('ODD', '0', 'ODD'),    # 0 doesn't change parity
        Transition('ODD', '1', 'EVEN'),   # 1 changes odd to even
    ]

    return FiniteStateMachine(states, transitions, 'EVEN', ['0', '1'])

# Example: Simple email validation FSM
def create_email_fsm():
    """Create simple FSM for basic email validation."""

    states = [
        State('START', False),
        State('LOCAL', False),
        State('AT', False),
        State('DOMAIN', False),
        State('DOT', False),
        State('TLD', True),
        State('ERROR', False)
    ]

    transitions = [
        # From START
        Transition('START', 'letter', 'LOCAL'),

        # From LOCAL
        Transition('LOCAL', 'letter', 'LOCAL'),
        Transition('LOCAL', 'dot', 'LOCAL'),
        Transition('LOCAL', 'at', 'AT'),

        # From AT
        Transition('AT', 'letter', 'DOMAIN'),

        # From DOMAIN
        Transition('DOMAIN', 'letter', 'DOMAIN'),
        Transition('DOMAIN', 'dot', 'DOT'),

        # From DOT
        Transition('DOT', 'letter', 'TLD'),

        # From TLD
        Transition('TLD', 'letter', 'TLD'),
    ]

    return FiniteStateMachine(states, transitions, 'START', ['letter', 'dot', 'at'])

# Test the FSMs
print("Even 1s FSM:")
even_fsm = create_even_ones_fsm()

test_strings = ["0", "1", "00", "11", "010", "101", "1010", "1111"]
for s in test_strings:
    result = even_fsm.accepts(s)
    ones_count = s.count('1')
    print(f"'{s}' -> {result} (has {ones_count} ones, even: {ones_count % 2 == 0})")

print("\nEmail FSM (simplified):")
email_fsm = create_email_fsm()

def tokenize_email(email):
    """Convert email to FSM tokens."""
    tokens = []
    for char in email:
        if char.isalpha():
            tokens.append('letter')
        elif char == '.':
            tokens.append('dot')
        elif char == '@':
            tokens.append('at')
    return tokens

test_emails = ["a@b.com", "user@domain.org", "test.user@example.co.uk"]
for email in test_emails:
    tokens = tokenize_email(email)
    path = email_fsm.process_string(tokens)
    accepts = email_fsm.is_accepting()
    print(f"'{email}' -> Path: {' -> '.join(path)}, Accepts: {accepts}")
```

### Technique 3: Immutable Data Pipelines

```python
from collections import namedtuple
from functools import reduce
import operator

# Define pipeline stages as immutable operations
Operation = namedtuple('Operation', ['name', 'function', 'params'])
PipelineResult = namedtuple('PipelineResult', ['data', 'metadata'])

class ImmutablePipeline:
    """Data processing pipeline using immutable tuples."""

    def __init__(self, operations=()):
        """Initialize pipeline with tuple of operations."""
        self.operations = tuple(operations)

    def add_operation(self, name, function, params=None):
        """Add operation to pipeline (returns new pipeline)."""
        if params is None:
            params = {}

        new_operation = Operation(name, function, params)
        new_operations = self.operations + (new_operation,)
        return ImmutablePipeline(new_operations)

    def execute(self, initial_data):
        """Execute pipeline on data."""
        current_data = initial_data
        execution_log = []

        for operation in self.operations:
            # Record operation start
            start_info = (operation.name, len(current_data) if hasattr(current_data, '__len__') else 'N/A')

            # Execute operation
            if operation.params:
                current_data = operation.function(current_data, **operation.params)
            else:
                current_data = operation.function(current_data)

            # Record operation result
            end_info = (operation.name, len(current_data) if hasattr(current_data, '__len__') else 'N/A')
            execution_log.append((start_info, end_info))

        metadata = {
            'operations_count': len(self.operations),
            'execution_log': tuple(execution_log),
            'operations': self.operations
        }

        return PipelineResult(current_data, metadata)

    def __repr__(self):
        """String representation of pipeline."""
        op_names = [op.name for op in self.operations]
        return f"Pipeline({' -> '.join(op_names)})"

# Define reusable data processing functions
def filter_numbers(data, min_value=0, max_value=float('inf')):
    """Filter numbers within range."""
    return tuple(x for x in data if min_value <= x <= max_value)

def transform_multiply(data, factor=1):
    """Multiply all numbers by factor."""
    return tuple(x * factor for x in data)

def transform_square(data):
    """Square all numbers."""
    return tuple(x**2 for x in data)

def aggregate_sum(data):
    """Sum all numbers."""
    return sum(data)

def aggregate_stats(data):
    """Calculate statistics."""
    if not data:
        return {}

    return {
        'count': len(data),
        'sum': sum(data),
        'min': min(data),
        'max': max(data),
        'average': sum(data) / len(data)
    }

def sort_data(data, reverse=False):
    """Sort data."""
    return tuple(sorted(data, reverse=reverse))

# Example: Create data processing pipelines
def create_number_processing_pipeline():
    """Create pipeline for processing numbers."""
    return (ImmutablePipeline()
            .add_operation('filter_positive', filter_numbers, {'min_value': 1})
            .add_operation('square', transform_square)
            .add_operation('filter_small', filter_numbers, {'max_value': 100})
            .add_operation('sort', sort_data)
            .add_operation('stats', aggregate_stats))

def create_data_cleaning_pipeline():
    """Create pipeline for data cleaning and transformation."""
    return (ImmutablePipeline()
            .add_operation('remove_negatives', filter_numbers, {'min_value': 0})
            .add_operation('scale', transform_multiply, {'factor': 10})
            .add_operation('cap_values', filter_numbers, {'max_value': 1000})
            .add_operation('sort_desc', sort_data, {'reverse': True}))

# Test the pipelines
print("Number Processing Pipeline:")
pipeline1 = create_number_processing_pipeline()
print(f"Pipeline: {pipeline1}")

test_data = (-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
result1 = pipeline1.execute(test_data)

print(f"Input: {test_data}")
print(f"Output: {result1.data}")
print(f"Operations executed: {result1.metadata['operations_count']}")

print("\nExecution log:")
for (start_op, start_count), (end_op, end_count) in result1.metadata['execution_log']:
    print(f"  {start_op}: {start_count} -> {end_count} items")

print("\nData Cleaning Pipeline:")
pipeline2 = create_data_cleaning_pipeline()
print(f"Pipeline: {pipeline2}")

messy_data = (-5, 0, 2, -3, 8, 15, 200, -1, 7, 50)
result2 = pipeline2.execute(messy_data)

print(f"Input: {messy_data}")
print(f"Output: {result2.data}")

# Demonstrate pipeline immutability
print("\nPipeline Immutability:")
original_pipeline = ImmutablePipeline().add_operation('square', transform_square)
extended_pipeline = original_pipeline.add_operation('sum', aggregate_sum)

print(f"Original: {original_pipeline}")
print(f"Extended: {extended_pipeline}")
print(f"Original unchanged: {original_pipeline.operations}")

# Test both pipelines
test_small = (1, 2, 3, 4, 5)
print(f"Test data: {test_small}")
print(f"Original result: {original_pipeline.execute(test_small).data}")
print(f"Extended result: {extended_pipeline.execute(test_small).data}")
```

---

## Summary and Key Takeaways

### When to Use Tuples
1. **Immutable sequences**: When you need ordered data that shouldn't change
2. **Multiple return values**: Functions returning several related values
3. **Dictionary keys**: When you need hashable keys with multiple components
4. **Configuration data**: Settings and parameters that should remain constant
5. **Coordinates and points**: Mathematical data that represents fixed positions

### Performance Benefits
- **Memory efficient**: Less overhead than lists for same data
- **Faster creation**: Optimized for immutable sequences
- **Hashable**: Can be used as dictionary keys and set elements
- **Caching**: Python caches small tuples for reuse

### Key Differences from Lists
- **Immutable**: Cannot be changed after creation
- **Hashable**: Can be dictionary keys or set elements
- **Fewer methods**: Limited methods due to immutability
- **Performance**: Faster for read-only operations

### Best Practices Summary
1. Use named tuples for better readability and self-documenting code
2. Remember the comma for single-element tuples: `(item,)`
3. Use tuples for multiple return values from functions
4. Leverage tuples as dictionary keys for multi-dimensional data
5. Prefer tuples over lists when data won't change
6. Be careful with mutable objects inside tuples
7. Use tuple unpacking for clean variable assignment

### Common Patterns
- **Coordinates**: `(x, y)`, `(latitude, longitude)`
- **RGB colors**: `(red, green, blue)`
- **Database records**: Immutable row data
- **Configuration**: Settings that shouldn't change
- **State representation**: Immutable state in algorithms

### Named Tuple Benefits
- All tuple benefits plus field names
- Self-documenting code
- `.\_asdict()` method for conversion to dictionary
- `._replace()` method for creating modified copies
- Still works as regular tuple for indexing and unpacking

Tuples are a fundamental Python data structure that provides immutability and hashability. Master these concepts and you'll write more reliable, efficient code with clear data integrity guarantees!