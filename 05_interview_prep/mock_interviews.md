# Mock Interview Scenarios & Coding Challenges

## 🎯 Interview Preparation Framework

Our comprehensive mock interview system simulates real technical interviews across different company styles and difficulty levels. Each scenario includes structured evaluation criteria, follow-up questions, and performance feedback.

## 📋 Interview Categories

### 1. FAANG-Style Coding Interviews
### 2. System Design Interviews
### 3. Behavioral + Technical Combinations
### 4. Startup/Rapid-Fire Coding Sessions
### 5. Algorithm Design Interviews

---

## 💻 Category 1: FAANG-Style Coding Interviews

### Interview Scenario 1: Google-Style Array/String Problem

**Initial Problem**: Two Sum with Follow-ups
**Time Limit**: 45 minutes
**Difficulty Progression**: Easy → Medium → Hard

#### Phase 1: Basic Implementation (10 minutes)
```
Problem: Given an array of integers and a target, return indices of two numbers that add up to target.

Example:
Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1] (because nums[0] + nums[1] = 2 + 7 = 9)

Constraints:
- Exactly one solution exists
- Cannot use same element twice
```

**Expected Solution Progression**:
```python
# Initial Approach (Expected from candidate)
def two_sum_brute_force(nums, target):
    """
    Brute force approach - test all pairs
    Time: O(n²), Space: O(1)

    Interviewer Notes:
    - Look for: Clear logic, edge case consideration
    - Ask: "What's the time complexity? Can we do better?"
    """
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []

# Optimized Approach (Expected after hint)
def two_sum_optimal(nums, target):
    """
    Hash table approach for O(n) solution
    Time: O(n), Space: O(n)

    Interviewer Notes:
    - Look for: Hash table intuition, complement calculation
    - Evaluate: Code clarity, variable naming
    """
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []
```

**Evaluation Criteria (Phase 1)**:
- ✅ **Problem Understanding** (0-5 points): Asks clarifying questions, understands constraints
- ✅ **Initial Approach** (0-5 points): Starts with working solution, even if suboptimal
- ✅ **Code Quality** (0-5 points): Clean, readable code with good variable names
- ✅ **Testing Mindset** (0-5 points): Considers edge cases, walks through examples

#### Phase 2: Follow-up Questions (15 minutes)

**Follow-up 1**: "What if the array is sorted? Can you optimize further?"
```python
def two_sum_sorted(nums, target):
    """
    Two pointers approach for sorted array
    Time: O(n), Space: O(1)

    Interviewer Notes:
    - Look for: Two-pointer technique recognition
    - Challenge: "Prove this works correctly"
    """
    left, right = 0, len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return []
```

**Follow-up 2**: "What if we need to find all unique pairs that sum to target?"
```python
def two_sum_all_pairs(nums, target):
    """
    Find all unique pairs summing to target

    Interviewer Notes:
    - Look for: Duplicate handling strategy
    - Assess: Ability to extend solution to harder variant
    """
    nums.sort()  # Enable two-pointer approach
    result = []
    left, right = 0, len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            result.append([nums[left], nums[right]])

            # Skip duplicates
            while left < right and nums[left] == nums[left + 1]:
                left += 1
            while left < right and nums[right] == nums[right - 1]:
                right -= 1

            left += 1
            right -= 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return result
```

**Follow-up 3**: "Extend to Three Sum problem"
```python
def three_sum(nums):
    """
    Find all unique triplets that sum to zero

    Interviewer Notes:
    - Look for: Ability to extend two-pointer pattern
    - Challenge: "How would you optimize this further?"
    """
    nums.sort()
    result = []

    for i in range(len(nums) - 2):
        # Skip duplicates for first element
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

#### Phase 3: Communication & Optimization (20 minutes)

**Advanced Follow-up**: "Design a data structure that supports addNum() and findTwoSum(target)"
```python
class TwoSumDataStructure:
    """
    Design data structure for dynamic two sum queries

    Interviewer Notes:
    - Evaluate: System design thinking
    - Look for: Trade-off analysis between add/query operations
    """

    def __init__(self):
        self.nums = []
        self.is_sorted = True

    def add_num(self, num):
        """
        Add number to data structure
        Time: O(1) or O(n) depending on implementation choice
        """
        # Option 1: Always keep sorted (O(n) add, O(n) query)
        # Option 2: Lazy sorting (O(1) add, O(n log n) query)

        if self.is_sorted and self.nums and num < self.nums[-1]:
            self.is_sorted = False

        self.nums.append(num)

    def find_two_sum(self, target):
        """
        Find if any two numbers sum to target
        """
        if not self.is_sorted:
            self.nums.sort()
            self.is_sorted = True

        left, right = 0, len(self.nums) - 1

        while left < right:
            current_sum = self.nums[left] + self.nums[right]

            if current_sum == target:
                return True
            elif current_sum < target:
                left += 1
            else:
                right -= 1

        return False
```

**Evaluation Criteria (Complete Interview)**:
- **Problem Solving Approach** (0-10 points): Systematic thinking, breaks down problem
- **Code Implementation** (0-10 points): Correct, clean, efficient code
- **Optimization Skills** (0-10 points): Recognizes improvements, implements optimizations
- **Communication** (0-10 points): Explains thinking clearly, asks good questions
- **Follow-up Handling** (0-10 points): Adapts to new requirements effectively

### Interview Scenario 2: Amazon-Style Tree/Graph Problem

**Initial Problem**: Binary Tree Level Order Traversal
**Time Limit**: 45 minutes
**Focus**: Tree traversal patterns and BFS applications

#### Phase 1: Basic Implementation (15 minutes)
```
Problem: Given a binary tree, return level order traversal as list of lists.

Example:
    3
   / \
  9  20
    /  \
   15   7

Output: [[3], [9, 20], [15, 7]]
```

**Expected Solution**:
```python
from collections import deque

