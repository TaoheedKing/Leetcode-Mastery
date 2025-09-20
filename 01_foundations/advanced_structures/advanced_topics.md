# Advanced Data Structures & Algorithms

## 🌲 Module 13: Trie (Prefix Tree) - String Processing Powerhouse

### What is a Trie?

A Trie (pronounced "try") is a tree-like data structure specialized for storing strings efficiently. It's particularly powerful for prefix-based operations and is the foundation of many text processing applications.

### Core Concepts

#### Structure and Properties
- **Root Node**: Empty node representing the start
- **Path Encoding**: Each path from root to node represents a string prefix
- **End Markers**: Nodes marked to indicate complete words
- **Branching Factor**: Up to 26 children for lowercase English letters

#### Visual Representation
```
Example Trie storing ["cat", "car", "card", "care", "careful", "cars"]

                root
                 |
                 c
                 |
                 a
                 |
                 r ---- t*
            /    |    \
           d*    e     s*
                 |
                 (care)
                 |
                 f
                 |
                 u
                 |
                 l*

* indicates end of word
```

### Complete Implementation

```python
class TrieNode:
    """
    Individual node in the Trie
    Each node can have up to 26 children (for lowercase letters)
    """
    def __init__(self):
        self.children = {}  # Dictionary mapping character -> TrieNode
        self.is_end_word = False  # Mark if this node ends a complete word
        self.word_count = 0  # Count of words ending at this node (for frequency)
        self.prefix_count = 0  # Count of words passing through this node

class Trie:
    """
    Complete Trie implementation with comprehensive functionality
    Optimized for string processing and prefix operations
    """

    def __init__(self):
        self.root = TrieNode()
        self.word_count = 0

    def insert(self, word):
        """
        Insert word into trie
        Time: O(m) where m is length of word
        Space: O(m) for new nodes

        Visual Process:
        1. Start at root node
        2. For each character, find or create child node
        3. Increment prefix counts along path
        4. Mark final node as end of word
        """
        if not word:
            return

        node = self.root

        # Traverse/create path for each character
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]
            node.prefix_count += 1

        # Mark end of word
        if not node.is_end_word:
            node.is_end_word = True
            self.word_count += 1

        node.word_count += 1

    def search(self, word):
        """
        Search for exact word in trie
        Time: O(m) where m is length of word
        Space: O(1)

        Visual Process:
        1. Traverse trie following character path
        2. If path exists and ends at word marker, found
        3. Otherwise, word not in trie
        """
        node = self._find_node(word)
        return node is not None and node.is_end_word

    def starts_with(self, prefix):
        """
        Check if any word starts with given prefix
        Time: O(m) where m is length of prefix
        Space: O(1)
        """
        return self._find_node(prefix) is not None

    def _find_node(self, prefix):
        """
        Find node corresponding to prefix
        Returns None if prefix doesn't exist
        """
        node = self.root

        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]

        return node

    def get_words_with_prefix(self, prefix):
        """
        Get all words starting with given prefix
        Time: O(p + n) where p is prefix length, n is number of nodes in subtree
        Space: O(n) for result storage

        Visual Process:
        1. Navigate to prefix node
        2. DFS through all descendants
        3. Collect words ending at marked nodes
        """
        prefix_node = self._find_node(prefix)
        if not prefix_node:
            return []

        words = []
        self._dfs_collect_words(prefix_node, prefix, words)
        return words

    def _dfs_collect_words(self, node, current_word, words):
        """
        Depth-first search to collect all words in subtree
        """
        if node.is_end_word:
            words.append(current_word)

        for char, child_node in node.children.items():
            self._dfs_collect_words(child_node, current_word + char, words)

    def delete(self, word):
        """
        Delete word from trie
        Time: O(m) where m is word length
        Space: O(m) for recursion stack

        Visual Process:
        1. Find path to word
        2. Unmark end-of-word flag
        3. Remove unnecessary nodes (bottom-up cleanup)
        """
        if not self.search(word):
            return False

        self._delete_recursive(self.root, word, 0)
        self.word_count -= 1
        return True

    def _delete_recursive(self, node, word, index):
        """
        Recursive deletion with node cleanup
        Returns True if current node should be deleted
        """
        if index == len(word):
            # Reached end of word
            node.is_end_word = False
            node.word_count = 0
            # Delete node if it has no children and isn't end of another word
            return len(node.children) == 0

        char = word[index]
        child_node = node.children.get(char)

        if not child_node:
            return False

        should_delete_child = self._delete_recursive(child_node, word, index + 1)

        if should_delete_child:
            del node.children[char]

        # Delete current node if:
        # 1. It has no children
        # 2. It's not marked as end of word
        # 3. It's not the root
        return (len(node.children) == 0 and
                not node.is_end_word and
                node != self.root)

    def longest_common_prefix(self):
        """
        Find longest common prefix of all words in trie
        Time: O(m) where m is length of longest common prefix
        Space: O(1)
        """
        if self.word_count == 0:
            return ""

        node = self.root
        prefix = ""

        # Continue while only one child and not end of word
        while len(node.children) == 1 and not node.is_end_word:
            char = next(iter(node.children))
            prefix += char
            node = node.children[char]

        return prefix

    def count_words_with_prefix(self, prefix):
        """
        Count words starting with given prefix
        Time: O(p) where p is prefix length
        Space: O(1)
        """
        node = self._find_node(prefix)
        return node.prefix_count if node else 0

    def get_suggestions(self, prefix, max_count=10):
        """
        Get autocomplete suggestions for prefix
        Time: O(p + n) where p is prefix length, n is nodes in subtree
        Space: O(n) for suggestions

        Returns suggestions sorted by frequency (most common first)
        """
        words_with_freq = []
        prefix_node = self._find_node(prefix)

        if not prefix_node:
            return []

        self._collect_words_with_frequency(prefix_node, prefix, words_with_freq)

        # Sort by frequency (descending) then alphabetically
        words_with_freq.sort(key=lambda x: (-x[1], x[0]))

        return [word for word, freq in words_with_freq[:max_count]]

    def _collect_words_with_frequency(self, node, current_word, words_with_freq):
        """
        Collect words with their frequencies for autocomplete
        """
        if node.is_end_word:
            words_with_freq.append((current_word, node.word_count))

        for char, child_node in node.children.items():
            self._collect_words_with_frequency(child_node, current_word + char, words_with_freq)

    def visualize_structure(self, max_depth=3):
        """
        Create ASCII visualization of trie structure
        """
        result = ["Trie Structure:"]
        self._visualize_recursive(self.root, "", "", result, 0, max_depth)
        return "\n".join(result)

    def _visualize_recursive(self, node, prefix, branch_char, result, depth, max_depth):
        """
        Recursive helper for trie visualization
        """
        if depth > max_depth:
            result.append(f"{prefix}...")
            return

        # Current node info
        node_info = f"{branch_char}"
        if node.is_end_word:
            node_info += f" ({node.word_count} words)"
        if node.prefix_count > 0:
            node_info += f" [{node.prefix_count} prefixes]"

        result.append(f"{prefix}{node_info}")

        # Children
        children = list(node.children.items())
        for i, (char, child_node) in enumerate(children):
            is_last = i == len(children) - 1
            child_prefix = prefix + ("    " if is_last else "│   ")
            branch = "└── " if is_last else "├── "

            self._visualize_recursive(child_node, child_prefix, branch + char,
                                    result, depth + 1, max_depth)
```

