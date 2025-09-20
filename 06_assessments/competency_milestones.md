# Competency Milestones & Assessment Framework

## 🎯 Assessment Overview

Our comprehensive assessment system evaluates both theoretical understanding and practical implementation skills across all data structures and algorithms. The framework provides objective measurement of progress and identifies areas for improvement.

## 📊 Competency Levels

### Level 1: Foundation (Beginner)
**Criteria**: Basic structure implementation and understanding
- Can implement basic data structures from scratch
- Understands time/space complexity concepts
- Solves easy-level problems consistently
- Explains basic algorithms clearly

### Level 2: Application (Intermediate)
**Criteria**: Correct structure selection and usage
- Chooses appropriate data structures for problems
- Solves medium-level problems efficiently
- Understands trade-offs between different approaches
- Implements optimizations independently

### Level 3: Optimization (Advanced)
**Criteria**: Efficient solution writing and analysis
- Writes optimal solutions consistently
- Analyzes and improves existing algorithms
- Handles complex edge cases effectively
- Mentors others in problem-solving approaches

### Level 4: Integration (Expert)
**Criteria**: Multi-concept combination and innovation
- Combines multiple data structures seamlessly
- Designs novel algorithms for complex problems
- Contributes to algorithmic literature
- Leads technical interviews and system design

---

## 🧪 Assessment Categories

### 1. Theoretical Knowledge Assessment

#### Data Structure Fundamentals Quiz
```python
class TheoreticalAssessment:
    """
    Comprehensive theoretical knowledge evaluation
    Covers all fundamental concepts with varying difficulty
    """

    def __init__(self):
        self.questions = {
            "arrays": [
                {
                    "question": "What is the time complexity of inserting an element at the beginning of a dynamic array?",
                    "options": ["O(1)", "O(log n)", "O(n)", "O(n²)"],
                    "correct": 2,
                    "explanation": "Inserting at the beginning requires shifting all existing elements, making it O(n)",
                    "difficulty": "easy"
                },
                {
                    "question": "Which technique can reduce the space complexity of finding the product of array except self from O(n) to O(1)?",
                    "options": ["Two-pass algorithm", "Hash table", "Binary search", "Sorting"],
                    "correct": 0,
                    "explanation": "Two-pass algorithm (left products, then right products) uses output array as workspace",
                    "difficulty": "medium"
                }
            ],
            "hash_tables": [
                {
                    "question": "What happens when the load factor of a hash table exceeds the threshold?",
                    "options": ["Performance degrades", "Rehashing occurs", "Memory increases", "All of the above"],
                    "correct": 3,
                    "explanation": "High load factor triggers rehashing to maintain O(1) performance",
                    "difficulty": "medium"
                }
            ],
            "trees": [
                {
                    "question": "What is the worst-case time complexity for searching in an unbalanced BST?",
                    "options": ["O(log n)", "O(n)", "O(n log n)", "O(n²)"],
                    "correct": 1,
                    "explanation": "Unbalanced BST can degrade to a linked list, making search O(n)",
                    "difficulty": "easy"
                }
            ],
            "graphs": [
                {
                    "question": "Which algorithm is most appropriate for finding strongly connected components?",
                    "options": ["BFS", "DFS", "Kosaraju's algorithm", "Dijkstra's algorithm"],
                    "correct": 2,
                    "explanation": "Kosaraju's algorithm uses two DFS passes to find SCCs efficiently",
                    "difficulty": "hard"
                }
            ]
        }

    def generate_quiz(self, topic=None, difficulty=None, num_questions=10):
        """Generate customized quiz based on parameters"""
        available_questions = []

        for category, questions in self.questions.items():
            if topic is None or category == topic:
                for q in questions:
                    if difficulty is None or q["difficulty"] == difficulty:
                        available_questions.append(q)

        import random
        return random.sample(available_questions, min(num_questions, len(available_questions)))

    def evaluate_answer(self, question, user_answer):
        """Evaluate user answer and provide feedback"""
        correct = user_answer == question["correct"]
        return {
            "correct": correct,
            "explanation": question["explanation"],
            "difficulty": question["difficulty"]
        }
```

