# Python Stacks: Complete Mastery Guide

## Table of Contents
1. [Introduction to Stacks](#introduction-to-stacks)
2. [Stack Fundamentals](#stack-fundamentals)
3. [Implementation Methods](#implementation-methods)
4. [Essential Operations](#essential-operations)
5. [Advanced Stack Applications](#advanced-stack-applications)
6. [Performance Analysis](#performance-analysis)
7. [Real-World Applications](#real-world-applications)
8. [Common Pitfalls and Best Practices](#common-pitfalls-and-best-practices)
9. [LeetCode Patterns and Problems](#leetcode-patterns-and-problems)
10. [Advanced Techniques](#advanced-techniques)

---

## Introduction to Stacks

### What is a Stack?

A **stack** is a linear data structure that follows the **Last In, First Out (LIFO)** principle. Elements are added and removed from the same end, called the "top" of the stack.

**Real-world analogy**: Think of a stack of plates in a cafeteria. You can only add a new plate on top, and you can only take the top plate. The last plate you put on is the first one you take off.

### Key Characteristics
- **LIFO (Last In, First Out)**: Most recently added element is removed first
- **Single access point**: Elements can only be added/removed from the top
- **Dynamic size**: Can grow and shrink during runtime
- **No random access**: Cannot access elements in the middle directly

### Why Use Stacks?
```python
# Real-world stack example: Browser history
browser_history = []

# Visit pages (push)
browser_history.append("google.com")
browser_history.append("stackoverflow.com")
browser_history.append("github.com")

print(f"Current page: {browser_history[-1]}")  # github.com

# Go back (pop)
last_page = browser_history.pop()
print(f"Went back from: {last_page}")
print(f"Now on: {browser_history[-1]}")  # stackoverflow.com
```

**Common Use Cases:**
- Function call management (call stack)
- Expression evaluation and parsing
- Undo operations in applications
- Browser history management
- Backtracking algorithms
- Memory management

---

## Stack Fundamentals

### Basic Stack Operations

Every stack implementation must support these fundamental operations:

1. **Push**: Add element to top
2. **Pop**: Remove and return top element
3. **Peek/Top**: View top element without removing
4. **IsEmpty**: Check if stack is empty
5. **Size**: Get number of elements

```python
# Conceptual visualization of stack operations
"""
Initial Stack:    After push(4):   After pop():     After peek():

    |   |             |   |           |   |           |   |
    |   |             | 4 |  ← top    |   |           | 3 |  ← top
    | 3 |  ← top       | 3 |           | 3 |  ← top    | 2 |
    | 2 |             | 2 |           | 2 |           | 1 |
    | 1 |             | 1 |           | 1 |           |___|
    |___|             |___|           |___|
"""
```

### Stack Properties

```python
def demonstrate_lifo_property():
    """Demonstrate LIFO property of stacks."""
    stack = []

    # Push elements in order
    elements = [1, 2, 3, 4, 5]
    print("Pushing elements:", elements)

    for element in elements:
        stack.append(element)
        print(f"Pushed {element}, stack: {stack}")

    print("\nPopping elements:")
    popped_elements = []

    while stack:
        popped = stack.pop()
        popped_elements.append(popped)
        print(f"Popped {popped}, stack: {stack}")

    print(f"\nOrder pushed: {elements}")
    print(f"Order popped: {popped_elements}")
    print(f"LIFO verified: {elements == popped_elements[::-1]}")

demonstrate_lifo_property()
```

---

## Implementation Methods

### Method 1: Using Python Lists (Most Common)

```python
class ListStack:
    """Stack implementation using Python lists."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Add item to top of stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return top item."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return top item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        """Check if stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return number of items in stack."""
        return len(self._items)

    def __str__(self):
        """String representation with top on the right."""
        return f"Stack({self._items})"

    def __repr__(self):
        return self.__str__()

# Example usage
stack = ListStack()
print(f"Empty stack: {stack}")
print(f"Is empty: {stack.is_empty()}")

# Push elements
for i in [1, 2, 3, 4, 5]:
    stack.push(i)
    print(f"Pushed {i}: {stack}")

print(f"Size: {stack.size()}")
print(f"Top element: {stack.peek()}")

# Pop elements
while not stack.is_empty():
    popped = stack.pop()
    print(f"Popped {popped}: {stack}")
```

### Method 2: Using Linked Lists

```python
class Node:
    """Node for linked list implementation."""
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListStack:
    """Stack implementation using linked lists."""

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, item):
        """Add item to top of stack."""
        new_node = Node(item)
        new_node.next = self._top
        self._top = new_node
        self._size += 1

    def pop(self):
        """Remove and return top item."""
        if self.is_empty():
            raise IndexError("pop from empty stack")

        data = self._top.data
        self._top = self._top.next
        self._size -= 1
        return data

    def peek(self):
        """Return top item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._top.data

    def is_empty(self):
        """Check if stack is empty."""
        return self._top is None

    def size(self):
        """Return number of items in stack."""
        return self._size

    def to_list(self):
        """Convert stack to list (top to bottom)."""
        result = []
        current = self._top
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self):
        """String representation."""
        items = self.to_list()
        return f"LinkedStack(top→{items})"

# Example usage
ll_stack = LinkedListStack()
for i in [1, 2, 3, 4, 5]:
    ll_stack.push(i)

print(f"Linked list stack: {ll_stack}")
print(f"Top: {ll_stack.peek()}")
print(f"Size: {ll_stack.size()}")
```

### Method 3: Using collections.deque

```python
from collections import deque

class DequeStack:
    """Stack implementation using collections.deque."""

    def __init__(self):
        self._items = deque()

    def push(self, item):
        """Add item to top of stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return top item."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return top item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        """Check if stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return number of items in stack."""
        return len(self._items)

    def __str__(self):
        return f"DequeStack({list(self._items)})"

# Performance comparison
import time

def compare_implementations():
    """Compare performance of different stack implementations."""
    implementations = [
        ("ListStack", ListStack),
        ("LinkedListStack", LinkedListStack),
        ("DequeStack", DequeStack)
    ]

    n = 10000

    for name, StackClass in implementations:
        stack = StackClass()

        # Time push operations
        start = time.time()
        for i in range(n):
            stack.push(i)
        push_time = time.time() - start

        # Time pop operations
        start = time.time()
        while not stack.is_empty():
            stack.pop()
        pop_time = time.time() - start

        print(f"{name:15} - Push: {push_time:.4f}s, Pop: {pop_time:.4f}s")

compare_implementations()
```

---

## Essential Operations

### Advanced Stack Operations

```python
class AdvancedStack:
    """Stack with additional utility methods."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def clear(self):
        """Remove all items from stack."""
        self._items.clear()

    def to_list(self):
        """Return copy of stack as list (bottom to top)."""
        return self._items.copy()

    def search(self, item):
        """Return distance from top where item is found (1-based)."""
        try:
            # Search from top to bottom
            index = len(self._items) - 1 - self._items[::-1].index(item)
            return len(self._items) - index
        except ValueError:
            return -1  # Not found

    def contains(self, item):
        """Check if item is in stack."""
        return item in self._items

    def reverse(self):
        """Reverse the stack in-place."""
        self._items.reverse()

    def copy(self):
        """Create a copy of the stack."""
        new_stack = AdvancedStack()
        new_stack._items = self._items.copy()
        return new_stack

    def extend(self, iterable):
        """Push all items from iterable."""
        for item in iterable:
            self.push(item)

    def __iter__(self):
        """Iterate from top to bottom."""
        return reversed(self._items)

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return not self.is_empty()

    def __str__(self):
        return f"Stack({self._items})"

# Test advanced operations
stack = AdvancedStack()
stack.extend([1, 2, 3, 4, 5])

print(f"Stack: {stack}")
print(f"Search for 3: {stack.search(3)} positions from top")
print(f"Contains 3: {stack.contains(3)}")
print(f"Contains 10: {stack.contains(10)}")

print("Iterating from top to bottom:")
for item in stack:
    print(f"  {item}")

# Copy and modify
stack_copy = stack.copy()
stack_copy.reverse()
print(f"Original: {stack}")
print(f"Reversed copy: {stack_copy}")
```

### Stack-Based Algorithms

```python
def is_balanced_parentheses(expression):
    """Check if parentheses are balanced using a stack."""
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}'}

    for char in expression:
        if char in pairs:  # Opening bracket
            stack.append(char)
        elif char in pairs.values():  # Closing bracket
            if not stack:
                return False  # No matching opening bracket

            opening = stack.pop()
            if pairs[opening] != char:
                return False  # Mismatched brackets

    return len(stack) == 0  # All brackets should be matched

def evaluate_postfix(expression):
    """Evaluate postfix expression using a stack."""
    stack = []
    tokens = expression.split()

    operators = {'+', '-', '*', '/', '//', '**', '%'}

    for token in tokens:
        if token in operators:
            if len(stack) < 2:
                raise ValueError("Invalid postfix expression")

            b = stack.pop()
            a = stack.pop()

            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                result = a / b
            elif token == '//':
                result = a // b
            elif token == '**':
                result = a ** b
            elif token == '%':
                result = a % b

            stack.append(result)
        else:
            # Number
            stack.append(float(token))

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression")

    return stack[0]

def infix_to_postfix(expression):
    """Convert infix expression to postfix using a stack."""
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '//': 2, '%': 2, '**': 3}
    right_associative = {'**'}

    output = []
    stack = []
    tokens = expression.replace('(', ' ( ').replace(')', ' ) ').split()

    for token in tokens:
        if token.isdigit() or '.' in token:
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if stack:
                stack.pop()  # Remove '('
        elif token in precedence:
            while (stack and stack[-1] != '(' and
                   stack[-1] in precedence and
                   (precedence[stack[-1]] > precedence[token] or
                    (precedence[stack[-1]] == precedence[token] and
                     token not in right_associative))):
                output.append(stack.pop())
            stack.append(token)

    while stack:
        output.append(stack.pop())

    return ' '.join(output)

# Test the algorithms
print("=== Testing Stack Algorithms ===")

# Test balanced parentheses
test_expressions = [
    "()",
    "(())",
    "()[]{}",
    "([{}])",
    "(((",
    "())",
    "([)]"
]

for expr in test_expressions:
    result = is_balanced_parentheses(expr)
    print(f"'{expr}' is balanced: {result}")

# Test postfix evaluation
postfix_expressions = [
    "3 4 +",           # 3 + 4 = 7
    "3 4 + 2 *",       # (3 + 4) * 2 = 14
    "15 7 1 1 + - / 3 * 2 1 1 + + -"  # Complex expression
]

for expr in postfix_expressions:
    try:
        result = evaluate_postfix(expr)
        print(f"'{expr}' = {result}")
    except ValueError as e:
        print(f"Error evaluating '{expr}': {e}")

# Test infix to postfix conversion
infix_expressions = [
    "3 + 4",
    "3 + 4 * 2",
    "(3 + 4) * 2",
    "3 + 4 * 2 / ( 1 - 5 )"
]

for expr in infix_expressions:
    postfix = infix_to_postfix(expr)
    print(f"Infix: '{expr}' → Postfix: '{postfix}'")
```

---

## Advanced Stack Applications

### Function Call Stack Simulation

```python
class StackFrame:
    """Represents a function call frame."""

    def __init__(self, function_name, parameters, local_vars=None):
        self.function_name = function_name
        self.parameters = parameters
        self.local_vars = local_vars or {}
        self.return_address = None

    def __str__(self):
        return f"{self.function_name}({self.parameters})"

class CallStack:
    """Simulate function call stack."""

    def __init__(self):
        self.frames = []

    def push_frame(self, function_name, parameters):
        """Add new function call frame."""
        frame = StackFrame(function_name, parameters)
        self.frames.append(frame)
        return frame

    def pop_frame(self):
        """Remove top function call frame."""
        if not self.frames:
            raise RuntimeError("Cannot pop from empty call stack")
        return self.frames.pop()

    def current_frame(self):
        """Get current function frame."""
        if not self.frames:
            return None
        return self.frames[-1]

    def print_stack_trace(self):
        """Print current stack trace."""
        print("Stack Trace:")
        for i, frame in enumerate(reversed(self.frames)):
            indent = "  " * i
            print(f"{indent}at {frame}")

    def __len__(self):
        return len(self.frames)

def simulate_recursive_function():
    """Simulate recursive function calls."""
    call_stack = CallStack()

    def factorial(n, stack):
        # Push frame for this function call
        frame = stack.push_frame("factorial", {"n": n})
        print(f"Calling factorial({n})")
        stack.print_stack_trace()
        print()

        if n <= 1:
            result = 1
            print(f"Base case reached: factorial({n}) = {result}")
        else:
            # Recursive call
            result = n * factorial(n - 1, stack)
            print(f"Returning from factorial({n}) = {result}")

        # Pop frame when function returns
        stack.pop_frame()
        return result

    print("=== Simulating Recursive Function Calls ===")
    result = factorial(4, call_stack)
    print(f"Final result: {result}")

simulate_recursive_function()
```

### Undo/Redo System

```python
class Command:
    """Base class for commands that can be undone."""

    def execute(self):
        raise NotImplementedError

    def undo(self):
        raise NotImplementedError

class InsertCommand(Command):
    """Command to insert text."""

    def __init__(self, document, position, text):
        self.document = document
        self.position = position
        self.text = text

    def execute(self):
        self.document.insert(self.position, self.text)

    def undo(self):
        self.document.delete(self.position, len(self.text))

    def __str__(self):
        return f"Insert '{self.text}' at {self.position}"

class DeleteCommand(Command):
    """Command to delete text."""

    def __init__(self, document, position, length):
        self.document = document
        self.position = position
        self.length = length
        self.deleted_text = ""

    def execute(self):
        self.deleted_text = self.document.get_text(self.position, self.length)
        self.document.delete(self.position, self.length)

    def undo(self):
        self.document.insert(self.position, self.deleted_text)

    def __str__(self):
        return f"Delete {self.length} chars at {self.position}"

class Document:
    """Simple document for demonstrating undo/redo."""

    def __init__(self):
        self.content = ""

    def insert(self, position, text):
        self.content = self.content[:position] + text + self.content[position:]

    def delete(self, position, length):
        self.content = self.content[:position] + self.content[position + length:]

    def get_text(self, position, length):
        return self.content[position:position + length]

    def __str__(self):
        return f"Document: '{self.content}'"

class UndoRedoManager:
    """Manages undo/redo operations using stacks."""

    def __init__(self):
        self.undo_stack = []
        self.redo_stack = []

    def execute_command(self, command):
        """Execute a command and add it to undo stack."""
        command.execute()
        self.undo_stack.append(command)
        self.redo_stack.clear()  # Clear redo stack when new command is executed

    def undo(self):
        """Undo the last command."""
        if not self.undo_stack:
            print("Nothing to undo")
            return False

        command = self.undo_stack.pop()
        command.undo()
        self.redo_stack.append(command)
        print(f"Undid: {command}")
        return True

    def redo(self):
        """Redo the last undone command."""
        if not self.redo_stack:
            print("Nothing to redo")
            return False

        command = self.redo_stack.pop()
        command.execute()
        self.undo_stack.append(command)
        print(f"Redid: {command}")
        return True

    def can_undo(self):
        return len(self.undo_stack) > 0

    def can_redo(self):
        return len(self.redo_stack) > 0

# Demonstrate undo/redo system
def test_undo_redo():
    """Test the undo/redo system."""
    print("=== Testing Undo/Redo System ===")

    doc = Document()
    manager = UndoRedoManager()

    print(f"Initial: {doc}")

    # Execute some commands
    manager.execute_command(InsertCommand(doc, 0, "Hello"))
    print(f"After insert: {doc}")

    manager.execute_command(InsertCommand(doc, 5, " World"))
    print(f"After insert: {doc}")

    manager.execute_command(InsertCommand(doc, 11, "!"))
    print(f"After insert: {doc}")

    # Test undo
    print("\n--- Testing Undo ---")
    manager.undo()
    print(f"After undo: {doc}")

    manager.undo()
    print(f"After undo: {doc}")

    # Test redo
    print("\n--- Testing Redo ---")
    manager.redo()
    print(f"After redo: {doc}")

    # Execute new command (should clear redo stack)
    manager.execute_command(DeleteCommand(doc, 5, 6))
    print(f"After delete: {doc}")

    # Try to redo (should fail)
    manager.redo()

test_undo_redo()
```

This completes Module 8 - Stacks. The content covers fundamental concepts, multiple implementation methods, advanced applications, and real-world use cases. Should I proceed with Module 9 - Queues next?