### Advanced Trie Applications

#### 1. Word Search II (Multiple Pattern Matching)
```python
def find_words(board, words):
    """
    Find all words from word list that can be formed on 2D board
    Using Trie for efficient multiple pattern matching

    Time: O(M*N*4^L + W*L) where M,N are board dimensions,
          L is max word length, W is number of words
    Space: O(W*L) for trie storage
    """
    # Build trie with all words
    trie = Trie()
    for word in words:
        trie.insert(word)

    result = set()

    def dfs(row, col, node, path):
        # Bounds check
        if (row < 0 or row >= len(board) or
            col < 0 or col >= len(board[0])):
            return

        char = board[row][col]

        # Character not in trie
        if char not in node.children:
            return

        # Mark cell as visited
        board[row][col] = '#'

        node = node.children[char]
        path += char

        # Found complete word
        if node.is_end_word:
            result.add(path)

        # Explore all 4 directions
        for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
            dfs(row + dr, col + dc, node, path)

        # Backtrack
        board[row][col] = char

    # Try starting from each cell
    for i in range(len(board)):
        for j in range(len(board[0])):
            dfs(i, j, trie.root, "")

    return list(result)
```

#### 2. Design Search Autocomplete System
```python
class AutocompleteSystem:
    """
    Design autocomplete system using Trie
    Supports real-time suggestions as user types
    """

    def __init__(self, sentences, times):
        self.trie = Trie()
        self.current_prefix = ""
        self.current_node = self.trie.root

        # Initialize with historical data
        for sentence, time in zip(sentences, times):
            for _ in range(time):
                self.trie.insert(sentence)

    def input(self, c):
        """
        Process input character and return top 3 suggestions
        Time: O(p + n log n) where p is prefix length, n is suggestions
        """
        if c == '#':
            # End of input - record the sentence
            if self.current_prefix:
                self.trie.insert(self.current_prefix)
            self.current_prefix = ""
            self.current_node = self.trie.root
            return []

        self.current_prefix += c

        # Navigate trie
        if c in self.current_node.children:
            self.current_node = self.current_node.children[c]
        else:
            # No suggestions possible
            self.current_node = None
            return []

        # Get suggestions
        return self.trie.get_suggestions(self.current_prefix, 3)
```

#### 3. Replace Words (Dictionary Compression)
```python
def replace_words(dictionary, sentence):
    """
    Replace words with their roots from dictionary
    Example: "the cattle was rattled by the battery"
    with roots ["cat", "bat", "rat"] becomes
    "the cat was rat by the bat"

    Time: O(D + S) where D is total chars in dictionary, S is sentence length
    Space: O(D) for trie storage
    """
    # Build trie with all roots
    trie = Trie()
    for root in dictionary:
        trie.insert(root)

    def find_root(word):
        """Find shortest root that is prefix of word"""
        node = trie.root

        for i, char in enumerate(word):
            if char not in node.children:
                break

            node = node.children[char]

            if node.is_end_word:
                return word[:i+1]  # Found root

        return word  # No root found

    words = sentence.split()
    return " ".join(find_root(word) for word in words)
```