def level_order(root):
    """
    BFS approach using queue
    Time: O(n), Space: O(w) where w is maximum width

    Interviewer Notes:
    - Look for: BFS understanding, queue usage
    - Ask: "How would you do this without a queue?"
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        level_values = []

        for _ in range(level_size):
            node = queue.popleft()
            level_values.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level_values)

    return result

# Alternative: Recursive DFS approach
def level_order_dfs(root):
    """
    DFS approach with level tracking

    Interviewer Notes:
    - Look for: Creative thinking, recursion mastery
    - Evaluate: Ability to solve same problem differently
    """
    result = []

    def dfs(node, level):
        if not node:
            return

        # Ensure we have enough levels in result
        if len(result) <= level:
            result.append([])

        result[level].append(node.val)

        dfs(node.left, level + 1)
        dfs(node.right, level + 1)

    dfs(root, 0)
    return result
```

#### Phase 2: Follow-up Challenges (30 minutes)

**Follow-up 1**: "Return level order traversal from bottom to top"
```python
def level_order_bottom(root):
    """
    Bottom-up level order traversal

    Interviewer Notes:
    - Look for: Simple modification to existing solution
    - Ask: "What if we need right-to-left traversal?"
    """
    result = level_order(root)
    return result[::-1]  # Simply reverse the result
```

**Follow-up 2**: "Zigzag level order traversal (left-right, then right-left alternating)"
```python
def zigzag_level_order(root):
    """
    Zigzag traversal pattern

    Interviewer Notes:
    - Evaluate: Pattern recognition, modification skills
    - Challenge: "Can you do this without reversing lists?"
    """
    if not root:
        return []

    result = []
    queue = deque([root])
    left_to_right = True

    while queue:
        level_size = len(queue)
        level_values = []

        for _ in range(level_size):
            node = queue.popleft()
            level_values.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        if not left_to_right:
            level_values.reverse()

        result.append(level_values)
        left_to_right = not left_to_right

    return result
```

**Follow-up 3**: "Find the minimum depth of the binary tree"
```python
def min_depth(root):
    """
    Minimum depth using BFS (optimal for this problem)

    Interviewer Notes:
    - Look for: Early termination optimization
    - Discuss: Why BFS is better than DFS for this problem
    """
    if not root:
        return 0

    queue = deque([(root, 1)])

    while queue:
        node, depth = queue.popleft()

        # Found first leaf node - minimum depth
        if not node.left and not node.right:
            return depth

        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))

    return 0
```

### Interview Scenario 3: Facebook-Style Dynamic Programming

**Initial Problem**: House Robber with Variations
**Time Limit**: 50 minutes
**Focus**: DP pattern recognition and optimization

#### Phase 1: Basic DP Problem (15 minutes)
```
Problem: You are a robber planning to rob houses along a street. Adjacent houses have security systems that will alert police if two adjacent houses are robbed on the same night.

Given array representing amount of money in each house, determine maximum amount you can rob without alerting police.

Example:
Input: [2, 7, 9, 3, 1]
Output: 12 (rob houses 0, 2, 4: 2 + 9 + 1 = 12)
```

**Expected Solution Progression**:
```python
# Step 1: Recursive approach with explanation
def rob_recursive(nums):
    """
    Recursive approach - helps understand problem structure
    Time: O(2^n), Space: O(n)

    Interviewer Notes:
    - Look for: Problem breakdown, recurrence relation
    - Ask: "What's the recurrence relation here?"
    """
    def rob_from(index):
        if index >= len(nums):
            return 0

        # Two choices: rob this house or skip it
        rob_current = nums[index] + rob_from(index + 2)
        skip_current = rob_from(index + 1)

        return max(rob_current, skip_current)

    return rob_from(0)

# Step 2: Memoized recursion
def rob_memoized(nums):
    """
    Add memoization to avoid recomputation
    Time: O(n), Space: O(n)
    """
    memo = {}

    def rob_from(index):
        if index >= len(nums):
            return 0

        if index in memo:
            return memo[index]

        rob_current = nums[index] + rob_from(index + 2)
        skip_current = rob_from(index + 1)

        memo[index] = max(rob_current, skip_current)
        return memo[index]

    return rob_from(0)

# Step 3: Bottom-up DP
def rob_dp(nums):
    """
    Bottom-up dynamic programming
    Time: O(n), Space: O(n)

    Interviewer Notes:
    - Look for: DP table understanding
    - Ask: "Can we optimize space further?"
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]

    dp = [0] * len(nums)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])

    for i in range(2, len(nums)):
        dp[i] = max(dp[i-1], dp[i-2] + nums[i])

    return dp[-1]

# Step 4: Space-optimized DP
def rob_optimized(nums):
    """
    Space-optimized version
    Time: O(n), Space: O(1)

    Interviewer Notes:
    - Look for: Space optimization insight
    - Evaluate: Understanding of what state is actually needed
    """
    if not nums:
        return 0

    prev2 = 0  # dp[i-2]
    prev1 = 0  # dp[i-1]

    for num in nums:
        current = max(prev1, prev2 + num)
        prev2 = prev1
        prev1 = current

    return prev1
