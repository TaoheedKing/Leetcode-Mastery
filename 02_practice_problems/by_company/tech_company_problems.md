# Tech Company Practice Problems

## Table of Contents
1. [FAANG Companies](#faang-companies)
2. [Big Tech Companies](#big-tech-companies)
3. [Unicorn Startups](#unicorn-startups)
4. [Financial Tech](#financial-tech)
5. [Gaming Companies](#gaming-companies)
6. [Company-Specific Tips](#company-specific-tips)

---

## FAANG Companies

### Facebook/Meta
**Focus Areas**: Arrays, Strings, Trees, Graphs, Dynamic Programming
**Interview Style**: 2 coding rounds, system design for senior roles

#### Essential Problems
1. **Arrays & Strings**
   - Valid Palindrome (LeetCode 125) - Easy
   - Longest Substring Without Repeating Characters (LeetCode 3) - Medium
   - 3Sum (LeetCode 15) - Medium
   - Product of Array Except Self (LeetCode 238) - Medium

2. **Trees & Graphs**
   - Binary Tree Vertical Order Traversal (LeetCode 314) - Medium
   - Clone Graph (LeetCode 133) - Medium
   - Number of Islands (LeetCode 200) - Medium
   - Course Schedule (LeetCode 207) - Medium

3. **Dynamic Programming**
   - Coin Change (LeetCode 322) - Medium
   - Longest Increasing Subsequence (LeetCode 300) - Medium
   - Edit Distance (LeetCode 72) - Hard

#### Meta-Specific Patterns
```python
# Pattern: Social Network Analysis
def count_mutual_friends(friends_graph, user1, user2):
    """Count mutual friends between two users."""
    friends1 = set(friends_graph.get(user1, []))
    friends2 = set(friends_graph.get(user2, []))
    return len(friends1.intersection(friends2))

# Pattern: News Feed Algorithm
def generate_news_feed(user_posts, friend_connections, user_id):
    """Generate news feed for a user."""
    feed = []
    friends = friend_connections.get(user_id, [])

    for friend in friends:
        if friend in user_posts:
            feed.extend(user_posts[friend])

    # Sort by timestamp (most recent first)
    return sorted(feed, key=lambda post: post['timestamp'], reverse=True)
```

---

### Amazon
**Focus Areas**: Arrays, Strings, Trees, Dynamic Programming, System Design
**Interview Style**: Leadership principles integration, 2-3 coding rounds

#### Essential Problems
1. **Arrays & Two Pointers**
   - Two Sum (LeetCode 1) - Easy
   - Container With Most Water (LeetCode 11) - Medium
   - Trapping Rain Water (LeetCode 42) - Hard

2. **Strings**
   - Most Common Word (LeetCode 819) - Easy
   - Reorder Data in Log Files (LeetCode 937) - Medium
   - Critical Connections in a Network (LeetCode 1192) - Hard

3. **Trees**
   - Lowest Common Ancestor of a Binary Tree (LeetCode 236) - Medium
   - Diameter of Binary Tree (LeetCode 543) - Easy
   - Serialize and Deserialize Binary Tree (LeetCode 297) - Hard

#### Amazon-Specific Patterns
```python
# Pattern: Inventory Management
class InventorySystem:
    def __init__(self):
        self.inventory = {}
        self.reserved = {}

    def add_stock(self, item_id, quantity):
        self.inventory[item_id] = self.inventory.get(item_id, 0) + quantity

    def reserve_item(self, item_id, quantity):
        available = self.inventory.get(item_id, 0) - self.reserved.get(item_id, 0)
        if available >= quantity:
            self.reserved[item_id] = self.reserved.get(item_id, 0) + quantity
            return True
        return False

# Pattern: Package Delivery Optimization
def optimize_delivery_route(packages, truck_capacity):
    """Optimize delivery route for maximum efficiency."""
    packages.sort(key=lambda p: p['priority'], reverse=True)

    routes = []
    current_load = 0
    current_route = []

    for package in packages:
        if current_load + package['weight'] <= truck_capacity:
            current_route.append(package)
            current_load += package['weight']
        else:
            if current_route:
                routes.append(current_route)
            current_route = [package]
            current_load = package['weight']

    if current_route:
        routes.append(current_route)

    return routes
```

---

### Apple
**Focus Areas**: Arrays, Strings, Design Patterns, System Architecture
**Interview Style**: Focus on clean code, user experience considerations

#### Essential Problems
1. **Arrays & Sorting**
   - Merge Intervals (LeetCode 56) - Medium
   - Meeting Rooms II (LeetCode 253) - Medium
   - Maximum Subarray (LeetCode 53) - Easy

2. **Design Problems**
   - Design Hit Counter (LeetCode 362) - Medium
   - LRU Cache (LeetCode 146) - Medium
   - Design Twitter (LeetCode 355) - Medium

#### Apple-Specific Patterns
```python
# Pattern: iOS App State Management
class AppStateManager:
    def __init__(self):
        self.states = {}
        self.observers = []

    def set_state(self, key, value):
        old_value = self.states.get(key)
        self.states[key] = value
        self.notify_observers(key, old_value, value)

    def notify_observers(self, key, old_value, new_value):
        for observer in self.observers:
            observer.on_state_change(key, old_value, new_value)

# Pattern: User Interface Layout
def calculate_layout_constraints(views, container_size):
    """Calculate auto-layout constraints for UI elements."""
    constraints = []
    total_flexible_space = container_size

    # Calculate fixed sizes first
    for view in views:
        if view.get('fixed_size'):
            total_flexible_space -= view['fixed_size']

    # Distribute flexible space
    flexible_views = [v for v in views if not v.get('fixed_size')]
    if flexible_views:
        flexible_size = total_flexible_space / len(flexible_views)
        for view in flexible_views:
            view['calculated_size'] = flexible_size

    return views
```

---

### Netflix
**Focus Areas**: Arrays, Strings, System Design, Scalability
**Interview Style**: Focus on large-scale distributed systems

#### Essential Problems
1. **Recommendation Systems**
   - Top K Frequent Elements (LeetCode 347) - Medium
   - Design Search Autocomplete System (LeetCode 642) - Hard

2. **Video Streaming**
   - Design Video Sharing Platform - System Design
   - Rate Limiter - System Design

#### Netflix-Specific Patterns
```python
# Pattern: Content Recommendation
class RecommendationEngine:
    def __init__(self):
        self.user_preferences = {}
        self.content_features = {}

    def recommend_content(self, user_id, num_recommendations=10):
        """Recommend content based on user preferences."""
        user_prefs = self.user_preferences.get(user_id, {})

        scores = []
        for content_id, features in self.content_features.items():
            score = self.calculate_similarity(user_prefs, features)
            scores.append((content_id, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        return [content_id for content_id, _ in scores[:num_recommendations]]

    def calculate_similarity(self, user_prefs, content_features):
        """Calculate similarity score between user and content."""
        score = 0
        for feature, weight in content_features.items():
            if feature in user_prefs:
                score += user_prefs[feature] * weight
        return score

# Pattern: Video Quality Adaptation
def select_video_quality(bandwidth, device_type, user_preferences):
    """Select optimal video quality based on conditions."""
    quality_options = {
        'low': {'bitrate': 500, 'resolution': '480p'},
        'medium': {'bitrate': 1500, 'resolution': '720p'},
        'high': {'bitrate': 3000, 'resolution': '1080p'},
        'ultra': {'bitrate': 6000, 'resolution': '4K'}
    }

    # Filter by bandwidth
    suitable_qualities = []
    for quality, specs in quality_options.items():
        if specs['bitrate'] <= bandwidth * 0.8:  # 80% buffer
            suitable_qualities.append((quality, specs))

    if not suitable_qualities:
        return quality_options['low']

    # Consider device capabilities
    if device_type == 'mobile' and suitable_qualities:
        # Prefer medium quality for mobile to save battery
        mobile_preferred = [q for q in suitable_qualities if q[0] in ['low', 'medium']]
        if mobile_preferred:
            return mobile_preferred[-1][1]

    # Return highest suitable quality
    return suitable_qualities[-1][1]
```

---

### Google
**Focus Areas**: Algorithms, Data Structures, Math, System Design
**Interview Style**: Focus on algorithmic thinking and optimization

#### Essential Problems
1. **Search & Algorithms**
   - Search in Rotated Sorted Array (LeetCode 33) - Medium
   - Find Peak Element (LeetCode 162) - Medium
   - Word Ladder (LeetCode 127) - Hard

2. **Math & Logic**
   - Integer to Roman (LeetCode 12) - Medium
   - Pow(x, n) (LeetCode 50) - Medium
   - Median of Two Sorted Arrays (LeetCode 4) - Hard

#### Google-Specific Patterns
```python
# Pattern: Search Algorithm Optimization
class SearchEngine:
    def __init__(self):
        self.index = {}
        self.page_rank = {}

    def build_index(self, documents):
        """Build inverted index for search."""
        for doc_id, content in documents.items():
            words = content.lower().split()
            for word in words:
                if word not in self.index:
                    self.index[word] = []
                self.index[word].append(doc_id)

    def search(self, query, max_results=10):
        """Search for documents matching query."""
        words = query.lower().split()

        # Find documents containing all words
        if not words:
            return []

        result_sets = []
        for word in words:
            if word in self.index:
                result_sets.append(set(self.index[word]))

        if not result_sets:
            return []

        # Intersection of all sets
        common_docs = result_sets[0]
        for result_set in result_sets[1:]:
            common_docs = common_docs.intersection(result_set)

        # Sort by page rank
        ranked_results = sorted(
            common_docs,
            key=lambda doc: self.page_rank.get(doc, 0),
            reverse=True
        )

        return ranked_results[:max_results]

# Pattern: Map-Reduce Processing
def map_reduce_word_count(documents):
    """Count words across documents using map-reduce pattern."""

    # Map phase
    def map_function(doc_content):
        words = doc_content.lower().split()
        return [(word, 1) for word in words]

    # Reduce phase
    def reduce_function(word_counts):
        result = {}
        for word, count in word_counts:
            result[word] = result.get(word, 0) + count
        return result

    # Apply map-reduce
    mapped_results = []
    for doc in documents:
        mapped_results.extend(map_function(doc))

    return reduce_function(mapped_results)
```

---

## Big Tech Companies

### Microsoft
**Focus Areas**: Object-Oriented Design, Algorithms, System Integration
**Common Problems**: LRU Cache, Design Patterns, Windows-specific scenarios

```python
# Microsoft Pattern: Document Collaboration
class DocumentCollaborationSystem:
    def __init__(self):
        self.documents = {}
        self.active_sessions = {}

    def start_editing_session(self, doc_id, user_id):
        """Start collaborative editing session."""
        if doc_id not in self.active_sessions:
            self.active_sessions[doc_id] = []
        self.active_sessions[doc_id].append(user_id)

    def apply_operation(self, doc_id, operation, user_id):
        """Apply edit operation with conflict resolution."""
        if doc_id in self.documents:
            # Implement operational transformation here
            transformed_op = self.transform_operation(operation, doc_id)
            self.documents[doc_id].apply(transformed_op)
            self.broadcast_to_collaborators(doc_id, transformed_op, user_id)
```

### Tesla
**Focus Areas**: Real-time Systems, Optimization, Embedded Programming
**Common Problems**: Path planning, sensor data processing, optimization

```python
# Tesla Pattern: Autonomous Driving Path Planning
class PathPlanner:
    def __init__(self):
        self.obstacles = []
        self.traffic_rules = {}

    def plan_route(self, start, destination, constraints):
        """Plan optimal route considering traffic and obstacles."""
        # A* algorithm implementation for pathfinding
        open_set = [(0, start)]
        came_from = {}
        g_score = {start: 0}

        while open_set:
            current_f, current = heapq.heappop(open_set)

            if current == destination:
                return self.reconstruct_path(came_from, current)

            for neighbor in self.get_neighbors(current):
                if self.is_obstacle(neighbor):
                    continue

                tentative_g = g_score[current] + self.distance(current, neighbor)

                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + self.heuristic(neighbor, destination)
                    heapq.heappush(open_set, (f_score, neighbor))

        return None  # No path found
```

---

## Interview Preparation Strategy

### By Company Size

#### FAANG Preparation (6-8 months)
1. **Months 1-2**: Master fundamental data structures
2. **Months 3-4**: Advanced algorithms and dynamic programming
3. **Months 5-6**: System design and company-specific problems
4. **Months 7-8**: Mock interviews and final preparation

#### Startup Preparation (3-4 months)
1. **Month 1**: Core algorithms and data structures
2. **Month 2**: Product-focused problems
3. **Month 3**: System design basics
4. **Month 4**: Company research and cultural fit

### Problem Solving Framework

```python
def solve_interview_problem(problem_statement):
    """
    Universal framework for solving interview problems.
    """

    # Step 1: Understand the problem
    clarifying_questions = [
        "What are the input constraints?",
        "What should be returned?",
        "Are there edge cases to consider?",
        "What's the expected time/space complexity?"
    ]

    # Step 2: Plan the approach
    approaches = [
        "brute_force",  # Always start here
        "optimized",    # Then optimize
        "alternative"   # Consider alternatives
    ]

    # Step 3: Implement with communication
    def implement_with_explanation(approach):
        print(f"I'll implement the {approach} approach")
        print("Let me walk through my thinking...")
        # Implement while explaining

    # Step 4: Test with examples
    test_cases = [
        "normal_case",
        "edge_case",
        "corner_case"
    ]

    # Step 5: Analyze complexity
    complexity_analysis = {
        "time": "O(?)",
        "space": "O(?)",
        "explanation": "Because..."
    }

    return "solution_with_analysis"
```

This comprehensive guide provides company-specific problem patterns and preparation strategies for major tech companies. Focus on the companies you're targeting and practice their specific problem types.