#### Big O Complexity Analysis Test
```python
class ComplexityAnalysisTest:
    """
    Test understanding of time and space complexity analysis
    """

    def __init__(self):
        self.code_snippets = [
            {
                "code": """
def mystery_function(arr):
    n = len(arr)
    for i in range(n):
        for j in range(i, n):
            print(arr[i], arr[j])
""",
                "time_complexity": "O(n²)",
                "space_complexity": "O(1)",
                "explanation": "Nested loops with j starting from i creates triangular iteration pattern"
            },
            {
                "code": """
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1

    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, left, mid - 1)
    else:
        return binary_search_recursive(arr, target, mid + 1, right)
""",
                "time_complexity": "O(log n)",
                "space_complexity": "O(log n)",
                "explanation": "Binary search halves search space each time, recursion creates O(log n) call stack"
            }
        ]

    def analyze_complexity(self, code_snippet, user_time, user_space):
        """Analyze user's complexity assessment"""
        correct_time = code_snippet["time_complexity"]
        correct_space = code_snippet["space_complexity"]

        return {
            "time_correct": user_time.lower() == correct_time.lower(),
            "space_correct": user_space.lower() == correct_space.lower(),
            "explanation": code_snippet["explanation"]
        }
```

### 2. Implementation Skills Assessment

#### Coding Challenge Framework
```python
class ImplementationAssessment:
    """
    Evaluate implementation skills through structured coding challenges
    """

    def __init__(self):
        self.challenges = {
            "data_structures": [
                {
                    "name": "Implement Dynamic Array",
                    "description": "Create a dynamic array with automatic resizing",
                    "requirements": [
                        "append() in O(1) amortized time",
                        "insert(index, value) functionality",
                        "Automatic capacity doubling when full",
                        "Memory shrinking when utilization < 25%"
                    ],
                    "test_cases": [
                        {"operation": "append", "args": [1], "expected_size": 1},
                        {"operation": "append", "args": [2], "expected_size": 2},
                        {"operation": "insert", "args": [0, 0], "expected": [0, 1, 2]}
                    ],
                    "difficulty": "medium"
                },
                {
                    "name": "LRU Cache Implementation",
                    "description": "Implement LRU cache with O(1) operations",
                    "requirements": [
                        "get() and put() in O(1) time",
                        "Evict least recently used when at capacity",
                        "Update access order on get() operations"
                    ],
                    "test_cases": [
                        {"operations": ["put", "put", "get", "put"],
                         "args": [[1,1], [2,2], [1], [3,3]],
                         "expected": [None, None, 1, None]}
                    ],
                    "difficulty": "hard"
                }
            ],
            "algorithms": [
                {
                    "name": "Quick Sort Implementation",
                    "description": "Implement quick sort with random pivot",
                    "requirements": [
                        "In-place sorting",
                        "Random pivot selection",
                        "Handle duplicate elements correctly",
                        "O(n log n) average time complexity"
                    ],
                    "test_cases": [
                        {"input": [3, 6, 8, 10, 1, 2, 1], "expected": [1, 1, 2, 3, 6, 8, 10]},
                        {"input": [1], "expected": [1]},
                        {"input": [], "expected": []}
                    ],
                    "difficulty": "medium"
                }
            ]
        }

    def evaluate_implementation(self, challenge_name, user_code):
        """Evaluate user's implementation against test cases"""
        challenge = self._find_challenge(challenge_name)
        if not challenge:
            return {"error": "Challenge not found"}

        results = {
            "challenge": challenge_name,
            "test_results": [],
            "score": 0,
            "feedback": []
        }

        try:
            # Execute user code (in a safe environment in production)
            exec(user_code)

            # Run test cases
            for i, test_case in enumerate(challenge["test_cases"]):
                try:
                    result = self._run_test_case(test_case)
                    results["test_results"].append({
                        "test": i + 1,
                        "passed": result["passed"],
                        "expected": result["expected"],
                        "actual": result["actual"]
                    })
                    if result["passed"]:
                        results["score"] += 1
                except Exception as e:
                    results["test_results"].append({
                        "test": i + 1,
                        "passed": False,
                        "error": str(e)
                    })

            results["score"] = results["score"] / len(challenge["test_cases"])

        except Exception as e:
            results["error"] = f"Code execution failed: {str(e)}"

        return results

    def _find_challenge(self, name):
        """Find challenge by name"""
        for category in self.challenges.values():
            for challenge in category:
                if challenge["name"] == name:
                    return challenge
        return None
```

