"""
Competency Milestones and Real-World Application System
Comprehensive assessment and application tracking
"""

from typing import Dict, List, Set, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, timedelta
import json

from ..cross_reference.problem_matrix import Problem, DataStructure, AlgorithmPattern, IndustryApplication

class CompetencyLevel(Enum):
    FOUNDATION = "Foundation"
    APPLICATION = "Application"
    OPTIMIZATION = "Optimization"
    INTEGRATION = "Integration"
    MASTERY = "Mastery"

class AssessmentType(Enum):
    PRACTICAL_IMPLEMENTATION = "Practical Implementation"
    CONCEPTUAL_UNDERSTANDING = "Conceptual Understanding"
    OPTIMIZATION_CHALLENGE = "Optimization Challenge"
    REAL_WORLD_APPLICATION = "Real-World Application"
    TEACHING_DEMONSTRATION = "Teaching Demonstration"

@dataclass
class CompetencyRequirement:
    id: str
    title: str
    description: str
    level: CompetencyLevel
    data_structure: DataStructure
    assessment_type: AssessmentType
    required_problems: List[str]
    time_limit_minutes: Optional[int] = None
    success_criteria: Dict[str, str] = field(default_factory=dict)
    real_world_context: str = ""
    industry_applications: List[IndustryApplication] = field(default_factory=list)

@dataclass
class RealWorldApplication:
    id: str
    title: str
    description: str
    industry: IndustryApplication
    data_structures_used: List[DataStructure]
    algorithms_used: List[AlgorithmPattern]
    complexity_level: CompetencyLevel
    example_companies: List[str]
    problem_statement: str
    solution_approach: str
    performance_requirements: Dict[str, str]
    scalability_considerations: List[str]
    related_leetcode_problems: List[str]

@dataclass
class CompetencyAssessment:
    user_id: str
    requirement_id: str
    attempt_date: datetime
    score: float  # 0.0 to 1.0
    time_taken_minutes: int
    feedback: str
    areas_for_improvement: List[str]
    strengths_demonstrated: List[str]
    passed: bool
    assessor_notes: str = ""

@dataclass
class CompetencyProfile:
    user_id: str
    achieved_levels: Dict[DataStructure, CompetencyLevel]
    completed_assessments: List[CompetencyAssessment]
    real_world_projects: List[str]
    industry_experience: List[IndustryApplication]
    teaching_contributions: List[str]
    last_updated: datetime
    overall_level: CompetencyLevel