### Performance Analysis

#### Time Complexities
- **Insert**: O(m) where m is key length
- **Search**: O(m) where m is key length
- **Delete**: O(m) where m is key length
- **Prefix Search**: O(p + n) where p is prefix length, n is number of results
- **Autocomplete**: O(p + n log n) where p is prefix length, n is suggestions

#### Space Complexity
- **Storage**: O(ALPHABET_SIZE × N × M) worst case
- **Practical**: Much better due to shared prefixes
- **Memory Optimization**: Use compressed tries for large datasets

#### When to Use Tries
✅ **Ideal for:**
- Autocomplete/suggestions
- Spell checkers
- IP routing tables
- String matching with multiple patterns
- Dictionary applications

❌ **Not optimal for:**
- Simple key-value storage (use hash table)
- Numeric data
- Small datasets
- Memory-constrained environments

---

## 🤝 Module 14: Union-Find (Disjoint Set Union) - Connectivity Master

### What is Union-Find?

Union-Find is a data structure that efficiently handles dynamic connectivity queries. It maintains a collection of disjoint (non-overlapping) sets and supports two primary operations: union (merge sets) and find (determine which set an element belongs to).

### Core Concepts

#### Visual Representation
```
Initial state: {0}, {1}, {2}, {3}, {4}

After union(0, 1): {0, 1}, {2}, {3}, {4}
After union(2, 3): {0, 1}, {2, 3}, {4}
After union(0, 4): {0, 1, 4}, {2, 3}
After union(1, 3): {0, 1, 2, 3, 4}

Tree representation after optimizations:
        0
       /|\
      1 2 4
        |
        3
```

### Complete Implementation with All Optimizations

```python
class UnionFind:
    """
    Optimized Union-Find with path compression and union by rank
    Achieves nearly O(1) amortized time complexity using inverse Ackermann function
    """

    def __init__(self, n):
        """
        Initialize n disjoint sets
        Time: O(n)
        Space: O(n)
        """
        self.parent = list(range(n))  # Each element is its own parent initially
        self.rank = [0] * n          # Height of tree rooted at i
        self.size = [1] * n          # Size of set rooted at i
        self.count = n               # Number of disjoint sets

        # Additional tracking for advanced features
        self.max_size = 1            # Size of largest set
        self.operations = 0          # Track number of operations for analysis

    def find(self, x):
        """
        Find root of set containing x with path compression
        Time: O(α(n)) amortized, where α is inverse Ackermann function
        Space: O(1)

        Path compression: Make every node on path point directly to root
        This flattens the tree structure for future operations

        Visual Process:
        Before: 1 -> 2 -> 3 -> 4 (root)
        After:  1 -> 4, 2 -> 4, 3 -> 4
        """
        if self.parent[x] != x:
            # Path compression: recursively find root and update parent
            self.parent[x] = self.find(self.parent[x])

        self.operations += 1
        return self.parent[x]

    def union(self, x, y):
        """
        Union sets containing x and y using union by rank
        Time: O(α(n)) amortized
        Space: O(1)

        Union by rank: Always attach shorter tree under root of taller tree
        This keeps trees balanced and operations efficient

        Returns: True if union performed, False if already in same set
        """
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False  # Already in same set

        # Union by rank optimization
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x

        # Attach smaller tree under larger tree
        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]

        # Update rank only if trees had same height
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

        # Update global statistics
        self.count -= 1
        self.max_size = max(self.max_size, self.size[root_x])
        self.operations += 1

        return True

    def connected(self, x, y):
        """
        Check if x and y are in the same set
        Time: O(α(n)) amortized
        Space: O(1)
        """
        return self.find(x) == self.find(y)

    def get_size(self, x):
        """
        Get size of set containing x
        Time: O(α(n)) amortized
        Space: O(1)
        """
        return self.size[self.find(x)]

    def get_sets(self):
        """
        Get all disjoint sets as list of lists
        Time: O(n)
        Space: O(n)

        Useful for debugging and visualization
        """
        sets_dict = {}

        for i in range(len(self.parent)):
            root = self.find(i)
            if root not in sets_dict:
                sets_dict[root] = []
            sets_dict[root].append(i)

        return list(sets_dict.values())

    def compress_all_paths(self):
        """
        Compress all paths to optimize future operations
        Time: O(n)
        Space: O(1)

        Call this after many operations to ensure optimal performance
        """
        for i in range(len(self.parent)):
            self.find(i)

    def get_statistics(self):
        """
        Get performance and structure statistics
        """
        # Calculate average depth before compression
        depths = []
        for i in range(len(self.parent)):
            depth = 0
            curr = i
            while self.parent[curr] != curr:
                depth += 1
                curr = self.parent[curr]
            depths.append(depth)

        return {
            "num_sets": self.count,
            "max_set_size": self.max_size,
            "total_operations": self.operations,
            "average_depth": sum(depths) / len(depths) if depths else 0,
            "max_depth": max(depths) if depths else 0
        }

class WeightedUnionFind(UnionFind):
    """
    Extended Union-Find with weighted edges
    Useful for problems involving distances or relationships
    """

    def __init__(self, n):
        super().__init__(n)
        self.weight = [0] * n  # Weight/distance from parent

    def find_with_weight(self, x):
        """
        Find root and calculate total weight from x to root
        Returns: (root, total_weight)
        """
        if self.parent[x] != x:
            root, parent_weight = self.find_with_weight(self.parent[x])
            self.weight[x] += parent_weight
            self.parent[x] = root
            return root, self.weight[x]

        return x, 0

    def union_with_weight(self, x, y, weight_xy):
        """
        Union with specified weight between x and y
        weight_xy represents the relationship: weight[y] = weight[x] + weight_xy
        """
        root_x, weight_x = self.find_with_weight(x)
        root_y, weight_y = self.find_with_weight(y)

        if root_x == root_y:
            # Check consistency
            expected_weight = weight_x + weight_xy
            return abs(expected_weight - weight_y) < 1e-9

        # Union by rank
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
            weight_xy = -weight_xy
            weight_x, weight_y = weight_y, weight_x

        # Make root_y point to root_x
        self.parent[root_y] = root_x
        self.weight[root_y] = weight_x + weight_xy - weight_y

        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

        self.count -= 1
        return True

    def get_weight_difference(self, x, y):
        """
        Get weight difference between x and y
        Returns None if not connected
        """
        root_x, weight_x = self.find_with_weight(x)
        root_y, weight_y = self.find_with_weight(y)

        if root_x != root_y:
            return None

        return weight_y - weight_x
```