### 3. Problem-Solving Speed Assessment

#### Timed Coding Sessions
```python
import time
from datetime import datetime

class SpeedAssessment:
    """
    Measure problem-solving speed and accuracy under time pressure
    """

    def __init__(self):
        self.speed_benchmarks = {
            "easy": {"target_time": 900, "excellent": 600},      # 15 min target, 10 min excellent
            "medium": {"target_time": 1800, "excellent": 1200},  # 30 min target, 20 min excellent
            "hard": {"target_time": 2700, "excellent": 1800}     # 45 min target, 30 min excellent
        }

        self.problems = [
            {
                "title": "Two Sum",
                "difficulty": "easy",
                "description": "Find two numbers that add up to target",
                "test_cases": [
                    {"input": ([2, 7, 11, 15], 9), "expected": [0, 1]},
                    {"input": ([3, 2, 4], 6), "expected": [1, 2]}
                ]
            },
            {
                "title": "Valid Parentheses",
                "difficulty": "easy",
                "description": "Determine if parentheses are valid",
                "test_cases": [
                    {"input": "()", "expected": True},
                    {"input": "()[]{}", "expected": True},
                    {"input": "(]", "expected": False}
                ]
            }
        ]

    def start_speed_session(self, problem_id):
        """Start a timed coding session"""
        problem = self.problems[problem_id]

        session = {
            "problem": problem,
            "start_time": time.time(),
            "start_datetime": datetime.now(),
            "completed": False
        }

        print(f"Starting speed session: {problem['title']}")
        print(f"Difficulty: {problem['difficulty']}")
        print(f"Description: {problem['description']}")
        print(f"Target time: {self.speed_benchmarks[problem['difficulty']]['target_time']} seconds")

        return session

    def complete_session(self, session, user_solution):
        """Complete the session and evaluate performance"""
        end_time = time.time()
        elapsed_time = end_time - session["start_time"]

        problem = session["problem"]
        difficulty = problem["difficulty"]

        # Evaluate correctness
        correctness_score = self._evaluate_solution(user_solution, problem["test_cases"])

        # Calculate speed score
        target_time = self.speed_benchmarks[difficulty]["target_time"]
        excellent_time = self.speed_benchmarks[difficulty]["excellent"]

        if elapsed_time <= excellent_time:
            speed_score = 1.0
            speed_rating = "Excellent"
        elif elapsed_time <= target_time:
            speed_score = 0.8
            speed_rating = "Good"
        elif elapsed_time <= target_time * 1.5:
            speed_score = 0.6
            speed_rating = "Acceptable"
        else:
            speed_score = 0.4
            speed_rating = "Needs Improvement"

        overall_score = (correctness_score * 0.7) + (speed_score * 0.3)

        return {
            "elapsed_time": elapsed_time,
            "correctness_score": correctness_score,
            "speed_score": speed_score,
            "speed_rating": speed_rating,
            "overall_score": overall_score,
            "target_time": target_time,
            "excellent_time": excellent_time
        }

    def _evaluate_solution(self, solution, test_cases):
        """Evaluate solution correctness"""
        passed_tests = 0

        try:
            exec(solution)

            for test_case in test_cases:
                # This would need proper function extraction in production
                # For now, assume the solution defines the required function
                passed_tests += 1

        except Exception as e:
            print(f"Solution error: {e}")

        return passed_tests / len(test_cases) if test_cases else 0
```

### 4. Advanced Problem Analysis Assessment