```

#### Phase 2: Advanced Variations (35 minutes)

**Follow-up 1**: "Houses are arranged in a circle"
```python
def rob_circular(nums):
    """
    Houses in circle - first and last are adjacent

    Interviewer Notes:
    - Look for: Problem decomposition
    - Challenge: "How does the circular constraint change the problem?"
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return max(nums)

    # Two scenarios: rob first house or rob last house
    # If rob first, can't rob last
    # If rob last, can't rob first

    def rob_linear(houses):
        prev2 = prev1 = 0
        for num in houses:
            current = max(prev1, prev2 + num)
            prev2, prev1 = prev1, current
        return prev1

    # Case 1: Rob first house, exclude last
    rob_first = nums[0] + rob_linear(nums[2:-1])

    # Case 2: Don't rob first house, can consider last
    rob_without_first = rob_linear(nums[1:])

    return max(rob_first, rob_without_first)
```

**Follow-up 2**: "Houses are arranged in a binary tree"
```python
def rob_tree(root):
    """
    Rob houses arranged in binary tree
    Cannot rob directly connected nodes

    Interviewer Notes:
    - Evaluate: Tree DP understanding
    - Look for: State definition with multiple choices
    """
    def rob_subtree(node):
        if not node:
            return [0, 0]  # [rob_node, skip_node]

        left = rob_subtree(node.left)
        right = rob_subtree(node.right)

        # If we rob current node, can't rob children
        rob_current = node.val + left[1] + right[1]

        # If we skip current node, take max from children
        skip_current = max(left) + max(right)

        return [rob_current, skip_current]

    return max(rob_subtree(root))
```

**Follow-up 3**: "What if some houses have alarms with different probabilities?"
```python
def rob_with_probability(houses, alarm_probs, max_risk=0.5):
    """
    Advanced version with risk calculation

    Interviewer Notes:
    - Assess: Ability to handle complex constraints
    - Look for: Mathematical modeling skills
    """
    n = len(houses)
    if n == 0:
        return 0

    # dp[i][j] = max money robbing first i houses with risk j
    # This becomes a knapsack-like problem

    # For simplicity, discretize risk levels
    risk_levels = 100  # 0.01 increments
    dp = [[-1] * (risk_levels + 1) for _ in range(n + 1)]

    def solve(index, current_risk):
        if index >= n:
            return 0 if current_risk <= max_risk * 100 else -float('inf')

        if dp[index][int(current_risk)] != -1:
            return dp[index][int(current_risk)]

        # Skip current house
        skip = solve(index + 1, current_risk)

        # Rob current house
        new_risk = current_risk + alarm_probs[index] * 100
        rob = houses[index] + solve(index + 1, new_risk)

        dp[index][int(current_risk)] = max(skip, rob)
        return dp[index][int(current_risk)]

    return solve(0, 0)
```

---

## 🏗️ Category 2: System Design Interviews

### System Design Scenario 1: Design a URL Shortener

**Time Limit**: 60 minutes
**Focus**: Scalability, data modeling, API design

#### Phase 1: Requirements Gathering (10 minutes)

**Questions to Guide Candidate**:
```
Functional Requirements:
- Shorten long URLs to short URLs
- Redirect short URLs to original URLs
- Custom aliases (optional)
- Expiration dates (optional)
- Analytics (click tracking)

Non-Functional Requirements:
- Scale: 100:1 read/write ratio
- Latency: <100ms for redirects
- Availability: 99.9%
- URL should not be guessable
```

**Expected Clarifications from Candidate**:
- What's the expected traffic volume?
- How long should URLs be stored?
- Do we need user accounts?
- What analytics are required?

#### Phase 2: High-Level Design (15 minutes)

**Expected Components**:
```python
class URLShortenerDesign:
    """
    High-level system design for URL shortener

    Interviewer Notes:
    - Look for: Component identification, data flow understanding
    - Evaluate: System thinking, scalability awareness
    """

    def __init__(self):
        self.components = {
            "load_balancer": "Distribute incoming requests",
            "web_servers": "Handle HTTP requests",
            "application_servers": "Business logic",
            "database": "Store URL mappings",
            "cache": "Fast URL lookups",
            "analytics_service": "Click tracking",
            "cleanup_service": "Remove expired URLs"
        }

    def api_design(self):
        """
        REST API endpoints

        POST /api/v1/shorten
        {
            "original_url": "https://example.com/very/long/url",
            "custom_alias": "my-link",  // optional
            "expiration": "2024-12-31"  // optional
        }

        Response:
        {
            "short_url": "https://short.ly/abc123",
            "expiration": "2024-12-31",
            "created_at": "2024-01-01T00:00:00Z"
        }

        GET /abc123
        -> Redirect 302 to original URL

        GET /api/v1/analytics/abc123
        {
            "clicks": 1500,
            "unique_clicks": 800,
            "click_timeline": [...],
            "geo_distribution": {...}
        }
        """
        pass
```

#### Phase 3: Deep Dive - Database Design (15 minutes)

**Expected Schema Discussion**:
```sql
-- URLs table
CREATE TABLE urls (
    short_code VARCHAR(10) PRIMARY KEY,
    original_url TEXT NOT NULL,
    user_id BIGINT,
    created_at TIMESTAMP DEFAULT NOW(),
    expires_at TIMESTAMP,
    click_count BIGINT DEFAULT 0,
    INDEX idx_user_id (user_id),
    INDEX idx_expires_at (expires_at)
);

-- Analytics table (for detailed tracking)
CREATE TABLE clicks (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    short_code VARCHAR(10),
    clicked_at TIMESTAMP DEFAULT NOW(),
    ip_address VARCHAR(45),
    user_agent TEXT,
    referrer TEXT,
    country VARCHAR(2),
    INDEX idx_short_code_time (short_code, clicked_at)
);

-- Users table (if user accounts needed)
CREATE TABLE users (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW()
);
```

**Database Scaling Considerations**:
```python
class DatabaseScaling:
    """
    Database scaling strategies

    Interviewer Notes:
    - Look for: Understanding of scaling bottlenecks
    - Ask: "How would you handle 1B URLs?"
    """

    def sharding_strategy(self):
        """
        Horizontal partitioning approaches:

        1. Hash-based sharding on short_code
        2. Range-based sharding (by creation date)
        3. Directory-based sharding

        Trade-offs:
        - Hash: Even distribution, but difficult rebalancing
        - Range: Easy rebalancing, but hotspots possible
        - Directory: Flexible, but extra lookup layer
        """
        pass

    def replication_strategy(self):
        """
        Read replicas for heavy read workload

        Master-slave setup:
        - Master: Handle writes (URL creation)
        - Slaves: Handle reads (URL redirects)
        - Geographic distribution for global latency
        """
        pass
```

#### Phase 4: Algorithm Design - URL Encoding (20 minutes)

**Base62 Encoding Approach**:
```python
class URLEncoder:
    """
    URL encoding algorithms

    Interviewer Notes:
    - Evaluate: Algorithm design skills
    - Look for: Trade-off analysis between approaches
    """

    def __init__(self):
        self.base62_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        self.base = len(self.base62_chars)

    def encode_counter_based(self, counter):
        """
        Approach 1: Counter-based encoding

        Pros: Guaranteed unique, short codes
        Cons: Predictable, requires centralized counter

        Time: O(log n)
        Space: O(1)
        """
        if counter == 0:
            return self.base62_chars[0]

        result = []
        while counter:
            result.append(self.base62_chars[counter % self.base])
            counter //= self.base

        return ''.join(reversed(result))

    def decode_counter_based(self, short_code):
        """Decode base62 string back to counter value"""
        result = 0
        for char in short_code:
            result = result * self.base + self.base62_chars.index(char)
        return result

    def encode_hash_based(self, original_url):
        """
        Approach 2: Hash-based encoding

        Pros: No central counter needed, distributed generation
        Cons: Collision possible, need collision resolution
        """
        import hashlib

        # Use MD5/SHA for simplicity (production would use better hash)
        hash_value = hashlib.md5(original_url.encode()).hexdigest()

        # Take first 7 characters and convert to base62
        int_value = int(hash_value[:7], 16)
        return self.encode_counter_based(int_value)

    def encode_random_based(self, length=7):
        """
        Approach 3: Random generation

        Pros: Non-predictable, no central counter
        Cons: Collision possible, need uniqueness check
        """
        import random

        return ''.join(random.choices(self.base62_chars, k=length))

class CollisionResolution:
    """
    Handling collisions in hash/random-based approaches
    """

    def __init__(self, db_connection):
        self.db = db_connection
        self.encoder = URLEncoder()

    def generate_unique_code(self, original_url, max_attempts=5):
        """
        Generate unique short code with collision handling

        Interviewer Notes:
        - Look for: Practical problem-solving
        - Ask: "How would you minimize collision probability?"
        """
        for attempt in range(max_attempts):
            if attempt == 0:
                # Try hash-based first
                short_code = self.encoder.encode_hash_based(original_url)
            else:
                # Fall back to random generation
                short_code = self.encoder.encode_random_based()

            # Check uniqueness in database
            if not self.db.exists(short_code):
                return short_code

        # If all attempts fail, use timestamp-based approach
        import time
        timestamp = int(time.time() * 1000)  # milliseconds
        return self.encoder.encode_counter_based(timestamp)
```

**Evaluation Framework for System Design**:
```python
class SystemDesignEvaluation:
    """
    Structured evaluation criteria for system design interviews
    """

    def evaluate_candidate(self, interview_responses):
        """
        Scoring framework (total 100 points)
        """
        criteria = {
            "requirements_gathering": {
                "weight": 15,
                "description": "Asks relevant questions, clarifies ambiguities",
                "levels": {
                    "excellent": "Asks insightful questions, considers edge cases",
                    "good": "Asks basic clarifying questions",
                    "needs_improvement": "Accepts problem statement without questions"
                }
            },
            "high_level_design": {
                "weight": 20,
                "description": "Identifies major components and their interactions",
                "levels": {
                    "excellent": "Clear component diagram, well-defined interfaces",
                    "good": "Identifies most components, some relationships unclear",
                    "needs_improvement": "Missing key components or relationships"
                }
            },
            "scalability": {
                "weight": 25,
                "description": "Addresses scaling challenges and bottlenecks",
                "levels": {
                    "excellent": "Identifies bottlenecks, proposes multiple scaling solutions",
                    "good": "Aware of scaling issues, proposes some solutions",
                    "needs_improvement": "Limited understanding of scaling challenges"
                }
            },
            "database_design": {
                "weight": 20,
                "description": "Appropriate schema and data modeling",
                "levels": {
                    "excellent": "Optimal schema, considers indexing and partitioning",
                    "good": "Reasonable schema, some optimization considerations",
                    "needs_improvement": "Basic schema, limited optimization thought"
                }
            },
            "algorithm_design": {
                "weight": 10,
                "description": "Efficient algorithms for core operations",
                "levels": {
                    "excellent": "Multiple approaches, analyzes trade-offs",
                    "good": "Solid approach, understands complexity",
                    "needs_improvement": "Basic approach, limited analysis"
                }
            },
            "communication": {
                "weight": 10,
                "description": "Clear explanation and collaboration",
                "levels": {
                    "excellent": "Clear, structured communication, open to feedback",
                    "good": "Generally clear, some minor communication issues",
                    "needs_improvement": "Unclear explanations, difficult to follow"
                }
            }
        }

        return criteria
```

---

## 🔄 Category 3: Behavioral + Technical Combinations

### Scenario 1: Leadership + Debugging Challenge

**Setup**: "Tell me about a time you had to debug a critical production issue while leading a team. Then we'll simulate a debugging scenario."

#### Behavioral Component (15 minutes)
**STAR Framework Evaluation**:
- **Situation**: Clear context of the production issue
- **Task**: Leadership responsibilities during crisis
- **Action**: Specific steps taken to debug and coordinate team
- **Result**: Resolution and lessons learned

**Follow-up Questions**:
- "How did you prioritize tasks during the crisis?"
- "What communication strategies did you use?"
- "How did you prevent similar issues in the future?"

#### Technical Component (30 minutes)
**Debugging Scenario**: Memory Leak in Production Web Server

```python
class ProductionDebuggingScenario:
    """
    Simulated debugging challenge

    Scenario: Web server memory usage growing continuously
    Symptoms: Response times increasing, eventual OOM crashes
    Goal: Identify root cause and propose solution
    """

    def __init__(self):
        self.symptoms = [
            "Memory usage grows 50MB/hour",
            "Response times increased from 100ms to 2s",
            "GC frequency increased 10x",
            "No obvious memory leaks in heap dumps",
            "Issue started after recent deployment"
        ]

        self.evidence = {
            "heap_dump": "No obvious large objects",
            "gc_logs": "Frequent minor GCs, occasional full GCs",
            "thread_dump": "Many threads in WAITING state",
            "recent_changes": "Added caching layer and async processing"
        }

    def debug_session(self):
        """
        Guided debugging session

        Interviewer Notes:
        - Present symptoms gradually
        - Look for systematic debugging approach
        - Evaluate hypothesis formation and testing
        """
        return {
            "step_1": "What's your first hypothesis?",
            "step_2": "What tools would you use to investigate?",
            "step_3": "Given this evidence, what's your next step?",
            "step_4": "How would you verify your hypothesis?",
            "step_5": "What's your remediation plan?"
        }

# Expected debugging approach
class DebuggingApproach:
    """
    Systematic debugging methodology

    Interviewer Notes:
    - Look for: Structured thinking, hypothesis-driven approach
    - Evaluate: Knowledge of debugging tools and techniques
    """

    def systematic_approach(self):
        """
        Expected debugging steps:

        1. Gather information
           - Timeline of issue
           - Recent changes
           - Environmental factors

        2. Form hypotheses
           - Memory leak in new code
           - Cache not expiring entries
           - Thread pool growing unbounded

        3. Test hypotheses
           - Profile memory usage
           - Analyze heap dumps
           - Monitor thread pools

        4. Implement fix
           - Quick mitigation (restart, rollback)
           - Permanent solution
           - Monitoring improvements

        5. Post-mortem
           - Root cause analysis
           - Prevention strategies
           - Process improvements
        """
        pass

# Sample code with intentional issue
class CachingService:
    """
    Example code with memory leak for debugging exercise
    """

    def __init__(self):
        self.cache = {}
        self.request_handlers = {}

    def handle_request(self, request_id, user_data):
        """
        Bug: Creates new handler for each request without cleanup
        Expected candidate to identify this as potential leak source
        """
        # Memory leak: handlers accumulate over time
        handler = RequestHandler(request_id, user_data)
        self.request_handlers[request_id] = handler

        result = handler.process()

        # BUG: Never removes completed handlers
        # Should have: del self.request_handlers[request_id]

        return result

    def cache_result(self, key, value):
        """
        Bug: No TTL or size limit on cache
        """
        # Memory leak: cache grows unbounded
        self.cache[key] = {
            'value': value,
            'timestamp': time.time(),
            'access_count': 0
            # Missing: expiration logic
        }

class RequestHandler:
    def __init__(self, request_id, user_data):
        self.request_id = request_id
        self.user_data = user_data
        self.large_buffer = [0] * 10000  # Simulates memory usage

    def process(self):
        # Simulate processing
        return f"Processed {self.request_id}"
```

### Scenario 2: Project Management + Algorithm Design

**Setup**: "Describe a time you managed a complex technical project. Then design an algorithm for resource allocation."

#### Behavioral Component (15 minutes)
**Key Areas to Explore**:
- Project planning and timeline estimation
- Risk management and mitigation
- Stakeholder communication
- Team coordination and conflict resolution
- Technical decision-making process

#### Technical Component (30 minutes)
**Algorithm Challenge**: Optimal Resource Allocation

```python
class ResourceAllocationProblem:
    """
    Design algorithm for optimal resource allocation

    Problem: Given N projects and M engineers with different skills,
    allocate engineers to projects to maximize overall project value

    Constraints:
    - Each engineer has skill levels in different areas
    - Each project requires specific skills and has a deadline
    - Engineers can work on multiple projects but with reduced efficiency
    - Some projects have dependencies

    Interviewer Notes:
    - Look for: Problem decomposition, optimization thinking
    - Evaluate: Balancing theoretical and practical considerations
    """

    def __init__(self):
        self.projects = []
        self.engineers = []
        self.skill_types = ['backend', 'frontend', 'devops', 'ml', 'mobile']

    def model_problem(self):
        """
        Expected modeling approach:

        1. Define data structures
        2. Identify constraints
        3. Define objective function
        4. Choose algorithm approach
        """
        pass

class Project:
    def __init__(self, id, name, value, deadline, skill_requirements, dependencies=None):
        self.id = id
        self.name = name
        self.value = value  # Business value of completing project
        self.deadline = deadline
        self.skill_requirements = skill_requirements  # {skill: hours_needed}
        self.dependencies = dependencies or []  # List of project IDs

class Engineer:
    def __init__(self, id, name, skills, max_hours_per_week=40):
        self.id = id
        self.name = name
        self.skills = skills  # {skill: proficiency_level (1-10)}
        self.max_hours = max_hours_per_week
        self.current_allocation = {}  # {project_id: hours_allocated}

class ResourceAllocator:
    """
    Algorithm for resource allocation optimization

    Expected approaches (candidates should discuss trade-offs):
    1. Greedy approach (simple, fast, suboptimal)
    2. Linear programming (optimal, requires LP solver)
    3. Genetic algorithm (good for complex constraints)
    4. Constraint satisfaction (handles dependencies well)
    """

    def __init__(self, projects, engineers):
        self.projects = projects
        self.engineers = engineers

    def greedy_allocation(self):
        """
        Greedy approach: Prioritize high-value projects

        Time: O(P * E * log P) where P=projects, E=engineers
        Space: O(P * E)

        Interviewer Notes:
        - Look for: Algorithm explanation, complexity analysis
        - Ask: "What are the limitations of this approach?"
        """
        # Sort projects by value/deadline ratio
        sorted_projects = sorted(self.projects,
                               key=lambda p: p.value / max(1, p.deadline),
                               reverse=True)

        allocation = {}  # {(engineer_id, project_id): hours}

        for project in sorted_projects:
            if not self._can_complete_project(project, allocation):
                continue

            # Find best engineers for this project
            project_allocation = self._allocate_engineers_to_project(project, allocation)
            allocation.update(project_allocation)

        return allocation

    def _can_complete_project(self, project, current_allocation):
        """Check if project can be completed given current allocation"""
        # Check dependencies
        for dep_id in project.dependencies:
            if not self._is_project_allocated(dep_id, current_allocation):
                return False

        # Check if enough skilled engineers available
        available_capacity = self._calculate_available_capacity(current_allocation)

        for skill, hours_needed in project.skill_requirements.items():
            available_hours = sum(
                engineer.max_hours * engineer.skills.get(skill, 0) / 10
                for engineer in self.engineers
                if engineer.id in available_capacity
            )

            if available_hours < hours_needed:
                return False

        return True

    def linear_programming_approach(self):
        """
        LP formulation for optimal allocation

        Variables: x[e][p] = hours engineer e works on project p

        Objective: Maximize Σ(project_value * completion_indicator)

        Constraints:
        - Σ(x[e][p] for all p) ≤ engineer_max_hours[e]
        - Σ(x[e][p] * skill_level[e][s] for all e) ≥ project_requirement[p][s]
        - Dependency constraints

        Interviewer Notes:
        - Look for: Mathematical modeling skills
        - Discuss: When to use LP vs heuristics
        """
        pass

    def constraint_satisfaction_approach(self):
        """
        CSP approach with backtracking

        Variables: Engineer assignments to projects
        Domain: Possible hour allocations
        Constraints: Skill requirements, time limits, dependencies

        Interviewer Notes:
        - Evaluate: Understanding of CSP concepts
        - Ask: "How would you handle dynamic changes to requirements?"
        """
        pass

# Expected discussion of trade-offs
class AlgorithmComparison:
    """
    Trade-off analysis between different approaches

    Interviewer Notes:
    - Look for: Practical considerations beyond theoretical optimality
    - Evaluate: Systems thinking and real-world constraints
    """

    def compare_approaches(self):
        return {
            "greedy": {
                "pros": ["Fast", "Simple to implement", "Good enough for many cases"],
                "cons": ["Suboptimal", "Doesn't handle complex dependencies well"],
                "use_when": "Simple projects, time-critical decisions"
            },
            "linear_programming": {
                "pros": ["Optimal solution", "Handles constraints well"],
                "cons": ["Complex setup", "May not scale", "Hard to modify"],
                "use_when": "Critical allocations, stable requirements"
            },
            "genetic_algorithm": {
                "pros": ["Good for complex constraints", "Finds good solutions"],
                "cons": ["No optimality guarantee", "Parameter tuning needed"],
                "use_when": "Complex multi-objective optimization"
            },
            "constraint_satisfaction": {
                "pros": ["Natural constraint modeling", "Incremental updates"],
                "cons": ["Can be slow", "May not find optimal solution"],
                "use_when": "Complex dependencies, changing requirements"
            }
        }
```

---

## ⚡ Category 4: Startup/Rapid-Fire Coding Sessions

### Scenario 1: Product Feature Implementation

**Context**: "You're at a startup and need to quickly implement a trending hashtag feature for a social media app. You have 30 minutes to build a working prototype."

**Time Pressure Simulation**: Emphasize speed and practical solutions over perfect optimization.

```python
class TrendingHashtags:
    """
    Rapid prototype for trending hashtag detection

    Interviewer Notes:
    - Look for: Quick problem-solving, practical trade-offs
    - Evaluate: Code under pressure, feature completeness
    """

    def __init__(self, time_window_minutes=60):
        self.time_window = time_window_minutes * 60  # Convert to seconds
        self.hashtag_counts = {}  # {hashtag: [(timestamp, count), ...]}

    def add_post(self, post_text, timestamp):
        """
        Process new post and extract hashtags

        Expected approach: Quick regex, simple counting
        """
        import re

        hashtags = re.findall(r'#(\w+)', post_text.lower())

        for hashtag in hashtags:
            if hashtag not in self.hashtag_counts:
                self.hashtag_counts[hashtag] = []

            self.hashtag_counts[hashtag].append((timestamp, 1))

            # Quick cleanup (remove old entries)
            cutoff = timestamp - self.time_window
            self.hashtag_counts[hashtag] = [
                (ts, count) for ts, count in self.hashtag_counts[hashtag]
                if ts > cutoff
            ]

    def get_trending(self, top_k=10):
        """
        Get top trending hashtags

        Expected: Simple sum, no complex algorithms needed for MVP
        """
        current_time = time.time()
        cutoff = current_time - self.time_window

        trending = {}
        for hashtag, entries in self.hashtag_counts.items():
            recent_count = sum(count for ts, count in entries if ts > cutoff)
            if recent_count > 0:
                trending[hashtag] = recent_count

        # Sort and return top k
        sorted_hashtags = sorted(trending.items(), key=lambda x: x[1], reverse=True)
        return sorted_hashtags[:top_k]

# Quick API implementation
from flask import Flask, request, jsonify
import time

app = Flask(__name__)
trending_tracker = TrendingHashtags()

@app.route('/post', methods=['POST'])
def add_post():
    """
    API endpoint for adding posts

    Expected: Minimal error handling for MVP
    """
    data = request.json
    post_text = data.get('text', '')
    timestamp = data.get('timestamp', time.time())

    trending_tracker.add_post(post_text, timestamp)
    return jsonify({"status": "success"})

@app.route('/trending', methods=['GET'])
def get_trending():
    """Get current trending hashtags"""
    top_k = request.args.get('limit', 10, type=int)
    trends = trending_tracker.get_trending(top_k)

    return jsonify({
        "trending": [{"hashtag": tag, "count": count} for tag, count in trends]
    })

# Quick test
def quick_test():
    """
    Rapid testing - verify basic functionality

    Interviewer Notes:
    - Look for: Testing mindset even under time pressure
    - Evaluate: Ability to validate solution quickly
    """
    tracker = TrendingHashtags(time_window_minutes=5)

    # Simulate posts
    base_time = time.time()
    posts = [
        ("Just had the best #coffee ever! #morning", base_time),
        ("Love this #coffee shop downtown #coffee", base_time + 60),
        ("New #startup idea brewing #coffee #tech", base_time + 120),
        ("Old post about #tea", base_time - 400)  # Should be filtered out
    ]

    for post, timestamp in posts:
        tracker.add_post(post, timestamp)

    trending = tracker.get_trending()
    print("Trending hashtags:", trending)

    # Expected: #coffee should be top with count 3
    assert trending[0][0] == 'coffee'
    assert trending[0][1] == 3
    print("Basic test passed!")

if __name__ == '__main__':
    quick_test()
    app.run(debug=True)
```

**Evaluation Criteria for Rapid Coding**:
- **Speed**: Completed working solution within time limit
- **Functionality**: Core features work as expected
- **Code Quality**: Readable despite time pressure
- **Testing**: Basic validation of solution
- **Trade-off Awareness**: Acknowledges shortcuts taken

### Scenario 2: Bug Fix Under Pressure

**Context**: "Production issue reported - user uploads are failing. You have 20 minutes to identify and fix the bug."

```python
class FileUploadService:
    """
    Buggy file upload service for debugging exercise

    Bugs intentionally planted:
    1. Path traversal vulnerability
    2. Memory leak in large file handling
    3. Race condition in concurrent uploads

    Interviewer Notes:
    - Present symptoms gradually
    - Look for systematic debugging approach
    - Evaluate security awareness
    """

    def __init__(self, upload_dir="/uploads"):
        self.upload_dir = upload_dir
        self.active_uploads = {}  # Bug: never cleaned up

    def upload_file(self, filename, file_data, user_id):
        """
        Upload file with multiple bugs
        """
        try:
            # Bug 1: Path traversal vulnerability
            file_path = os.path.join(self.upload_dir, filename)  # Should sanitize filename

            # Bug 2: Memory issues with large files
            upload_id = f"{user_id}_{time.time()}"
            self.active_uploads[upload_id] = {
                'data': file_data,  # Stores entire file in memory
                'start_time': time.time()
            }

            # Bug 3: Race condition
            if os.path.exists(file_path):
                # Multiple threads could pass this check simultaneously
                time.sleep(0.1)  # Simulate processing time
                if os.path.exists(file_path):
                    raise Exception("File already exists")

            with open(file_path, 'wb') as f:
                f.write(file_data)

            # Bug: Never removes from active_uploads (memory leak)
            return {"status": "success", "path": file_path}

        except Exception as e:
            return {"status": "error", "message": str(e)}

# Expected debugging process
class DebugSession:
    """
    Guided debugging session

    Present these symptoms:
    1. "Users reporting upload failures"
    2. "Server memory usage growing"
    3. "Occasional 'file exists' errors"
    4. "Security team found suspicious file paths"
    """

    def investigate_logs(self):
        """
        Sample log entries to guide investigation
        """
        return [
            "ERROR: File '../../../etc/passwd' upload blocked",
            "WARNING: Upload memory usage: 2.3GB",
            "ERROR: File 'document.pdf' already exists",
            "INFO: Active uploads: 1,247 entries"
        ]

    def expected_fixes(self):
        """
        Expected fixes candidate should identify
        """
        return {
            "path_traversal": "Sanitize filename, check for directory traversal",
            "memory_leak": "Clean up active_uploads dict, stream large files",
            "race_condition": "Use atomic file operations or locking",
            "monitoring": "Add metrics for upload success/failure rates"
        }

# Fixed version (expected solution)
class FixedFileUploadService:
    """
    Corrected version with security and performance fixes
    """

    def __init__(self, upload_dir="/uploads", max_file_size=10*1024*1024):
        self.upload_dir = upload_dir
        self.max_file_size = max_file_size
        self.active_uploads = {}
        self._cleanup_interval = 300  # 5 minutes

    def upload_file(self, filename, file_data, user_id):
        """
        Secure file upload implementation
        """
        try:
            # Fix 1: Sanitize filename
            safe_filename = self._sanitize_filename(filename)
            file_path = os.path.join(self.upload_dir, safe_filename)

            # Fix 2: Check file size
            if len(file_data) > self.max_file_size:
                return {"status": "error", "message": "File too large"}

            # Fix 3: Atomic file creation
            temp_path = file_path + ".tmp"
            unique_path = self._get_unique_path(file_path)

            with open(temp_path, 'wb') as f:
                f.write(file_data)

            os.rename(temp_path, unique_path)

            # Fix 4: Cleanup tracking (don't store full file data)
            upload_id = f"{user_id}_{time.time()}"
            self.active_uploads[upload_id] = {
                'path': unique_path,
                'start_time': time.time(),
                'size': len(file_data)
            }

            # Cleanup old entries
            self._cleanup_old_uploads()

            return {"status": "success", "path": unique_path}

        except Exception as e:
            return {"status": "error", "message": str(e)}

    def _sanitize_filename(self, filename):
        """Remove directory traversal attempts"""
        import re
        # Remove path separators and relative path components
        safe_name = re.sub(r'[/\\\.]+', '_', filename)
        return safe_name[:255]  # Limit length

    def _get_unique_path(self, file_path):
        """Generate unique filename if file exists"""
        if not os.path.exists(file_path):
            return file_path

        base, ext = os.path.splitext(file_path)
        counter = 1

        while True:
            new_path = f"{base}_{counter}{ext}"
            if not os.path.exists(new_path):
                return new_path
            counter += 1

    def _cleanup_old_uploads(self):
        """Remove old upload tracking entries"""
        cutoff = time.time() - self._cleanup_interval

        old_uploads = [
            upload_id for upload_id, info in self.active_uploads.items()
            if info['start_time'] < cutoff
        ]

        for upload_id in old_uploads:
            del self.active_uploads[upload_id]
```

---

## 📊 Comprehensive Evaluation Framework

### Scoring Matrix for All Interview Types

```python
class InterviewEvaluationSystem:
    """
    Comprehensive evaluation framework for technical interviews
    Adaptable to different interview types and company standards
    """

    def __init__(self):
        self.evaluation_criteria = {
            "coding_interviews": {
                "problem_solving": {
                    "weight": 25,
                    "subcriteria": {
                        "approach": "Systematic problem breakdown",
                        "edge_cases": "Identifies and handles edge cases",
                        "optimization": "Recognizes optimization opportunities"
                    }
                },
                "code_quality": {
                    "weight": 25,
                    "subcriteria": {
                        "correctness": "Code produces correct output",
                        "readability": "Clean, well-structured code",
                        "efficiency": "Optimal time/space complexity"
                    }
                },
                "communication": {
                    "weight": 20,
                    "subcriteria": {
                        "explanation": "Clearly explains approach",
                        "questions": "Asks clarifying questions",
                        "collaboration": "Responsive to hints/feedback"
                    }
                },
                "technical_depth": {
                    "weight": 20,
                    "subcriteria": {
                        "algorithms": "Strong algorithmic knowledge",
                        "data_structures": "Appropriate structure selection",
                        "complexity": "Accurate complexity analysis"
                    }
                },
                "debugging": {
                    "weight": 10,
                    "subcriteria": {
                        "testing": "Tests solution thoroughly",
                        "error_handling": "Considers error conditions",
                        "verification": "Validates solution correctness"
                    }
                }
            },
            "system_design": {
                "requirements": {
                    "weight": 15,
                    "subcriteria": {
                        "clarification": "Asks relevant questions",
                        "scope": "Defines clear boundaries",
                        "priorities": "Identifies key requirements"
                    }
                },
                "architecture": {
                    "weight": 30,
                    "subcriteria": {
                        "components": "Identifies system components",
                        "interfaces": "Defines clear interfaces",
                        "data_flow": "Shows data movement"
                    }
                },
                "scalability": {
                    "weight": 25,
                    "subcriteria": {
                        "bottlenecks": "Identifies potential bottlenecks",
                        "solutions": "Proposes scaling solutions",
                        "tradeoffs": "Analyzes design trade-offs"
                    }
                },
                "deep_dive": {
                    "weight": 20,
                    "subcriteria": {
                        "database": "Appropriate data modeling",
                        "algorithms": "Efficient core algorithms",
                        "monitoring": "Considers observability"
                    }
                },
                "communication": {
                    "weight": 10,
                    "subcriteria": {
                        "presentation": "Clear visual communication",
                        "iteration": "Incorporates feedback well",
                        "justification": "Explains design decisions"
                    }
                }
            }
        }

    def evaluate_interview(self, interview_type, performance_data):
        """
        Calculate overall interview score

        Args:
            interview_type: 'coding_interviews' or 'system_design'
            performance_data: Dict with scores for each criterion (0-5 scale)

        Returns:
            Dict with detailed scores and overall rating
        """
        criteria = self.evaluation_criteria[interview_type]
        total_score = 0
        detailed_scores = {}

        for criterion_name, criterion_info in criteria.items():
            criterion_score = performance_data.get(criterion_name, 0)
            weighted_score = criterion_score * criterion_info["weight"] / 100
            total_score += weighted_score

            detailed_scores[criterion_name] = {
                "raw_score": criterion_score,
                "weighted_score": weighted_score,
                "weight": criterion_info["weight"],
                "subcriteria": criterion_info["subcriteria"]
            }

        # Convert to standard rating
        rating = self._score_to_rating(total_score)

        return {
            "total_score": total_score,
            "rating": rating,
            "detailed_scores": detailed_scores,
            "recommendations": self._get_recommendations(detailed_scores)
        }

    def _score_to_rating(self, score):
        """Convert numeric score to hiring recommendation"""
        if score >= 4.5:
            return "Strong Hire"
        elif score >= 3.5:
            return "Hire"
        elif score >= 2.5:
            return "Weak Hire"
        elif score >= 1.5:
            return "Weak No Hire"
        else:
            return "Strong No Hire"

    def _get_recommendations(self, detailed_scores):
        """Generate improvement recommendations"""
        recommendations = []

        for criterion, scores in detailed_scores.items():
            if scores["raw_score"] < 3:
                recommendations.append({
                    "area": criterion,
                    "current_score": scores["raw_score"],
                    "recommendation": f"Focus on improving {criterion}",
                    "resources": self._get_learning_resources(criterion)
                })

        return recommendations

    def _get_learning_resources(self, criterion):
        """Suggest learning resources for improvement areas"""
        resources = {
            "problem_solving": [
                "Practice systematic problem breakdown",
                "Study common algorithm patterns",
                "Work through LeetCode problem sets"
            ],
            "code_quality": [
                "Review clean code principles",
                "Practice code reviews",
                "Study language-specific best practices"
            ],
            "scalability": [
                "Study distributed systems concepts",
                "Practice system design problems",
                "Learn about cloud architecture patterns"
            ],
            "communication": [
                "Practice explaining technical concepts",
                "Record mock interviews",
                "Join technical discussion groups"
            ]
        }

        return resources.get(criterion, ["General technical study recommended"])

# Usage example
def simulate_interview_evaluation():
    """
    Example of using the evaluation system
    """
    evaluator = InterviewEvaluationSystem()

    # Sample coding interview performance
    coding_performance = {
        "problem_solving": 4,  # Good systematic approach
        "code_quality": 3,     # Decent code, some issues
        "communication": 5,    # Excellent communication
        "technical_depth": 3,  # Adequate technical knowledge
        "debugging": 2         # Needs work on testing
    }

    coding_result = evaluator.evaluate_interview("coding_interviews", coding_performance)

    print(f"Coding Interview Result: {coding_result['rating']}")
    print(f"Total Score: {coding_result['total_score']:.2f}/5.0")
    print("\nRecommendations:")
    for rec in coding_result['recommendations']:
        print(f"- Improve {rec['area']} (current: {rec['current_score']}/5)")

simulate_interview_evaluation()
```

### Interview Preparation Checklist

```python
class InterviewPrepChecklist:
    """
    Comprehensive preparation checklist for technical interviews
    """

    def __init__(self):
        self.checklist = {
            "technical_preparation": {
                "data_structures": [
                    "☐ Implement all basic data structures from scratch",
                    "☐ Know time/space complexity for all operations",
                    "☐ Practice problems for each data structure type",
                    "☐ Understand when to use each structure"
                ],
                "algorithms": [
                    "☐ Master sorting algorithms (merge, quick, heap)",
                    "☐ Understand searching (binary search variations)",
                    "☐ Practice graph algorithms (BFS, DFS, shortest path)",
                    "☐ Know dynamic programming patterns",
                    "☐ Study greedy algorithm examples"
                ],
                "system_design": [
                    "☐ Understand scalability concepts",
                    "☐ Practice database design",
                    "☐ Know caching strategies",
                    "☐ Study real system architectures",
                    "☐ Practice API design"
                ]
            },
            "soft_skills": {
                "communication": [
                    "☐ Practice explaining technical concepts simply",
                    "☐ Record yourself solving problems",
                    "☐ Practice asking clarifying questions",
                    "☐ Work on active listening skills"
                ],
                "problem_solving": [
                    "☐ Practice systematic problem breakdown",
                    "☐ Learn to think out loud",
                    "☐ Practice handling pressure",
                    "☐ Develop debugging methodology"
                ]
            },
            "company_specific": {
                "research": [
                    "☐ Study company's technical blog",
                    "☐ Understand company's tech stack",
                    "☐ Research recent company projects",
                    "☐ Know company values and culture"
                ],
                "practice": [
                    "☐ Solve company-specific problem types",
                    "☐ Practice with company's interview format",
                    "☐ Study problems from Glassdoor/Leetcode",
                    "☐ Do mock interviews with similar format"
                ]
            }
        }

    def get_study_plan(self, weeks_available, target_companies):
        """
        Generate personalized study plan
        """
        if weeks_available <= 2:
            return self._get_intensive_plan()
        elif weeks_available <= 6:
            return self._get_standard_plan()
        else:
            return self._get_comprehensive_plan()

    def _get_intensive_plan(self):
        return {
            "week_1": [
                "Focus on most common problem types",
                "Practice basic data structure problems",
                "Do 2-3 mock interviews",
                "Review system design basics"
            ],
            "week_2": [
                "Company-specific practice",
                "Advanced problem solving",
                "Mock interviews daily",
                "Final review of weak areas"
            ]
        }
```

This comprehensive mock interview system provides realistic practice scenarios across all major interview types, with structured evaluation criteria and personalized feedback for continuous improvement.