### Advanced Union-Find Applications

#### 1. Number of Islands II (Dynamic Connectivity)
```python
def num_islands2(m, n, positions):
    """
    Process land additions dynamically and track number of islands

    Time: O(k × α(mn)) where k is number of positions
    Space: O(mn)

    Visual Process:
    1. Start with all water (no islands)
    2. For each land addition, check 4 neighbors
    3. Union with neighboring land to merge islands
    4. Track total number of islands after each addition
    """
    if not positions:
        return []

    # Initialize grid and union-find
    grid = [[0] * n for _ in range(m)]
    uf = UnionFind(m * n)

    def get_index(row, col):
        return row * n + col

    def is_valid(row, col):
        return 0 <= row < m and 0 <= col < n

    result = []
    num_islands = 0
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    for row, col in positions:
        if grid[row][col] == 1:
            # Already land
            result.append(num_islands)
            continue

        # Add new land
        grid[row][col] = 1
        current_index = get_index(row, col)
        num_islands += 1

        # Check all 4 neighbors
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc

            if (is_valid(new_row, new_col) and
                grid[new_row][new_col] == 1):

                neighbor_index = get_index(new_row, new_col)

                # Union if in different islands
                if uf.union(current_index, neighbor_index):
                    num_islands -= 1

        result.append(num_islands)

    return result
```

#### 2. Accounts Merge (String-based Union-Find)
```python
def accounts_merge(accounts):
    """
    Merge accounts belonging to same person based on common emails

    Time: O(n × α(n)) where n is total number of emails
    Space: O(n)

    Strategy:
    1. Map each email to an index
    2. Union emails belonging to same account
    3. Group emails by their root representative
    4. Sort and format results
    """
    email_to_id = {}
    email_to_name = {}
    email_id = 0

    # Assign unique ID to each email
    for account in accounts:
        name = account[0]
        for email in account[1:]:
            if email not in email_to_id:
                email_to_id[email] = email_id
                email_to_name[email] = name
                email_id += 1

    uf = UnionFind(email_id)

    # Union emails within same account
    for account in accounts:
        first_email_id = email_to_id[account[1]]

        for email in account[2:]:
            uf.union(first_email_id, email_to_id[email])

    # Group emails by root
    id_to_emails = {}
    for email, email_id in email_to_id.items():
        root = uf.find(email_id)
        if root not in id_to_emails:
            id_to_emails[root] = []
        id_to_emails[root].append(email)

    # Format result
    result = []
    for emails in id_to_emails.values():
        emails.sort()
        name = email_to_name[emails[0]]
        result.append([name] + emails)

    return result
```

#### 3. Most Stones Removed (Connected Components)
```python
def remove_stones(stones):
    """
    Remove maximum number of stones where stones in same row/column are connected

    Key insight: Answer = total_stones - number_of_connected_components

    Time: O(n × α(n)) where n is number of stones
    Space: O(n)
    """
    n = len(stones)
    uf = UnionFind(n)

    # Union stones in same row or column
    for i in range(n):
        for j in range(i + 1, n):
            if (stones[i][0] == stones[j][0] or  # Same row
                stones[i][1] == stones[j][1]):   # Same column
                uf.union(i, j)

    return n - uf.count

# Alternative approach using coordinate mapping
def remove_stones_optimized(stones):
    """
    More efficient approach using coordinate mapping
    Union stones by row and column indices
    """
    uf = UnionFind(20000)  # Assuming coordinates < 10000

    for x, y in stones:
        # Union row and column (offset column by 10000 to avoid collision)
        uf.union(x, y + 10000)

    # Count unique roots for stones
    roots = set()
    for x, y in stones:
        roots.add(uf.find(x))

    return len(stones) - len(roots)
```