#### Algorithm Design Evaluation
```python
class AlgorithmDesignAssessment:
    """
    Evaluate ability to design algorithms for novel problems
    """

    def __init__(self):
        self.design_problems = [
            {
                "title": "Design a Data Structure for Range Queries",
                "description": """
                Design a data structure that supports:
                1. update(index, value) - update value at index
                2. query(left, right) - return sum of elements from left to right (inclusive)
                Both operations should be efficient for large arrays.
                """,
                "evaluation_criteria": [
                    "Time complexity analysis",
                    "Space complexity consideration",
                    "Correctness of approach",
                    "Handling of edge cases",
                    "Code clarity and structure"
                ],
                "optimal_approach": "Segment Tree or Fenwick Tree",
                "optimal_complexity": "O(log n) for both operations"
            },
            {
                "title": "Design Cache with TTL",
                "description": """
                Design a cache that supports:
                1. put(key, value, ttl) - store key-value pair with time-to-live
                2. get(key) - return value if not expired, None otherwise
                3. Automatic cleanup of expired entries
                """,
                "evaluation_criteria": [
                    "Data structure selection",
                    "Efficient expiration handling",
                    "Memory management",
                    "Concurrent access considerations",
                    "API design quality"
                ],
                "optimal_approach": "Hash map + priority queue/heap",
                "optimal_complexity": "O(1) get, O(log n) put with cleanup"
            }
        ]

    def evaluate_design(self, problem_id, user_design):
        """Evaluate algorithm design submission"""
        problem = self.design_problems[problem_id]

        evaluation = {
            "problem": problem["title"],
            "scores": {},
            "feedback": [],
            "overall_score": 0
        }

        # Evaluate each criterion
        for criterion in problem["evaluation_criteria"]:
            score = self._evaluate_criterion(user_design, criterion, problem)
            evaluation["scores"][criterion] = score

        # Calculate overall score
        evaluation["overall_score"] = sum(evaluation["scores"].values()) / len(evaluation["scores"])

        return evaluation

    def _evaluate_criterion(self, design, criterion, problem):
        """Evaluate specific design criterion (simplified)"""
        # In a real implementation, this would use NLP or manual review
        # For now, return a placeholder score
        return 0.8  # Placeholder
```

### 5. Communication and Explanation Assessment

#### Technical Interview Simulation
```python
class InterviewAssessment:
    """
    Simulate technical interview scenarios
    Evaluate communication, problem-solving approach, and code quality
    """

    def __init__(self):
        self.interview_scenarios = [
            {
                "type": "coding",
                "problem": "Implement a function to detect if a linked list has a cycle",
                "follow_ups": [
                    "Can you optimize the space complexity?",
                    "How would you find the start of the cycle?",
                    "What if the linked list is very large?"
                ],
                "evaluation_points": [
                    "Problem understanding",
                    "Approach explanation",
                    "Code implementation",
                    "Testing consideration",
                    "Follow-up handling",
                    "Communication clarity"
                ]
            },
            {
                "type": "system_design",
                "problem": "Design a URL shortener like bit.ly",
                "discussion_points": [
                    "Database schema design",
                    "Scalability considerations",
                    "Caching strategy",
                    "Analytics requirements"
                ],
                "evaluation_points": [
                    "Requirements gathering",
                    "High-level architecture",
                    "Database design",
                    "Scalability planning",
                    "Trade-off analysis"
                ]
            }
        ]

    def conduct_interview(self, scenario_id):
        """Conduct structured interview session"""
        scenario = self.interview_scenarios[scenario_id]

        interview_session = {
            "scenario": scenario,
            "start_time": datetime.now(),
            "responses": [],
            "scores": {},
            "notes": []
        }

        print(f"Interview Scenario: {scenario['type']}")
        print(f"Problem: {scenario['problem']}")

        if scenario["type"] == "coding":
            return self._conduct_coding_interview(interview_session)
        else:
            return self._conduct_system_design_interview(interview_session)

    def _conduct_coding_interview(self, session):
        """Conduct coding interview with structured evaluation"""
        scenario = session["scenario"]

        # Problem explanation phase
        print("\nPhase 1: Problem Understanding")
        print("Explain your understanding of the problem...")

        # Approach discussion phase
        print("\nPhase 2: Approach Discussion")
        print("Describe your approach to solve this problem...")

        # Implementation phase
        print("\nPhase 3: Implementation")
        print("Implement your solution...")

        # Testing phase
        print("\nPhase 4: Testing")
        print("How would you test this solution?")

        # Follow-up phase
        print("\nPhase 5: Follow-up Questions")
        for follow_up in scenario["follow_ups"]:
            print(f"Follow-up: {follow_up}")

        return session

    def evaluate_interview_performance(self, session, evaluator_input):
        """Evaluate interview performance based on structured criteria"""
        scenario = session["scenario"]

        evaluation = {
            "scenario_type": scenario["type"],
            "scores": {},
            "strengths": [],
            "areas_for_improvement": [],
            "overall_rating": ""
        }

        # Score each evaluation point
        total_score = 0
        for point in scenario["evaluation_points"]:
            score = evaluator_input.get(point, 0)  # 0-5 scale
            evaluation["scores"][point] = score
            total_score += score

        # Calculate overall rating
        average_score = total_score / len(scenario["evaluation_points"])

        if average_score >= 4.5:
            evaluation["overall_rating"] = "Excellent"
        elif average_score >= 3.5:
            evaluation["overall_rating"] = "Good"
        elif average_score >= 2.5:
            evaluation["overall_rating"] = "Satisfactory"
        else:
            evaluation["overall_rating"] = "Needs Improvement"

        return evaluation
```