class CompetencyMilestoneSystem:
    def __init__(self):
        self.requirements: Dict[str, CompetencyRequirement] = {}
        self.real_world_applications: Dict[str, RealWorldApplication] = {}
        self.user_profiles: Dict[str, CompetencyProfile] = {}
        self._initialize_requirements()
        self._initialize_real_world_applications()

    def _initialize_requirements(self):
        """Initialize competency requirements for all levels and structures"""

        # Foundation Level Requirements
        foundation_requirements = [
            CompetencyRequirement(
                id="array_foundation",
                title="Array Fundamentals Mastery",
                description="Demonstrate basic array operations and understanding",
                level=CompetencyLevel.FOUNDATION,
                data_structure=DataStructure.ARRAY,
                assessment_type=AssessmentType.PRACTICAL_IMPLEMENTATION,
                required_problems=["two_sum", "rotate_array", "remove_duplicates"],
                time_limit_minutes=45,
                success_criteria={
                    "correctness": "All solutions work correctly",
                    "efficiency": "Solutions are reasonably efficient",
                    "code_quality": "Clean, readable code with proper variable names",
                    "edge_cases": "Handles empty arrays and boundary conditions"
                },
                real_world_context="Basic data processing and manipulation in applications",
                industry_applications=[IndustryApplication.WEB_DEVELOPMENT, IndustryApplication.DATA_ENGINEERING]
            ),

            CompetencyRequirement(
                id="string_foundation",
                title="String Processing Fundamentals",
                description="Master basic string manipulation and searching",
                level=CompetencyLevel.FOUNDATION,
                data_structure=DataStructure.STRING,
                assessment_type=AssessmentType.PRACTICAL_IMPLEMENTATION,
                required_problems=["valid_anagram", "first_unique_character"],
                time_limit_minutes=30,
                success_criteria={
                    "string_methods": "Uses appropriate string methods",
                    "character_handling": "Correctly handles character encoding",
                    "performance": "Avoids unnecessary string operations",
                    "memory_usage": "Efficient memory usage"
                },
                real_world_context="Text processing in search engines and content management",
                industry_applications=[IndustryApplication.WEB_DEVELOPMENT]
            ),

            CompetencyRequirement(
                id="linkedlist_foundation",
                title="Linked List Operations Mastery",
                description="Implement and manipulate linked list structures",
                level=CompetencyLevel.FOUNDATION,
                data_structure=DataStructure.LINKED_LIST,
                assessment_type=AssessmentType.PRACTICAL_IMPLEMENTATION,
                required_problems=["reverse_linked_list", "merge_two_lists"],
                time_limit_minutes=40,
                success_criteria={
                    "pointer_manipulation": "Correctly manages node pointers",
                    "memory_safety": "No memory leaks or dangling pointers",
                    "edge_cases": "Handles null and single-node lists",
                    "iterative_recursive": "Can implement both approaches"
                },
                real_world_context="Dynamic data structures in system programming",
                industry_applications=[IndustryApplication.SYSTEM_INFRASTRUCTURE]
            )
        ]

        # Application Level Requirements
        application_requirements = [
            CompetencyRequirement(
                id="array_application",
                title="Array Algorithm Application",
                description="Apply array algorithms to solve complex problems",
                level=CompetencyLevel.APPLICATION,
                data_structure=DataStructure.ARRAY,
                assessment_type=AssessmentType.REAL_WORLD_APPLICATION,
                required_problems=["three_sum", "container_water", "subarray_sum"],
                time_limit_minutes=60,
                success_criteria={
                    "algorithm_selection": "Chooses appropriate algorithms",
                    "optimization": "Optimizes for time and space",
                    "problem_decomposition": "Breaks down complex problems",
                    "pattern_recognition": "Recognizes common patterns"
                },
                real_world_context="Data analysis and financial calculations",
                industry_applications=[IndustryApplication.FINANCE, IndustryApplication.DATA_ENGINEERING]
            ),

            CompetencyRequirement(
                id="tree_application",
                title="Tree Algorithm Application",
                description="Solve complex problems using tree structures",
                level=CompetencyLevel.APPLICATION,
                data_structure=DataStructure.TREE,
                assessment_type=AssessmentType.REAL_WORLD_APPLICATION,
                required_problems=["validate_bst", "lowest_common_ancestor", "serialize_tree"],
                time_limit_minutes=75,
                success_criteria={
                    "traversal_mastery": "Uses appropriate traversal methods",
                    "recursion_skill": "Implements complex recursive solutions",
                    "tree_properties": "Leverages BST and other tree properties",
                    "space_optimization": "Optimizes space usage"
                },
                real_world_context="Hierarchical data processing and decision trees",
                industry_applications=[IndustryApplication.MACHINE_LEARNING, IndustryApplication.DATA_ENGINEERING]
            )
        ]

        # Optimization Level Requirements
        optimization_requirements = [
            CompetencyRequirement(
                id="performance_optimization",
                title="Performance Optimization Mastery",
                description="Optimize solutions for production-level performance",
                level=CompetencyLevel.OPTIMIZATION,
                data_structure=DataStructure.ARRAY,  # Can be applied to any structure
                assessment_type=AssessmentType.OPTIMIZATION_CHALLENGE,
                required_problems=["sliding_window_maximum", "longest_substring_optimization"],
                time_limit_minutes=90,
                success_criteria={
                    "time_complexity": "Achieves optimal time complexity",
                    "space_complexity": "Minimizes space usage",
                    "real_world_performance": "Solutions perform well with large datasets",
                    "scalability": "Solutions scale to production requirements"
                },
                real_world_context="High-performance computing and real-time systems",
                industry_applications=[IndustryApplication.SYSTEM_INFRASTRUCTURE, IndustryApplication.FINANCE]
            )
        ]

        # Integration Level Requirements
        integration_requirements = [
            CompetencyRequirement(
                id="multi_structure_integration",
                title="Multi-Structure Problem Solving",
                description="Combine multiple data structures to solve complex problems",
                level=CompetencyLevel.INTEGRATION,
                data_structure=DataStructure.ARRAY,  # Represents multi-structure
                assessment_type=AssessmentType.REAL_WORLD_APPLICATION,
                required_problems=["lru_cache", "design_twitter", "word_search_ii"],
                time_limit_minutes=120,
                success_criteria={
                    "design_thinking": "Designs comprehensive solutions",
                    "structure_selection": "Chooses optimal data structure combinations",
                    "system_thinking": "Considers system-level implications",
                    "maintainability": "Creates maintainable, extensible code"
                },
                real_world_context="System design and architecture",
                industry_applications=[IndustryApplication.SYSTEM_INFRASTRUCTURE, IndustryApplication.WEB_DEVELOPMENT]
            )
        ]

        # Mastery Level Requirements
        mastery_requirements = [
            CompetencyRequirement(
                id="teaching_mastery",
                title="Teaching and Mentoring Mastery",
                description="Demonstrate ability to teach and mentor others",
                level=CompetencyLevel.MASTERY,
                data_structure=DataStructure.ARRAY,  # Represents all structures
                assessment_type=AssessmentType.TEACHING_DEMONSTRATION,
                required_problems=["custom_teaching_problems"],
                success_criteria={
                    "explanation_clarity": "Explains concepts clearly",
                    "example_quality": "Provides excellent examples",
                    "question_handling": "Handles student questions effectively",
                    "inspiration": "Inspires others to learn"
                },
                real_world_context="Technical leadership and education",
                industry_applications=[IndustryApplication.WEB_DEVELOPMENT, IndustryApplication.SYSTEM_INFRASTRUCTURE]
            )
        ]

        # Add all requirements
        all_requirements = (foundation_requirements + application_requirements +
                          optimization_requirements + integration_requirements +
                          mastery_requirements)

        for req in all_requirements:
            self.requirements[req.id] = req

    def _initialize_real_world_applications(self):
        """Initialize real-world application examples"""

        applications = [
            RealWorldApplication(
                id="ecommerce_recommendation",
                title="E-commerce Recommendation Engine",
                description="Build a recommendation system for e-commerce platform",
                industry=IndustryApplication.WEB_DEVELOPMENT,
                data_structures_used=[DataStructure.HASH_TABLE, DataStructure.HEAP, DataStructure.GRAPH],
                algorithms_used=[AlgorithmPattern.TOP_K_ELEMENTS, AlgorithmPattern.GRAPH_TRAVERSAL],
                complexity_level=CompetencyLevel.INTEGRATION,
                example_companies=["Amazon", "eBay", "Shopify"],
                problem_statement="Design a system that recommends products to users based on their browsing history, purchase patterns, and similar user preferences.",
                solution_approach="Use hash tables for user profiles, heaps for top-K recommendations, and graph algorithms for finding similar users and products.",
                performance_requirements={
                    "latency": "< 100ms response time",
                    "throughput": "Handle 10,000 requests/second",
                    "accuracy": "Recommendation accuracy > 80%"
                },
                scalability_considerations=[
                    "Distributed hash tables for user data",
                    "Caching frequently accessed recommendations",
                    "Real-time vs batch processing trade-offs"
                ],
                related_leetcode_problems=["top_k_frequent", "find_k_closest_elements", "course_schedule"]
            ),

            RealWorldApplication(
                id="social_media_feed",
                title="Social Media Feed Generation",
                description="Design a timeline feed system for social media platform",
                industry=IndustryApplication.WEB_DEVELOPMENT,
                data_structures_used=[DataStructure.HEAP, DataStructure.HASH_TABLE, DataStructure.QUEUE],
                algorithms_used=[AlgorithmPattern.TOP_K_ELEMENTS, AlgorithmPattern.MERGE_INTERVALS],
                complexity_level=CompetencyLevel.APPLICATION,
                example_companies=["Facebook", "Twitter", "Instagram"],
                problem_statement="Generate personalized feeds for millions of users in real-time, considering post relevance, recency, and user preferences.",
                solution_approach="Use heaps to merge and rank posts, hash tables for user preferences, and queues for real-time updates.",
                performance_requirements={
                    "latency": "< 200ms for feed generation",
                    "scalability": "Support 100M+ users",
                    "freshness": "Show posts within 1 minute of posting"
                },
                scalability_considerations=[
                    "Fan-out strategies for post distribution",
                    "Caching popular content",
                    "Load balancing across data centers"
                ],
                related_leetcode_problems=["merge_k_sorted_lists", "top_k_frequent", "design_twitter"]
            ),

            RealWorldApplication(
                id="financial_fraud_detection",
                title="Real-time Fraud Detection System",
                description="Detect fraudulent transactions in real-time",
                industry=IndustryApplication.FINANCE,
                data_structures_used=[DataStructure.GRAPH, DataStructure.HASH_TABLE, DataStructure.TREE],
                algorithms_used=[AlgorithmPattern.GRAPH_TRAVERSAL, AlgorithmPattern.SLIDING_WINDOW],
                complexity_level=CompetencyLevel.OPTIMIZATION,
                example_companies=["PayPal", "Stripe", "Square"],
                problem_statement="Analyze transaction patterns in real-time to identify potentially fraudulent activities with minimal false positives.",
                solution_approach="Use graphs to model transaction networks, sliding windows for pattern analysis, and decision trees for classification.",
                performance_requirements={
                    "latency": "< 50ms for real-time decisions",
                    "accuracy": "< 1% false positive rate",
                    "throughput": "Process 50,000 transactions/second"
                },
                scalability_considerations=[
                    "Distributed graph processing",
                    "Stream processing architectures",
                    "Real-time model updates"
                ],
                related_leetcode_problems=["detect_cycles", "sliding_window_maximum", "find_path_in_graph"]
            ),

            RealWorldApplication(
                id="game_pathfinding",
                title="Game AI Pathfinding System",
                description="Implement intelligent pathfinding for game characters",
                industry=IndustryApplication.GAME_DEVELOPMENT,
                data_structures_used=[DataStructure.GRAPH, DataStructure.HEAP, DataStructure.HASH_TABLE],
                algorithms_used=[AlgorithmPattern.GRAPH_TRAVERSAL, AlgorithmPattern.BINARY_SEARCH],
                complexity_level=CompetencyLevel.APPLICATION,
                example_companies=["Epic Games", "Unity", "Blizzard"],
                problem_statement="Create AI that can navigate complex game environments efficiently while avoiding obstacles and finding optimal paths.",
                solution_approach="Use A* algorithm with heaps for priority queues, graphs for map representation, and hash tables for visited nodes.",
                performance_requirements={
                    "latency": "< 16ms per frame (60 FPS)",
                    "memory": "Efficient memory usage for large maps",
                    "quality": "Find near-optimal paths consistently"
                },
                scalability_considerations=[
                    "Hierarchical pathfinding for large worlds",
                    "Dynamic obstacle handling",
                    "Multi-unit coordination"
                ],
                related_leetcode_problems=["shortest_path", "word_ladder", "minimum_spanning_tree"]
            ),

            RealWorldApplication(
                id="ml_feature_engineering",
                title="Machine Learning Feature Engineering",
                description="Process and transform data for ML model training",
                industry=IndustryApplication.MACHINE_LEARNING,
                data_structures_used=[DataStructure.HASH_TABLE, DataStructure.TREE, DataStructure.ARRAY],
                algorithms_used=[AlgorithmPattern.SLIDING_WINDOW, AlgorithmPattern.TWO_POINTERS],
                complexity_level=CompetencyLevel.OPTIMIZATION,
                example_companies=["Google", "Netflix", "Uber"],
                problem_statement="Transform raw data into features suitable for machine learning models, handling missing values, outliers, and creating meaningful representations.",
                solution_approach="Use hash tables for categorical encoding, trees for decision-based features, and sliding windows for time-series features.",
                performance_requirements={
                    "throughput": "Process TB-scale datasets",
                    "accuracy": "Preserve data integrity",
                    "latency": "Real-time feature computation for online models"
                },
                scalability_considerations=[
                    "Distributed data processing",
                    "Feature store architectures",
                    "Incremental feature updates"
                ],
                related_leetcode_problems=["group_anagrams", "time_based_key_value", "moving_average"]
            )
        ]

        for app in applications:
            self.real_world_applications[app.id] = app

    def assess_competency(self, user_id: str, requirement_id: str,
                         solution_code: str, explanation: str) -> CompetencyAssessment:
        """Assess user's competency for a specific requirement"""
        if requirement_id not in self.requirements:
            raise ValueError(f"Requirement {requirement_id} not found")

        requirement = self.requirements[requirement_id]
        assessment_start = datetime.now()

        # Simulate assessment scoring (in real implementation, this would involve
        # code evaluation, testing, and expert review)
        score = self._evaluate_solution(requirement, solution_code, explanation)

        assessment = CompetencyAssessment(
            user_id=user_id,
            requirement_id=requirement_id,
            attempt_date=assessment_start,
            score=score,
            time_taken_minutes=30,  # Would be calculated from actual time
            feedback=self._generate_feedback(requirement, score),
            areas_for_improvement=self._identify_improvement_areas(requirement, score),
            strengths_demonstrated=self._identify_strengths(requirement, score),
            passed=score >= 0.7,  # 70% threshold for passing
            assessor_notes=""
        )

        # Update user profile
        self._update_user_profile(user_id, assessment)

        return assessment

    def _evaluate_solution(self, requirement: CompetencyRequirement,
                          solution_code: str, explanation: str) -> float:
        """Evaluate solution quality (simplified simulation)"""
        # In real implementation, this would include:
        # - Code correctness testing
        # - Performance benchmarking
        # - Code quality analysis
        # - Explanation quality assessment

        base_score = 0.6  # Base score for working solution

        # Add points for various criteria
        if "def " in solution_code:  # Has function definition
            base_score += 0.1
        if "return" in solution_code:  # Returns a value
            base_score += 0.1
        if len(explanation) > 50:  # Provides explanation
            base_score += 0.1
        if "time complexity" in explanation.lower():  # Discusses complexity
            base_score += 0.1

        return min(1.0, base_score)

    def _generate_feedback(self, requirement: CompetencyRequirement, score: float) -> str:
        """Generate personalized feedback"""
        if score >= 0.9:
            return f"Excellent work on {requirement.title}! Your solution demonstrates mastery of the concepts."
        elif score >= 0.7:
            return f"Good work on {requirement.title}! You've met the competency requirements with room for optimization."
        elif score >= 0.5:
            return f"Partial success on {requirement.title}. Focus on improving efficiency and handling edge cases."
        else:
            return f"Need more practice with {requirement.title}. Review the fundamentals and try again."

    def _identify_improvement_areas(self, requirement: CompetencyRequirement, score: float) -> List[str]:
        """Identify areas for improvement based on assessment"""
        improvements = []

        if score < 0.8:
            improvements.append("Algorithm efficiency")
        if score < 0.7:
            improvements.append("Edge case handling")
        if score < 0.6:
            improvements.append("Code organization")
        if score < 0.5:
            improvements.append("Problem understanding")

        return improvements

    def _identify_strengths(self, requirement: CompetencyRequirement, score: float) -> List[str]:
        """Identify demonstrated strengths"""
        strengths = []

        if score >= 0.7:
            strengths.append("Correct implementation")
        if score >= 0.8:
            strengths.append("Good problem-solving approach")
        if score >= 0.9:
            strengths.append("Optimal solution quality")

        return strengths

    def _update_user_profile(self, user_id: str, assessment: CompetencyAssessment):
        """Update user's competency profile"""
        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = CompetencyProfile(
                user_id=user_id,
                achieved_levels={},
                completed_assessments=[],
                real_world_projects=[],
                industry_experience=[],
                teaching_contributions=[],
                last_updated=datetime.now(),
                overall_level=CompetencyLevel.FOUNDATION
            )

        profile = self.user_profiles[user_id]
        profile.completed_assessments.append(assessment)
        profile.last_updated = datetime.now()

        # Update achieved levels
        requirement = self.requirements[assessment.requirement_id]
        if assessment.passed:
            current_level = profile.achieved_levels.get(requirement.data_structure, CompetencyLevel.FOUNDATION)
            if requirement.level.value > current_level.value:
                profile.achieved_levels[requirement.data_structure] = requirement.level

        # Update overall level
        profile.overall_level = self._calculate_overall_level(profile)

    def _calculate_overall_level(self, profile: CompetencyProfile) -> CompetencyLevel:
        """Calculate overall competency level"""
        if not profile.achieved_levels:
            return CompetencyLevel.FOUNDATION

        level_counts = {}
        for level in profile.achieved_levels.values():
            level_counts[level] = level_counts.get(level, 0) + 1

        # Determine overall level based on achievements
        if level_counts.get(CompetencyLevel.MASTERY, 0) >= 2:
            return CompetencyLevel.MASTERY
        elif level_counts.get(CompetencyLevel.INTEGRATION, 0) >= 2:
            return CompetencyLevel.INTEGRATION
        elif level_counts.get(CompetencyLevel.OPTIMIZATION, 0) >= 2:
            return CompetencyLevel.OPTIMIZATION
        elif level_counts.get(CompetencyLevel.APPLICATION, 0) >= 3:
            return CompetencyLevel.APPLICATION
        else:
            return CompetencyLevel.FOUNDATION

    def get_next_competency_goals(self, user_id: str) -> List[Tuple[CompetencyRequirement, str]]:
        """Get recommended next competency goals"""
        if user_id not in self.user_profiles:
            # New user - start with foundation
            foundation_reqs = [req for req in self.requirements.values()
                             if req.level == CompetencyLevel.FOUNDATION]
            return [(req, "Building foundational skills") for req in foundation_reqs[:3]]

        profile = self.user_profiles[user_id]
        completed_req_ids = {a.requirement_id for a in profile.completed_assessments if a.passed}

        # Find next logical requirements
        next_goals = []

        for req in self.requirements.values():
            if req.id not in completed_req_ids:
                # Check if prerequisites are met
                prerequisites_met = all(
                    prereq_id in completed_req_ids
                    for prereq_id in getattr(req, 'prerequisites', [])
                )

                if prerequisites_met:
                    reason = f"Next step in {req.data_structure.value} mastery"
                    next_goals.append((req, reason))

        # Sort by level progression
        next_goals.sort(key=lambda x: list(CompetencyLevel).index(x[0].level))

        return next_goals[:5]

    def get_real_world_applications_for_level(self, level: CompetencyLevel) -> List[RealWorldApplication]:
        """Get real-world applications suitable for competency level"""
        return [app for app in self.real_world_applications.values()
                if app.complexity_level == level]

    def generate_competency_report(self, user_id: str) -> Dict:
        """Generate comprehensive competency report"""
        if user_id not in self.user_profiles:
            return {"error": "User profile not found"}

        profile = self.user_profiles[user_id]

        # Calculate statistics
        total_assessments = len(profile.completed_assessments)
        passed_assessments = len([a for a in profile.completed_assessments if a.passed])
        success_rate = passed_assessments / total_assessments if total_assessments > 0 else 0

        # Get level distribution
        level_distribution = {}
        for structure, level in profile.achieved_levels.items():
            level_name = level.value
            level_distribution[level_name] = level_distribution.get(level_name, 0) + 1

        # Get recent performance
        recent_assessments = [a for a in profile.completed_assessments
                            if a.attempt_date > datetime.now() - timedelta(days=30)]
        recent_avg_score = (sum(a.score for a in recent_assessments) / len(recent_assessments)
                           if recent_assessments else 0)

        return {
            "user_id": user_id,
            "overall_level": profile.overall_level.value,
            "total_assessments": total_assessments,
            "success_rate": success_rate,
            "level_distribution": level_distribution,
            "recent_performance": recent_avg_score,
            "achieved_levels": {k.value: v.value for k, v in profile.achieved_levels.items()},
            "real_world_projects": len(profile.real_world_projects),
            "teaching_contributions": len(profile.teaching_contributions),
            "last_updated": profile.last_updated.isoformat()
        }