#### 4. Equation Satisfiability (Weighted Union-Find)
```python
def equations_possible(equations):
    """
    Check if system of equations is satisfiable
    Example: ["a==b", "b!=c", "c==a"] -> False (contradiction)

    Strategy:
    1. Process all equality equations first (build connected components)
    2. Check if any inequality violates the connected components
    """
    uf = UnionFind(26)  # 26 letters

    def char_to_id(c):
        return ord(c) - ord('a')

    # Process equality equations
    for eq in equations:
        if eq[1] == '=':  # Equality
            x, y = char_to_id(eq[0]), char_to_id(eq[3])
            uf.union(x, y)

    # Check inequality equations
    for eq in equations:
        if eq[1] == '!':  # Inequality
            x, y = char_to_id(eq[0]), char_to_id(eq[3])
            if uf.connected(x, y):
                return False  # Contradiction found

    return True
```

### Performance Analysis and Optimizations

#### Time Complexity Analysis
```python
def analyze_union_find_performance():
    """
    Empirical analysis of Union-Find performance
    Compare naive vs optimized implementations
    """
    import time
    import matplotlib.pyplot as plt

    class NaiveUnionFind:
        """Union-Find without optimizations for comparison"""
        def __init__(self, n):
            self.parent = list(range(n))

        def find(self, x):
            while self.parent[x] != x:
                x = self.parent[x]
            return x

        def union(self, x, y):
            root_x, root_y = self.find(x), self.find(y)
            if root_x != root_y:
                self.parent[root_y] = root_x

    sizes = [100, 500, 1000, 5000, 10000]
    naive_times = []
    optimized_times = []

    for n in sizes:
        # Test naive implementation
        naive_uf = NaiveUnionFind(n)
        start = time.time()

        # Worst case: create long chain
        for i in range(n - 1):
            naive_uf.union(i, i + 1)

        # Many find operations
        for i in range(n):
            naive_uf.find(i)

        naive_times.append(time.time() - start)

        # Test optimized implementation
        optimized_uf = UnionFind(n)
        start = time.time()

        for i in range(n - 1):
            optimized_uf.union(i, i + 1)

        for i in range(n):
            optimized_uf.find(i)

        optimized_times.append(time.time() - start)

    # Plot results
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, naive_times, 'o-', label='Naive (O(n) per operation)')
    plt.plot(sizes, optimized_times, 's-', label='Optimized (O(α(n)) per operation)')
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.legend()
    plt.title('Union-Find Performance Comparison')
    plt.yscale('log')
    plt.show()

    print("Performance improvement factor:")
    for i, n in enumerate(sizes):
        improvement = naive_times[i] / optimized_times[i]
        print(f"n={n}: {improvement:.2f}x faster")
```

#### Memory Optimization Techniques
```python
class CompactUnionFind:
    """
    Memory-optimized Union-Find for large sparse problems
    Uses coordinate compression for non-contiguous indices
    """

    def __init__(self):
        self.id_map = {}        # Map values to compact IDs
        self.reverse_map = {}   # Map compact IDs to values
        self.next_id = 0
        self.parent = []
        self.rank = []
        self.size = []
        self.count = 0

    def _get_id(self, value):
        """Get or create compact ID for value"""
        if value not in self.id_map:
            self.id_map[value] = self.next_id
            self.reverse_map[self.next_id] = value
            self.parent.append(self.next_id)
            self.rank.append(0)
            self.size.append(1)
            self.next_id += 1
            self.count += 1

        return self.id_map[value]

    def find(self, value):
        """Find with automatic ID mapping"""
        x = self._get_id(value)

        if self.parent[x] != x:
            self.parent[x] = self.find(self.reverse_map[self.parent[x]])
            return self.parent[x]

        return x

    def union(self, x, y):
        """Union with automatic ID mapping"""
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        # Union by rank
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x

        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]

        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

        self.count -= 1
        return True
```

### When to Use Union-Find

✅ **Perfect for:**
- Dynamic connectivity problems
- Kruskal's MST algorithm
- Detecting cycles in undirected graphs
- Connected components in graphs
- Percolation theory problems
- Social network analysis

❌ **Not suitable for:**
- Static connectivity (use DFS/BFS)
- Directed graph connectivity
- Shortest path problems
- Ordered operations

---

## 🌳 Module 15: Segment Trees - Range Query Champions

### What is a Segment Tree?

A Segment Tree is a tree data structure used for storing information about intervals or segments. It allows querying which of the stored segments contain a given point efficiently, and supports various range operations like sum, minimum, maximum, and updates.

### Core Concepts

#### Structure and Properties
- **Binary Tree**: Each node represents a segment/range
- **Leaf Nodes**: Represent individual array elements
- **Internal Nodes**: Represent union of child segments
- **Height**: O(log n) for n elements
- **Complete Binary Tree**: Can be stored in array

#### Visual Representation
```
Array: [1, 3, 5, 7, 9, 11]
Segment Tree for Range Sum:

                [0,5] = 36
               /           \
          [0,2] = 9        [3,5] = 27
          /      \         /        \
     [0,1] = 4  [2,2] = 5  [3,4] = 16  [5,5] = 11
     /     \               /        \
[0,0] = 1  [1,1] = 3  [3,3] = 7  [4,4] = 9

Each node stores the sum of its range
```

### Complete Implementation

