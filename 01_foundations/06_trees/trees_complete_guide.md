# Python Trees: Complete Mastery Guide

## Table of Contents
1. [Introduction to Trees](#introduction-to-trees)
2. [Tree Fundamentals](#tree-fundamentals)
3. [Binary Trees](#binary-trees)
4. [Binary Search Trees (BST)](#binary-search-trees-bst)
5. [Tree Traversal Algorithms](#tree-traversal-algorithms)
6. [Advanced Tree Types](#advanced-tree-types)
7. [Tree Operations](#tree-operations)
8. [Performance Analysis](#performance-analysis)
9. [Real-World Applications](#real-world-applications)
10. [Common Pitfalls and Best Practices](#common-pitfalls-and-best-practices)

---

## Introduction to Trees

### What is a Tree?

A **tree** is a hierarchical data structure consisting of nodes connected by edges. It has a root node and zero or more subtrees, where each subtree is also a tree.

**Real-world analogy**: Think of a family tree, company organizational chart, or file system directory structure. Each has a hierarchical relationship where one element (parent) can have multiple children.

### Key Characteristics
- **Hierarchical structure**: Elements are organized in levels
- **Root node**: Single topmost node with no parent
- **Parent-child relationships**: Each node can have children
- **No cycles**: No circular paths (distinguishes trees from graphs)
- **Connected**: All nodes are reachable from root

### Tree Terminology

```python
# Visual representation of a tree:
#
#        A (root)
#       / \
#      B   C
#     /|   |\
#    D E   F G (leaves)
#
# Terminology:
# - Root: A (topmost node)
# - Internal nodes: A, B, C (have children)
# - Leaves: D, E, F, G (no children)
# - Parent of E: B
# - Children of C: F, G
# - Siblings: B and C, D and E, F and G
# - Depth of E: 2 (distance from root)
# - Height of tree: 2 (maximum depth)
# - Level 0: A, Level 1: B,C, Level 2: D,E,F,G
```

### Why Use Trees?

**Advantages:**
- Efficient searching (O(log n) in balanced trees)
- Hierarchical data representation
- Dynamic size
- Efficient insertion/deletion
- Natural recursive structure

**Common Use Cases:**
- File systems
- Database indexing
- Expression parsing
- Decision trees
- Game trees (chess, tic-tac-toe)
- HTML DOM structure

---

## Tree Fundamentals

### Basic Tree Node Structure

```python
class TreeNode:
    """Basic tree node for general trees."""

    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self, child_node):
        """Add a child node."""
        child_node.parent = self
        self.children.append(child_node)

    def remove_child(self, child_node):
        """Remove a child node."""
        if child_node in self.children:
            child_node.parent = None
            self.children.remove(child_node)

    def is_leaf(self):
        """Check if node is a leaf (no children)."""
        return len(self.children) == 0

    def is_root(self):
        """Check if node is root (no parent)."""
        return self.parent is None

    def get_level(self):
        """Get the level/depth of this node."""
        level = 0
        current = self
        while current.parent:
            level += 1
            current = current.parent
        return level

    def __str__(self):
        return str(self.data)

    def __repr__(self):
        return f"TreeNode({self.data})"

class Tree:
    """General tree implementation."""

    def __init__(self, root_data=None):
        if root_data:
            self.root = TreeNode(root_data)
        else:
            self.root = None

    def is_empty(self):
        """Check if tree is empty."""
        return self.root is None

    def size(self):
        """Count total number of nodes."""
        if self.is_empty():
            return 0
        return self._size_recursive(self.root)

    def _size_recursive(self, node):
        """Recursive helper for counting nodes."""
        if not node:
            return 0

        count = 1  # Count current node
        for child in node.children:
            count += self._size_recursive(child)
        return count

    def height(self):
        """Get height of the tree."""
        if self.is_empty():
            return -1
        return self._height_recursive(self.root)

    def _height_recursive(self, node):
        """Recursive helper for calculating height."""
        if not node or node.is_leaf():
            return 0

        max_child_height = 0
        for child in node.children:
            child_height = self._height_recursive(child)
            max_child_height = max(max_child_height, child_height)

        return max_child_height + 1

    def print_tree(self):
        """Print tree structure."""
        if self.is_empty():
            print("Empty tree")
            return
        self._print_recursive(self.root, 0)

    def _print_recursive(self, node, level):
        """Recursive helper for printing tree."""
        if node:
            print("  " * level + str(node.data))
            for child in node.children:
                self._print_recursive(child, level + 1)

# Example usage
def create_sample_tree():
    """Create a sample tree structure."""
    tree = Tree("CEO")

    # Level 1
    cto = TreeNode("CTO")
    cfo = TreeNode("CFO")
    tree.root.add_child(cto)
    tree.root.add_child(cfo)

    # Level 2 under CTO
    dev_manager = TreeNode("Dev Manager")
    qa_manager = TreeNode("QA Manager")
    cto.add_child(dev_manager)
    cto.add_child(qa_manager)

    # Level 2 under CFO
    accountant = TreeNode("Accountant")
    analyst = TreeNode("Analyst")
    cfo.add_child(accountant)
    cfo.add_child(analyst)

    # Level 3 under Dev Manager
    senior_dev = TreeNode("Senior Dev")
    junior_dev = TreeNode("Junior Dev")
    dev_manager.add_child(senior_dev)
    dev_manager.add_child(junior_dev)

    return tree

# Test the tree
sample_tree = create_sample_tree()
print("Company Organization Tree:")
sample_tree.print_tree()
print(f"Tree size: {sample_tree.size()}")
print(f"Tree height: {sample_tree.height()}")
```

---

## Binary Trees

### Binary Tree Node Structure

```python
class BinaryTreeNode:
    """Node for binary tree (max 2 children)."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.data)

    def __repr__(self):
        return f"BinaryTreeNode({self.data})"

class BinaryTree:
    """Binary tree implementation."""

    def __init__(self, root_data=None):
        if root_data:
            self.root = BinaryTreeNode(root_data)
        else:
            self.root = None

    def is_empty(self):
        return self.root is None

    def size(self):
        """Count total number of nodes."""
        return self._size_recursive(self.root)

    def _size_recursive(self, node):
        if not node:
            return 0
        return 1 + self._size_recursive(node.left) + self._size_recursive(node.right)

    def height(self):
        """Get height of the tree."""
        return self._height_recursive(self.root)

    def _height_recursive(self, node):
        if not node:
            return -1
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        return max(left_height, right_height) + 1

    def is_balanced(self):
        """Check if tree is height-balanced."""
        def check_balance(node):
            if not node:
                return True, -1

            left_balanced, left_height = check_balance(node.left)
            if not left_balanced:
                return False, 0

            right_balanced, right_height = check_balance(node.right)
            if not right_balanced:
                return False, 0

            balanced = abs(left_height - right_height) <= 1
            height = max(left_height, right_height) + 1

            return balanced, height

        balanced, _ = check_balance(self.root)
        return balanced

    def is_complete(self):
        """Check if tree is complete."""
        if not self.root:
            return True

        queue = [self.root]
        found_none = False

        while queue:
            node = queue.pop(0)

            if node is None:
                found_none = True
            else:
                if found_none:
                    return False
                queue.append(node.left)
                queue.append(node.right)

        return True

    def print_tree(self):
        """Print tree in a visual format."""
        if not self.root:
            print("Empty tree")
            return

        def print_level(nodes, level, max_level):
            if level > max_level:
                return

            floor = max_level - level
            edge_lines = 2 ** max(floor - 1, 0)
            first_spaces = 2 ** floor - 1
            between_spaces = 2 ** (floor + 1) - 1

            print(" " * first_spaces, end="")

            for i, node in enumerate(nodes):
                if node:
                    print(node.data, end="")
                else:
                    print(" ", end="")

                if i < len(nodes) - 1:
                    print(" " * between_spaces, end="")

            print()

            if level == max_level:
                return

            new_nodes = []
            for node in nodes:
                if node:
                    new_nodes.extend([node.left, node.right])
                else:
                    new_nodes.extend([None, None])

            print_level(new_nodes, level + 1, max_level)

        max_level = self.height()
        print_level([self.root], 0, max_level)

# Create sample binary tree
def create_sample_binary_tree():
    """Create a sample binary tree."""
    bt = BinaryTree(1)

    # Level 1
    bt.root.left = BinaryTreeNode(2)
    bt.root.right = BinaryTreeNode(3)

    # Level 2
    bt.root.left.left = BinaryTreeNode(4)
    bt.root.left.right = BinaryTreeNode(5)
    bt.root.right.left = BinaryTreeNode(6)
    bt.root.right.right = BinaryTreeNode(7)

    return bt

# Test binary tree
binary_tree = create_sample_binary_tree()
print("Sample Binary Tree:")
binary_tree.print_tree()
print(f"Size: {binary_tree.size()}")
print(f"Height: {binary_tree.height()}")
print(f"Is balanced: {binary_tree.is_balanced()}")
print(f"Is complete: {binary_tree.is_complete()}")
```

---

## Binary Search Trees (BST)

### BST Implementation

```python
class BSTNode:
    """Node for Binary Search Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.data)

class BinarySearchTree:
    """Binary Search Tree implementation."""

    def __init__(self):
        self.root = None

    def insert(self, data):
        """Insert a value into the BST."""
        if not self.root:
            self.root = BSTNode(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, node, data):
        """Recursive helper for insertion."""
        if data < node.data:
            if node.left is None:
                node.left = BSTNode(data)
            else:
                self._insert_recursive(node.left, data)
        elif data > node.data:
            if node.right is None:
                node.right = BSTNode(data)
            else:
                self._insert_recursive(node.right, data)
        # If data == node.data, do nothing (no duplicates)

    def search(self, data):
        """Search for a value in the BST."""
        return self._search_recursive(self.root, data)

    def _search_recursive(self, node, data):
        """Recursive helper for searching."""
        if node is None:
            return False

        if data == node.data:
            return True
        elif data < node.data:
            return self._search_recursive(node.left, data)
        else:
            return self._search_recursive(node.right, data)

    def find_min(self):
        """Find minimum value in BST."""
        if not self.root:
            return None

        current = self.root
        while current.left:
            current = current.left
        return current.data

    def find_max(self):
        """Find maximum value in BST."""
        if not self.root:
            return None

        current = self.root
        while current.right:
            current = current.right
        return current.data

    def delete(self, data):
        """Delete a value from the BST."""
        self.root = self._delete_recursive(self.root, data)

    def _delete_recursive(self, node, data):
        """Recursive helper for deletion."""
        if node is None:
            return node

        if data < node.data:
            node.left = self._delete_recursive(node.left, data)
        elif data > node.data:
            node.right = self._delete_recursive(node.right, data)
        else:
            # Node to be deleted found

            # Case 1: No children (leaf node)
            if node.left is None and node.right is None:
                return None

            # Case 2: One child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # Case 3: Two children
            # Find inorder successor (smallest in right subtree)
            min_node = self._find_min_node(node.right)
            node.data = min_node.data
            node.right = self._delete_recursive(node.right, min_node.data)

        return node

    def _find_min_node(self, node):
        """Find node with minimum value."""
        while node.left:
            node = node.left
        return node

    def inorder_traversal(self):
        """Return inorder traversal (sorted order for BST)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        """Recursive helper for inorder traversal."""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.data)
            self._inorder_recursive(node.right, result)

    def validate_bst(self):
        """Validate if tree maintains BST property."""
        def validate(node, min_val, max_val):
            if not node:
                return True

            if node.data <= min_val or node.data >= max_val:
                return False

            return (validate(node.left, min_val, node.data) and
                    validate(node.right, node.data, max_val))

        return validate(self.root, float('-inf'), float('inf'))

    def get_height(self):
        """Get height of BST."""
        def height(node):
            if not node:
                return -1
            return max(height(node.left), height(node.right)) + 1

        return height(self.root)

    def print_tree(self):
        """Print BST structure."""
        if not self.root:
            print("Empty BST")
            return

        def print_recursive(node, level=0, prefix="Root: "):
            if node:
                print(" " * (level * 4) + prefix + str(node.data))
                if node.left or node.right:
                    if node.left:
                        print_recursive(node.left, level + 1, "L--- ")
                    else:
                        print(" " * ((level + 1) * 4) + "L--- None")

                    if node.right:
                        print_recursive(node.right, level + 1, "R--- ")
                    else:
                        print(" " * ((level + 1) * 4) + "R--- None")

        print_recursive(self.root)

# Example usage and testing
def test_bst():
    """Test BST operations."""
    bst = BinarySearchTree()

    # Insert values
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    print("Inserting values:", values)

    for val in values:
        bst.insert(val)

    print("\nBST structure:")
    bst.print_tree()

    print(f"\nInorder traversal (sorted): {bst.inorder_traversal()}")
    print(f"Is valid BST: {bst.validate_bst()}")
    print(f"Height: {bst.get_height()}")
    print(f"Min value: {bst.find_min()}")
    print(f"Max value: {bst.find_max()}")

    # Test search
    search_values = [25, 55, 80, 100]
    for val in search_values:
        found = bst.search(val)
        print(f"Search {val}: {'Found' if found else 'Not found'}")

    # Test deletion
    print(f"\nBefore deleting 20: {bst.inorder_traversal()}")
    bst.delete(20)
    print(f"After deleting 20: {bst.inorder_traversal()}")

    print(f"\nBefore deleting 30: {bst.inorder_traversal()}")
    bst.delete(30)
    print(f"After deleting 30: {bst.inorder_traversal()}")

    print(f"\nBefore deleting 50: {bst.inorder_traversal()}")
    bst.delete(50)
    print(f"After deleting 50: {bst.inorder_traversal()}")

test_bst()
```

---

## Tree Traversal Algorithms

### Complete Traversal Implementation

```python
class TreeTraversal:
    """Complete tree traversal algorithms."""

    @staticmethod
    def inorder(root):
        """Inorder: Left -> Root -> Right"""
        result = []

        def inorder_recursive(node):
            if node:
                inorder_recursive(node.left)
                result.append(node.data)
                inorder_recursive(node.right)

        inorder_recursive(root)
        return result

    @staticmethod
    def inorder_iterative(root):
        """Iterative inorder traversal using stack."""
        if not root:
            return []

        result = []
        stack = []
        current = root

        while stack or current:
            # Go to leftmost node
            while current:
                stack.append(current)
                current = current.left

            # Current is None, pop from stack
            current = stack.pop()
            result.append(current.data)

            # Visit right subtree
            current = current.right

        return result

    @staticmethod
    def preorder(root):
        """Preorder: Root -> Left -> Right"""
        result = []

        def preorder_recursive(node):
            if node:
                result.append(node.data)
                preorder_recursive(node.left)
                preorder_recursive(node.right)

        preorder_recursive(root)
        return result

    @staticmethod
    def preorder_iterative(root):
        """Iterative preorder traversal using stack."""
        if not root:
            return []

        result = []
        stack = [root]

        while stack:
            node = stack.pop()
            result.append(node.data)

            # Push right first, then left (stack is LIFO)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

        return result

    @staticmethod
    def postorder(root):
        """Postorder: Left -> Right -> Root"""
        result = []

        def postorder_recursive(node):
            if node:
                postorder_recursive(node.left)
                postorder_recursive(node.right)
                result.append(node.data)

        postorder_recursive(root)
        return result

    @staticmethod
    def postorder_iterative(root):
        """Iterative postorder traversal using two stacks."""
        if not root:
            return []

        stack1 = [root]
        stack2 = []
        result = []

        while stack1:
            node = stack1.pop()
            stack2.append(node)

            if node.left:
                stack1.append(node.left)
            if node.right:
                stack1.append(node.right)

        while stack2:
            result.append(stack2.pop().data)

        return result

    @staticmethod
    def level_order(root):
        """Level order (breadth-first) traversal using queue."""
        if not root:
            return []

        result = []
        queue = [root]

        while queue:
            node = queue.pop(0)
            result.append(node.data)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return result

    @staticmethod
    def level_order_by_levels(root):
        """Level order traversal grouped by levels."""
        if not root:
            return []

        result = []
        queue = [root]

        while queue:
            level_size = len(queue)
            level_nodes = []

            for _ in range(level_size):
                node = queue.pop(0)
                level_nodes.append(node.data)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(level_nodes)

        return result

    @staticmethod
    def zigzag_traversal(root):
        """Zigzag (spiral) level order traversal."""
        if not root:
            return []

        result = []
        queue = [root]
        left_to_right = True

        while queue:
            level_size = len(queue)
            level_nodes = []

            for _ in range(level_size):
                node = queue.pop(0)
                level_nodes.append(node.data)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            if not left_to_right:
                level_nodes.reverse()

            result.extend(level_nodes)
            left_to_right = not left_to_right

        return result

    @staticmethod
    def vertical_order(root):
        """Vertical order traversal."""
        if not root:
            return []

        # Map to store nodes at each horizontal distance
        column_table = {}
        queue = [(root, 0)]  # (node, horizontal_distance)

        while queue:
            node, hd = queue.pop(0)

            if hd not in column_table:
                column_table[hd] = []
            column_table[hd].append(node.data)

            if node.left:
                queue.append((node.left, hd - 1))
            if node.right:
                queue.append((node.right, hd + 1))

        # Sort by horizontal distance and flatten
        result = []
        for hd in sorted(column_table.keys()):
            result.extend(column_table[hd])

        return result

# Test all traversal methods
def test_traversals():
    """Test all traversal algorithms."""
    # Create sample tree:
    #       1
    #      / \
    #     2   3
    #    / \   \
    #   4   5   6
    #  /
    # 7

    root = BinaryTreeNode(1)
    root.left = BinaryTreeNode(2)
    root.right = BinaryTreeNode(3)
    root.left.left = BinaryTreeNode(4)
    root.left.right = BinaryTreeNode(5)
    root.right.right = BinaryTreeNode(6)
    root.left.left.left = BinaryTreeNode(7)

    print("Tree structure:")
    print("       1")
    print("      / \\")
    print("     2   3")
    print("    / \\   \\")
    print("   4   5   6")
    print("  /")
    print(" 7")
    print()

    # Test all traversal methods
    traversals = [
        ("Inorder (recursive)", TreeTraversal.inorder),
        ("Inorder (iterative)", TreeTraversal.inorder_iterative),
        ("Preorder (recursive)", TreeTraversal.preorder),
        ("Preorder (iterative)", TreeTraversal.preorder_iterative),
        ("Postorder (recursive)", TreeTraversal.postorder),
        ("Postorder (iterative)", TreeTraversal.postorder_iterative),
        ("Level order", TreeTraversal.level_order),
        ("Level order by levels", TreeTraversal.level_order_by_levels),
        ("Zigzag traversal", TreeTraversal.zigzag_traversal),
        ("Vertical order", TreeTraversal.vertical_order),
    ]

    for name, method in traversals:
        result = method(root)
        print(f"{name:25}: {result}")

test_traversals()
```

This completes a comprehensive portion of Module 10 - Trees. The content covers fundamental concepts, binary trees, binary search trees, and complete traversal algorithms. Should I proceed with Module 11 - Graphs next to stay within token limits?