# Example usage
if __name__ == "__main__":
    # Create competency system
    competency_system = CompetencyMilestoneSystem()

    # Simulate user assessment
    user_id = "test_user"

    # Test assessment
    sample_code = '''
def two_sum(nums, target):
    hash_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in hash_map:
            return [hash_map[complement], i]
        hash_map[num] = i
    return []
'''

    sample_explanation = "This solution uses a hash map to store numbers and their indices. Time complexity is O(n) and space complexity is O(n)."

    assessment = competency_system.assess_competency(
        user_id, "array_foundation", sample_code, sample_explanation
    )

    print("=== Assessment Result ===")
    print(f"Score: {assessment.score}")
    print(f"Passed: {assessment.passed}")
    print(f"Feedback: {assessment.feedback}")
    print(f"Strengths: {assessment.strengths_demonstrated}")
    print(f"Improvements: {assessment.areas_for_improvement}")

    print("\n=== Next Goals ===")
    next_goals = competency_system.get_next_competency_goals(user_id)
    for req, reason in next_goals:
        print(f"{req.title}: {reason}")

    print("\n=== Competency Report ===")
    report = competency_system.generate_competency_report(user_id)
    for key, value in report.items():
        print(f"{key}: {value}")

    print("\n=== Real-World Applications ===")
    foundation_apps = competency_system.get_real_world_applications_for_level(CompetencyLevel.FOUNDATION)
    for app in foundation_apps:
        print(f"{app.title} - {app.industry.value}")
        print(f"  Companies: {', '.join(app.example_companies)}")
        print(f"  Data Structures: {[ds.value for ds in app.data_structures_used]}")
        print()