```python
class SegmentTree:
    """
    Generic Segment Tree supporting multiple operations
    Supports: sum, min, max, count, and custom operations
    """

    def __init__(self, arr, operation='sum'):
        """
        Build segment tree from array
        Time: O(n)
        Space: O(4n) = O(n)

        Args:
            arr: Input array
            operation: 'sum', 'min', 'max', 'count', or custom function
        """
        self.n = len(arr)
        self.operation = operation
        self.tree = [0] * (4 * self.n)  # 4n is sufficient for complete binary tree
        self.lazy = [0] * (4 * self.n)  # For lazy propagation

        # Set operation function and identity element
        if operation == 'sum':
            self.op_func = lambda x, y: x + y
            self.identity = 0
        elif operation == 'min':
            self.op_func = lambda x, y: min(x, y)
            self.identity = float('inf')
        elif operation == 'max':
            self.op_func = lambda x, y: max(x, y)
            self.identity = float('-inf')
        elif operation == 'count':
            self.op_func = lambda x, y: x + y
            self.identity = 0
        else:
            raise ValueError("Unsupported operation")

        # Build tree
        self._build(arr, 0, 0, self.n - 1)

    def _build(self, arr, node, start, end):
        """
        Recursively build segment tree

        Visual Process:
        1. If leaf node, store array element
        2. Otherwise, recursively build left and right subtrees
        3. Combine results from children using operation
        """
        if start == end:
            # Leaf node
            self.tree[node] = arr[start]
        else:
            mid = (start + end) // 2
            left_child = 2 * node + 1
            right_child = 2 * node + 2

            # Build left and right subtrees
            self._build(arr, left_child, start, mid)
            self._build(arr, right_child, mid + 1, end)

            # Combine results
            self.tree[node] = self.op_func(self.tree[left_child],
                                         self.tree[right_child])

    def query(self, left, right):
        """
        Query operation result for range [left, right]
        Time: O(log n)
        Space: O(log n) for recursion

        Visual Process:
        1. If query range covers entire node range, return node value
        2. If query range doesn't overlap, return identity
        3. Otherwise, query both children and combine results
        """
        return self._query(0, 0, self.n - 1, left, right)

    def _query(self, node, start, end, left, right):
        """
        Recursive query helper
        """
        # Push down lazy updates
        self._push_lazy(node, start, end)

        # No overlap
        if right < start or left > end:
            return self.identity

        # Complete overlap
        if left <= start and end <= right:
            return self.tree[node]

        # Partial overlap
        mid = (start + end) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        left_result = self._query(left_child, start, mid, left, right)
        right_result = self._query(right_child, mid + 1, end, left, right)

        return self.op_func(left_result, right_result)

    def update(self, index, value):
        """
        Update single element at index
        Time: O(log n)
        Space: O(log n)
        """
        self._update_point(0, 0, self.n - 1, index, value)

    def _update_point(self, node, start, end, index, value):
        """
        Recursive point update helper
        """
        if start == end:
            # Leaf node
            self.tree[node] = value
        else:
            mid = (start + end) // 2
            left_child = 2 * node + 1
            right_child = 2 * node + 2

            if index <= mid:
                self._update_point(left_child, start, mid, index, value)
            else:
                self._update_point(right_child, mid + 1, end, index, value)

            # Update current node
            self.tree[node] = self.op_func(self.tree[left_child],
                                         self.tree[right_child])

    def range_update(self, left, right, value):
        """
        Update range [left, right] with value using lazy propagation
        Time: O(log n)
        Space: O(log n)

        For sum: adds value to all elements in range
        For min/max: sets all elements in range to value
        """
        self._update_range(0, 0, self.n - 1, left, right, value)

    def _update_range(self, node, start, end, left, right, value):
        """
        Recursive range update with lazy propagation
        """
        # Push down existing lazy updates
        self._push_lazy(node, start, end)

        # No overlap
        if right < start or left > end:
            return

        # Complete overlap
        if left <= start and end <= right:
            self.lazy[node] += value
            self._push_lazy(node, start, end)
            return

        # Partial overlap
        mid = (start + end) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        self._update_range(left_child, start, mid, left, right, value)
        self._update_range(right_child, mid + 1, end, left, right, value)

        # Update current node
        self._push_lazy(left_child, start, mid)
        self._push_lazy(right_child, mid + 1, end)

        self.tree[node] = self.op_func(self.tree[left_child],
                                     self.tree[right_child])

    def _push_lazy(self, node, start, end):
        """
        Push lazy updates down to children
        """
        if self.lazy[node] != 0:
            if self.operation == 'sum':
                # For sum, add lazy value times range size
                self.tree[node] += self.lazy[node] * (end - start + 1)
            else:
                # For min/max, set to lazy value
                self.tree[node] = self.lazy[node]

            # If not leaf, propagate to children
            if start != end:
                left_child = 2 * node + 1
                right_child = 2 * node + 2
                self.lazy[left_child] += self.lazy[node]
                self.lazy[right_child] += self.lazy[node]

            self.lazy[node] = 0

    def find_kth_element(self, k):
        """
        Find k-th smallest/largest element (for min/max trees)
        Time: O(log n)
        """
        if self.operation not in ['min', 'max']:
            raise ValueError("find_kth_element only supported for min/max trees")

        return self._find_kth(0, 0, self.n - 1, k)

    def _find_kth(self, node, start, end, k):
        """
        Recursive helper for finding k-th element
        """
        if start == end:
            return start

        mid = (start + end) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        # Count elements in left subtree that satisfy condition
        left_count = self._count_satisfying(left_child, start, mid)

        if k <= left_count:
            return self._find_kth(left_child, start, mid, k)
        else:
            return self._find_kth(right_child, mid + 1, end, k - left_count)

    def _count_satisfying(self, node, start, end):
        """
        Count elements satisfying condition (implementation depends on use case)
        """
        # Simplified implementation - would need more context for specific conditions
        return end - start + 1

    def visualize_tree(self, max_depth=3):
        """
        Create ASCII visualization of segment tree
        """
        result = [f"Segment Tree ({self.operation}):"]
        self._visualize_recursive(0, 0, self.n - 1, "", result, 0, max_depth)
        return "\n".join(result)

    def _visualize_recursive(self, node, start, end, prefix, result, depth, max_depth):
        """
        Recursive helper for tree visualization
        """
        if depth > max_depth or node >= len(self.tree):
            result.append(f"{prefix}...")
            return

        # Current node info
        range_str = f"[{start},{end}]"
        value_str = f"= {self.tree[node]}"
        lazy_str = f" (lazy: {self.lazy[node]})" if self.lazy[node] != 0 else ""

        result.append(f"{prefix}{range_str} {value_str}{lazy_str}")

        # Children
        if start != end:
            mid = (start + end) // 2
            left_child = 2 * node + 1
            right_child = 2 * node + 2

            self._visualize_recursive(left_child, start, mid,
                                    prefix + "├── ", result, depth + 1, max_depth)
            self._visualize_recursive(right_child, mid + 1, end,
                                    prefix + "└── ", result, depth + 1, max_depth)

class FenwickTree:
    """
    Binary Indexed Tree (Fenwick Tree)
    Simpler alternative to segment tree for prefix sum queries
    """

    def __init__(self, n):
        """
        Initialize Fenwick tree for n elements
        Time: O(n)
        Space: O(n)
        """
        self.n = n
        self.tree = [0] * (n + 1)  # 1-indexed for easier calculation

    def update(self, index, delta):
        """
        Add delta to element at index (0-indexed)
        Time: O(log n)

        Visual Process:
        1. Convert to 1-indexed
        2. Update current position and all responsible ancestors
        3. Move to next responsible position using i += i & (-i)
        """
        index += 1  # Convert to 1-indexed

        while index <= self.n:
            self.tree[index] += delta
            index += index & (-index)  # Add lowest set bit

    def query(self, index):
        """
        Get prefix sum from 0 to index (inclusive, 0-indexed)
        Time: O(log n)

        Visual Process:
        1. Convert to 1-indexed
        2. Sum values at current position and all covering ancestors
        3. Move to next covering position using i -= i & (-i)
        """
        index += 1  # Convert to 1-indexed
        result = 0

        while index > 0:
            result += self.tree[index]
            index -= index & (-index)  # Remove lowest set bit

        return result

    def range_query(self, left, right):
        """
        Get sum of range [left, right] (both inclusive, 0-indexed)
        Time: O(log n)
        """
        if left == 0:
            return self.query(right)
        else:
            return self.query(right) - self.query(left - 1)
```