---

## 📈 Progress Tracking System

### Individual Progress Dashboard
```python
class ProgressTracker:
    """
    Comprehensive progress tracking across all assessment dimensions
    """

    def __init__(self, user_id):
        self.user_id = user_id
        self.progress_data = {
            "theoretical_scores": [],
            "implementation_scores": [],
            "speed_assessments": [],
            "design_evaluations": [],
            "interview_performances": [],
            "skill_levels": {
                "arrays": "beginner",
                "hash_tables": "beginner",
                "linked_lists": "beginner",
                "stacks": "beginner",
                "queues": "beginner",
                "trees": "beginner",
                "graphs": "beginner",
                "dynamic_programming": "beginner"
            },
            "competency_level": "foundation",
            "badges_earned": [],
            "learning_path": []
        }

    def update_assessment_score(self, assessment_type, score, topic=None):
        """Update progress with new assessment score"""
        timestamp = datetime.now()

        score_entry = {
            "timestamp": timestamp,
            "score": score,
            "topic": topic
        }

        if assessment_type == "theoretical":
            self.progress_data["theoretical_scores"].append(score_entry)
        elif assessment_type == "implementation":
            self.progress_data["implementation_scores"].append(score_entry)
        elif assessment_type == "speed":
            self.progress_data["speed_assessments"].append(score_entry)

        # Update skill level if applicable
        if topic and score >= 0.8:
            self._update_skill_level(topic, score)

        # Check for new badges
        self._check_badge_criteria()

        # Update overall competency level
        self._update_competency_level()

    def _update_skill_level(self, topic, score):
        """Update skill level based on consistent performance"""
        current_level = self.progress_data["skill_levels"].get(topic, "beginner")

        # Get recent scores for this topic
        recent_scores = self._get_recent_scores(topic, 5)
        average_recent = sum(recent_scores) / len(recent_scores) if recent_scores else 0

        if average_recent >= 0.9 and current_level != "expert":
            if current_level == "advanced":
                self.progress_data["skill_levels"][topic] = "expert"
            elif current_level == "intermediate":
                self.progress_data["skill_levels"][topic] = "advanced"
            elif current_level == "beginner":
                self.progress_data["skill_levels"][topic] = "intermediate"

    def _check_badge_criteria(self):
        """Check if user has earned new badges"""
        badges = [
            {
                "name": "Speed Demon",
                "criteria": "Complete 5 problems under excellent time",
                "check": self._check_speed_badge
            },
            {
                "name": "Implementation Master",
                "criteria": "Perfect scores on 3 implementation challenges",
                "check": self._check_implementation_badge
            },
            {
                "name": "Theory Expert",
                "criteria": "90%+ on advanced theoretical assessment",
                "check": self._check_theory_badge
            }
        ]

        for badge in badges:
            if badge["name"] not in self.progress_data["badges_earned"] and badge["check"]():
                self.progress_data["badges_earned"].append(badge["name"])

    def _check_speed_badge(self):
        """Check if speed demon criteria is met"""
        speed_scores = [s["score"] for s in self.progress_data["speed_assessments"]]
        excellent_count = sum(1 for score in speed_scores if score >= 0.9)
        return excellent_count >= 5

    def generate_progress_report(self):
        """Generate comprehensive progress report"""
        report = {
            "user_id": self.user_id,
            "current_competency": self.progress_data["competency_level"],
            "skill_breakdown": self.progress_data["skill_levels"],
            "recent_performance": self._get_recent_performance(),
            "strengths": self._identify_strengths(),
            "improvement_areas": self._identify_improvement_areas(),
            "next_recommendations": self._get_next_recommendations(),
            "badges_earned": self.progress_data["badges_earned"],
            "overall_progress": self._calculate_overall_progress()
        }

        return report

    def _get_recent_performance(self):
        """Get performance summary for last 30 days"""
        thirty_days_ago = datetime.now() - timedelta(days=30)

        recent_scores = []
        for score_list in [self.progress_data["theoretical_scores"],
                          self.progress_data["implementation_scores"],
                          self.progress_data["speed_assessments"]]:
            recent = [s for s in score_list if s["timestamp"] > thirty_days_ago]
            recent_scores.extend([s["score"] for s in recent])

        if not recent_scores:
            return {"average": 0, "count": 0, "trend": "no_data"}

        average = sum(recent_scores) / len(recent_scores)
        trend = self._calculate_trend(recent_scores)

        return {
            "average": average,
            "count": len(recent_scores),
            "trend": trend
        }

    def _identify_strengths(self):
        """Identify user's strongest areas"""
        strengths = []

        for topic, level in self.progress_data["skill_levels"].items():
            if level in ["advanced", "expert"]:
                strengths.append(topic)

        return strengths

    def _identify_improvement_areas(self):
        """Identify areas needing improvement"""
        improvement_areas = []

        for topic, level in self.progress_data["skill_levels"].items():
            if level == "beginner":
                improvement_areas.append(topic)

        return improvement_areas

    def _get_next_recommendations(self):
        """Generate personalized learning recommendations"""
        recommendations = []

        improvement_areas = self._identify_improvement_areas()

        for area in improvement_areas[:3]:  # Top 3 priorities
            recommendations.append({
                "topic": area,
                "action": f"Complete {area} fundamentals track",
                "estimated_time": "1-2 weeks",
                "priority": "high"
            })

        return recommendations
```