### Advanced Segment Tree Applications

#### 1. Range Sum Query - Mutable
```python
class NumArray:
    """
    Array with efficient range sum queries and updates
    Supports both point updates and range queries in O(log n)
    """

    def __init__(self, nums):
        self.seg_tree = SegmentTree(nums, 'sum')

    def update(self, index, val):
        """Update element at index to val"""
        self.seg_tree.update(index, val)

    def sumRange(self, left, right):
        """Return sum of elements in range [left, right]"""
        return self.seg_tree.query(left, right)

# Usage example
nums = [1, 3, 5]
array = NumArray(nums)
print(array.sumRange(0, 2))  # Output: 9 (1 + 3 + 5)
array.update(1, 2)           # Change nums[1] to 2
print(array.sumRange(0, 2))  # Output: 8 (1 + 2 + 5)
```

#### 2. Count of Smaller Numbers After Self
```python
def count_smaller(nums):
    """
    Count smaller numbers to the right of each element
    Uses coordinate compression + segment tree

    Time: O(n log n)
    Space: O(n)

    Strategy:
    1. Process numbers from right to left
    2. For each number, query count of smaller numbers seen so far
    3. Update segment tree with current number
    """
    if not nums:
        return []

    # Coordinate compression
    sorted_nums = sorted(set(nums))
    num_to_index = {num: i for i, num in enumerate(sorted_nums)}

    # Initialize segment tree for counting
    seg_tree = SegmentTree([0] * len(sorted_nums), 'sum')
    result = [0] * len(nums)

    # Process from right to left
    for i in range(len(nums) - 1, -1, -1):
        compressed_index = num_to_index[nums[i]]

        # Query count of numbers smaller than current
        if compressed_index > 0:
            result[i] = seg_tree.query(0, compressed_index - 1)

        # Update count for current number
        current_count = seg_tree.query(compressed_index, compressed_index)
        seg_tree.update(compressed_index, current_count + 1)

    return result

# Example
nums = [5, 2, 6, 1]
print(count_smaller(nums))  # Output: [2, 1, 1, 0]
```

#### 3. Range Minimum Query with Updates
```python
class RMQArray:
    """
    Array supporting range minimum queries and point updates
    """

    def __init__(self, arr):
        self.seg_tree = SegmentTree(arr, 'min')

    def update(self, index, value):
        """Update element at index"""
        self.seg_tree.update(index, value)

    def query_min(self, left, right):
        """Get minimum in range [left, right]"""
        return self.seg_tree.query(left, right)

    def query_min_index(self, left, right):
        """Get index of minimum element in range [left, right]"""
        return self._find_min_index(0, 0, self.seg_tree.n - 1, left, right)

    def _find_min_index(self, node, start, end, left, right):
        """Find index of minimum element in range"""
        if start == end:
            return start

        mid = (start + end) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        left_min = self.seg_tree._query(left_child, start, mid, left, right)
        right_min = self.seg_tree._query(right_child, mid + 1, end, left, right)

        if left_min <= right_min:
            return self._find_min_index(left_child, start, mid, left, right)
        else:
            return self._find_min_index(right_child, mid + 1, end, left, right)
```

#### 4. Lazy Propagation for Range Updates
```python
def range_add_range_sum_example():
    """
    Example of range addition with range sum queries
    Demonstrates lazy propagation efficiency
    """
    arr = [1, 2, 3, 4, 5]
    seg_tree = SegmentTree(arr, 'sum')

    print("Initial array:", arr)
    print("Sum of range [1, 3]:", seg_tree.query(1, 3))  # 2 + 3 + 4 = 9

    # Add 10 to range [1, 3]
    seg_tree.range_update(1, 3, 10)
    print("After adding 10 to range [1, 3]:")
    print("Sum of range [1, 3]:", seg_tree.query(1, 3))  # 12 + 13 + 14 = 39
    print("Sum of range [0, 4]:", seg_tree.query(0, 4))  # 1 + 12 + 13 + 14 + 5 = 45

    # Add 5 to range [0, 2]
    seg_tree.range_update(0, 2, 5)
    print("After adding 5 to range [0, 2]:")
    print("Sum of range [0, 4]:", seg_tree.query(0, 4))  # 6 + 17 + 18 + 14 + 5 = 60

range_add_range_sum_example()
```

### Performance Comparison

#### Segment Tree vs Alternatives
```python
def compare_range_query_structures():
    """
    Compare performance of different range query data structures
    """
    import time
    import random

    n = 10000
    arr = [random.randint(1, 100) for _ in range(n)]

    # Segment Tree
    start = time.time()
    seg_tree = SegmentTree(arr, 'sum')
    seg_build_time = time.time() - start

    # Fenwick Tree
    start = time.time()
    fenwick = FenwickTree(n)
    for i, val in enumerate(arr):
        fenwick.update(i, val)
    fenwick_build_time = time.time() - start

    # Prefix Sum Array (for comparison)
    start = time.time()
    prefix_sum = [0] * (n + 1)
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + arr[i]
    prefix_build_time = time.time() - start

    print(f"Build time comparison:")
    print(f"Segment Tree: {seg_build_time:.4f}s")
    print(f"Fenwick Tree: {fenwick_build_time:.4f}s")
    print(f"Prefix Sum: {prefix_build_time:.4f}s")

    # Query performance
    num_queries = 1000
    queries = [(random.randint(0, n-1), random.randint(0, n-1))
               for _ in range(num_queries)]

    # Ensure left <= right
    queries = [(min(l, r), max(l, r)) for l, r in queries]

    # Segment Tree queries
    start = time.time()
    for l, r in queries:
        seg_tree.query(l, r)
    seg_query_time = time.time() - start

    # Fenwick Tree queries
    start = time.time()
    for l, r in queries:
        fenwick.range_query(l, r)
    fenwick_query_time = time.time() - start

    # Prefix Sum queries
    start = time.time()
    for l, r in queries:
        prefix_sum[r + 1] - prefix_sum[l]
    prefix_query_time = time.time() - start

    print(f"\nQuery time comparison ({num_queries} queries):")
    print(f"Segment Tree: {seg_query_time:.4f}s")
    print(f"Fenwick Tree: {fenwick_query_time:.4f}s")
    print(f"Prefix Sum: {prefix_query_time:.4f}s")

compare_range_query_structures()
```

### When to Use Segment Trees

✅ **Ideal for:**
- Range queries (sum, min, max, count)
- Range updates with lazy propagation
- Complex operations on intervals
- Online algorithms requiring both queries and updates
- Problems requiring multiple types of range operations

❌ **Overkill for:**
- Simple prefix sum queries (use Fenwick tree or prefix array)
- Single-element updates with no range queries
- Static data (precompute answers)
- Memory-constrained environments

### Performance Summary

| Operation | Segment Tree | Fenwick Tree | Prefix Array |
|-----------|--------------|--------------|--------------|
| Build | O(n) | O(n log n) | O(n) |
| Point Update | O(log n) | O(log n) | O(n) |
| Range Update | O(log n) | O(log n) | O(n) |
| Range Query | O(log n) | O(log n) | O(1) |
| Space | O(4n) | O(n) | O(n) |

This completes our comprehensive coverage of advanced data structures. Each structure provides powerful capabilities for specific problem domains, and understanding when and how to use them is crucial for algorithmic problem-solving mastery.