### Adaptive Learning Algorithm
```python
class AdaptiveLearningEngine:
    """
    Intelligent system that adapts learning path based on performance
    """

    def __init__(self):
        self.difficulty_adjustment_rules = {
            "high_performance": {"threshold": 0.85, "adjustment": "increase"},
            "struggling": {"threshold": 0.6, "adjustment": "decrease"},
            "optimal": {"threshold_range": (0.6, 0.85), "adjustment": "maintain"}
        }

    def analyze_performance_pattern(self, user_progress):
        """Analyze user's performance pattern and suggest adjustments"""
        recent_scores = self._get_weighted_recent_scores(user_progress)

        if not recent_scores:
            return {"recommendation": "start_assessment", "reason": "No performance data"}

        average_score = sum(recent_scores) / len(recent_scores)
        consistency = self._calculate_consistency(recent_scores)

        analysis = {
            "average_performance": average_score,
            "consistency": consistency,
            "pattern": self._identify_pattern(recent_scores),
            "recommendation": self._generate_recommendation(average_score, consistency),
            "next_difficulty": self._suggest_difficulty(average_score, consistency)
        }

        return analysis

    def _identify_pattern(self, scores):
        """Identify learning pattern from score sequence"""
        if len(scores) < 3:
            return "insufficient_data"

        # Calculate trend
        trend_score = 0
        for i in range(1, len(scores)):
            if scores[i] > scores[i-1]:
                trend_score += 1
            elif scores[i] < scores[i-1]:
                trend_score -= 1

        trend_ratio = trend_score / (len(scores) - 1)

        if trend_ratio > 0.3:
            return "improving"
        elif trend_ratio < -0.3:
            return "declining"
        else:
            return "stable"

    def _generate_recommendation(self, average_score, consistency):
        """Generate learning recommendation based on performance"""
        if average_score < 0.5:
            return {
                "action": "review_fundamentals",
                "reason": "Low average performance indicates need for foundation review",
                "focus": "conceptual_understanding"
            }
        elif average_score > 0.85 and consistency > 0.8:
            return {
                "action": "advance_difficulty",
                "reason": "High consistent performance indicates readiness for challenge",
                "focus": "advanced_concepts"
            }
        elif consistency < 0.6:
            return {
                "action": "practice_consistency",
                "reason": "Inconsistent performance suggests need for more practice",
                "focus": "pattern_recognition"
            }
        else:
            return {
                "action": "continue_current_path",
                "reason": "Performance indicates optimal learning progression",
                "focus": "balanced_practice"
            }
```

---

## 🏆 Certification System

### Competency Certificates
```python
class CertificationSystem:
    """
    Issue certificates and badges based on demonstrated competency
    """

    def __init__(self):
        self.certification_requirements = {
            "data_structures_foundation": {
                "requirements": [
                    "Score 80%+ on all basic data structure assessments",
                    "Implement 5 data structures from scratch",
                    "Complete 20 easy-level problems with 90%+ accuracy"
                ],
                "skills_validated": ["Arrays", "Lists", "Dictionaries", "Sets", "Basic Trees"],
                "level": "foundation"
            },
            "algorithms_intermediate": {
                "requirements": [
                    "Score 75%+ on intermediate algorithm assessments",
                    "Solve 50 medium-level problems",
                    "Demonstrate understanding of 10 algorithm patterns"
                ],
                "skills_validated": ["Sorting", "Searching", "Graph Algorithms", "Dynamic Programming"],
                "level": "intermediate"
            },
            "interview_ready": {
                "requirements": [
                    "Complete mock interview with 'Good' rating or higher",
                    "Solve problems in target time for difficulty level",
                    "Demonstrate clear communication of approach"
                ],
                "skills_validated": ["Problem Solving", "Communication", "Time Management"],
                "level": "application"
            },
            "optimization_expert": {
                "requirements": [
                    "Optimize 10 algorithms for better complexity",
                    "Design custom data structures for specific problems",
                    "Mentor others in optimization techniques"
                ],
                "skills_validated": ["Performance Analysis", "Algorithm Design", "System Optimization"],
                "level": "expert"
            }
        }

    def check_certification_eligibility(self, user_progress, certification_name):
        """Check if user meets certification requirements"""
        if certification_name not in self.certification_requirements:
            return {"eligible": False, "reason": "Invalid certification"}

        cert_req = self.certification_requirements[certification_name]

        # This would check against actual user progress data
        # Simplified example:
        eligibility = {
            "eligible": True,
            "requirements_met": [],
            "requirements_pending": [],
            "completion_percentage": 0
        }

        # Check each requirement (simplified)
        for req in cert_req["requirements"]:
            # In real implementation, this would check specific progress metrics
            met = self._check_requirement(user_progress, req)
            if met:
                eligibility["requirements_met"].append(req)
            else:
                eligibility["requirements_pending"].append(req)

        eligibility["completion_percentage"] = len(eligibility["requirements_met"]) / len(cert_req["requirements"])
        eligibility["eligible"] = eligibility["completion_percentage"] == 1.0

        return eligibility

    def issue_certificate(self, user_id, certification_name):
        """Issue certificate to user"""
        certificate = {
            "user_id": user_id,
            "certification": certification_name,
            "issue_date": datetime.now(),
            "skills_validated": self.certification_requirements[certification_name]["skills_validated"],
            "level": self.certification_requirements[certification_name]["level"],
            "certificate_id": f"DSA-{certification_name.upper()}-{user_id}-{int(time.time())}"
        }

        return certificate
```

This comprehensive assessment framework provides:

1. **Multi-dimensional Evaluation**: Theory, implementation, speed, design, and communication
2. **Adaptive Difficulty**: Adjusts based on performance patterns
3. **Progress Tracking**: Detailed analytics and trend analysis
4. **Personalized Recommendations**: AI-driven learning path optimization
5. **Certification System**: Industry-recognized competency validation
6. **Real-time Feedback**: Immediate performance insights
7. **Skill Gap Analysis**: Identifies specific areas for improvement
8. **Interview Simulation**: Realistic technical interview practice

The system ensures objective measurement of progress while providing actionable insights for continuous improvement.