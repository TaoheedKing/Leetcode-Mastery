"""
Progressive Learning Tracks System
Multiple specialized pathways for different learning goals
"""

from typing import List, Dict, Set, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum
import json
from datetime import datetime

from ..cross_reference.problem_matrix import Problem, DifficultyLevel, DataStructure, AlgorithmPattern
from ..by_difficulty.adaptive_difficulty import LearnerProfile, PerformanceLevel

class TrackType(Enum):
    MASTERY = "Data Structure Mastery"
    INTERVIEW_PREP = "Interview Preparation"
    ALGORITHM_PATTERN = "Algorithm Pattern Recognition"
    PERFORMANCE_OPTIMIZATION = "Performance Optimization"
    SYSTEM_DESIGN = "System Design Fundamentals"
    COMPETITIVE_PROGRAMMING = "Competitive Programming"

class LearningStyle(Enum):
    VISUAL = "Visual Learning"
    HANDS_ON = "Hands-on Practice"
    THEORETICAL = "Theoretical Deep-dive"
    PROJECT_BASED = "Project-based"
    SPACED_REPETITION = "Spaced Repetition"

@dataclass
class TrackMilestone:
    id: str
    title: str
    description: str
    required_problems: List[str]
    optional_problems: List[str] = field(default_factory=list)
    prerequisites: List[str] = field(default_factory=list)
    estimated_hours: int = 10
    skills_gained: List[str] = field(default_factory=list)
    assessment_criteria: Dict[str, str] = field(default_factory=dict)

@dataclass
class LearningTrack:
    id: str
    type: TrackType
    title: str
    description: str
    target_audience: List[str]
    prerequisites: List[str]
    milestones: List[TrackMilestone]
    estimated_duration_weeks: int
    difficulty_progression: List[DifficultyLevel]
    learning_styles: List[LearningStyle]
    success_metrics: Dict[str, str]

@dataclass
class TrackProgress:
    user_id: str
    track_id: str
    current_milestone: int
    completed_milestones: Set[str]
    milestone_scores: Dict[str, float]
    start_date: datetime
    estimated_completion: datetime
    actual_time_spent: int  # minutes
    last_activity: datetime

class LearningTrackSystem:
    def __init__(self, problem_matrix):
        self.problem_matrix = problem_matrix
        self.tracks: Dict[str, LearningTrack] = {}
        self.user_progress: Dict[str, List[TrackProgress]] = {}
        self._initialize_tracks()

    def _initialize_tracks(self):
        """Initialize all learning tracks"""

        # Data Structure Mastery Track
        mastery_track = self._create_mastery_track()
        self.tracks[mastery_track.id] = mastery_track

        # Interview Preparation Track
        interview_track = self._create_interview_prep_track()
        self.tracks[interview_track.id] = interview_track

        # Algorithm Pattern Track
        pattern_track = self._create_pattern_track()
        self.tracks[pattern_track.id] = pattern_track

        # Performance Optimization Track
        optimization_track = self._create_optimization_track()
        self.tracks[optimization_track.id] = optimization_track

    def _create_mastery_track(self) -> LearningTrack:
        """Create comprehensive data structure mastery track"""

        milestones = [
            TrackMilestone(
                id="arrays_fundamentals",
                title="Array Fundamentals",
                description="Master basic array operations and concepts",
                required_problems=["two_sum", "container_water", "valid_anagram"],
                optional_problems=["rotate_array", "remove_duplicates"],
                estimated_hours=15,
                skills_gained=["Array indexing", "Two pointers", "Time complexity analysis"],
                assessment_criteria={
                    "implementation": "Can implement basic array operations",
                    "optimization": "Understands time/space tradeoffs",
                    "problem_solving": "Solves array problems systematically"
                }
            ),

            TrackMilestone(
                id="strings_advanced",
                title="String Manipulation Mastery",
                description="Advanced string processing techniques",
                required_problems=["longest_substring", "valid_anagram"],
                optional_problems=["group_anagrams", "longest_palindrome"],
                prerequisites=["arrays_fundamentals"],
                estimated_hours=20,
                skills_gained=["String algorithms", "Sliding window", "Character manipulation"],
                assessment_criteria={
                    "pattern_recognition": "Identifies string patterns quickly",
                    "algorithm_choice": "Selects optimal string algorithms",
                    "edge_cases": "Handles string edge cases properly"
                }
            ),

            TrackMilestone(
                id="linked_lists_mastery",
                title="Linked List Operations",
                description="Complete understanding of linked list manipulations",
                required_problems=["reverse_linked_list", "linked_list_cycle"],
                optional_problems=["merge_two_lists", "remove_nth_node"],
                prerequisites=["arrays_fundamentals"],
                estimated_hours=18,
                skills_gained=["Pointer manipulation", "List traversal", "Memory management"],
                assessment_criteria={
                    "pointer_logic": "Correctly manipulates pointers",
                    "edge_cases": "Handles empty/single node lists",
                    "optimization": "Implements space-efficient solutions"
                }
            ),

            TrackMilestone(
                id="trees_fundamentals",
                title="Tree Structure Mastery",
                description="Comprehensive tree algorithms and traversals",
                required_problems=["binary_tree_inorder", "maximum_depth"],
                optional_problems=["validate_bst", "level_order_traversal"],
                prerequisites=["linked_lists_mastery"],
                estimated_hours=25,
                skills_gained=["Tree traversals", "Recursion", "Tree properties"],
                assessment_criteria={
                    "traversal_methods": "Implements all traversal types",
                    "recursive_thinking": "Naturally thinks recursively",
                    "tree_properties": "Understands BST properties"
                }
            ),

            TrackMilestone(
                id="advanced_structures",
                title="Advanced Data Structures",
                description="Complex structures: graphs, heaps, tries",
                required_problems=["course_schedule", "top_k_frequent"],
                optional_problems=["word_search_ii", "dijkstra_algorithm"],
                prerequisites=["trees_fundamentals"],
                estimated_hours=30,
                skills_gained=["Graph algorithms", "Heap operations", "Trie structures"],
                assessment_criteria={
                    "graph_algorithms": "Implements BFS/DFS correctly",
                    "heap_usage": "Uses heaps for optimization",
                    "complex_structures": "Designs custom data structures"
                }
            )
        ]

        return LearningTrack(
            id="data_structure_mastery",
            type=TrackType.MASTERY,
            title="Complete Data Structure Mastery",
            description="Comprehensive understanding of all fundamental data structures",
            target_audience=["Beginners", "Computer Science Students", "Self-taught Programmers"],
            prerequisites=["Basic Python knowledge", "Understanding of Big O notation"],
            milestones=milestones,
            estimated_duration_weeks=12,
            difficulty_progression=[
                DifficultyLevel.EASY, DifficultyLevel.EASY_PLUS,
                DifficultyLevel.MEDIUM_MINUS, DifficultyLevel.MEDIUM,
                DifficultyLevel.MEDIUM_PLUS
            ],
            learning_styles=[LearningStyle.VISUAL, LearningStyle.HANDS_ON, LearningStyle.THEORETICAL],
            success_metrics={
                "completion_rate": "90% of required problems solved",
                "time_efficiency": "Solves problems within reasonable time",
                "concept_understanding": "Explains concepts clearly",
                "application": "Applies structures to new problems"
            }
        )

    def _create_interview_prep_track(self) -> LearningTrack:
        """Create focused interview preparation track"""

        milestones = [
            TrackMilestone(
                id="coding_interview_basics",
                title="Coding Interview Fundamentals",
                description="Essential patterns for technical interviews",
                required_problems=["two_sum", "reverse_linked_list", "valid_anagram"],
                optional_problems=["fizz_buzz", "reverse_string"],
                estimated_hours=12,
                skills_gained=["Problem analysis", "Communication", "Basic patterns"],
                assessment_criteria={
                    "problem_approach": "Systematic problem-solving approach",
                    "communication": "Explains thinking clearly",
                    "basic_implementation": "Implements solutions correctly"
                }
            ),

            TrackMilestone(
                id="faang_patterns",
                title="FAANG Interview Patterns",
                description="High-frequency patterns in top tech companies",
                required_problems=["three_sum", "longest_substring", "linked_list_cycle"],
                optional_problems=["container_water", "merge_intervals"],
                prerequisites=["coding_interview_basics"],
                estimated_hours=20,
                skills_gained=["Advanced patterns", "Optimization techniques", "Edge case handling"],
                assessment_criteria={
                    "pattern_recognition": "Quickly identifies problem patterns",
                    "optimization": "Optimizes solutions efficiently",
                    "testing": "Considers comprehensive test cases"
                }
            ),

            TrackMilestone(
                id="system_design_basics",
                title="System Design for Interviews",
                description="Fundamental system design concepts",
                required_problems=["lru_cache", "design_hashmap"],
                optional_problems=["design_twitter", "rate_limiter"],
                prerequisites=["faang_patterns"],
                estimated_hours=25,
                skills_gained=["System thinking", "Scalability", "Design patterns"],
                assessment_criteria={
                    "design_thinking": "Approaches design systematically",
                    "scalability": "Considers scalability factors",
                    "trade_offs": "Discusses design trade-offs"
                }
            ),

            TrackMilestone(
                id="mock_interviews",
                title="Mock Interview Mastery",
                description="Practice under interview conditions",
                required_problems=["random_selection", "timed_challenges"],
                prerequisites=["system_design_basics"],
                estimated_hours=15,
                skills_gained=["Time management", "Stress handling", "Interview communication"],
                assessment_criteria={
                    "time_management": "Solves problems within time limits",
                    "stress_performance": "Maintains quality under pressure",
                    "feedback_incorporation": "Improves based on feedback"
                }
            )
        ]

        return LearningTrack(
            id="interview_preparation",
            type=TrackType.INTERVIEW_PREP,
            title="Technical Interview Mastery",
            description="Comprehensive preparation for technical interviews at top companies",
            target_audience=["Job Seekers", "Career Switchers", "Experienced Developers"],
            prerequisites=["Data structures basics", "Algorithm fundamentals"],
            milestones=milestones,
            estimated_duration_weeks=8,
            difficulty_progression=[
                DifficultyLevel.EASY, DifficultyLevel.MEDIUM_MINUS,
                DifficultyLevel.MEDIUM, DifficultyLevel.HARD_MINUS
            ],
            learning_styles=[LearningStyle.HANDS_ON, LearningStyle.SPACED_REPETITION],
            success_metrics={
                "interview_readiness": "Confident in technical interviews",
                "pattern_mastery": "Recognizes patterns quickly",
                "communication": "Explains solutions clearly",
                "optimization": "Optimizes solutions effectively"
            }
        )

    def _create_pattern_track(self) -> LearningTrack:
        """Create algorithm pattern recognition track"""

        milestones = [
            TrackMilestone(
                id="sliding_window_mastery",
                title="Sliding Window Pattern",
                description="Master the sliding window technique",
                required_problems=["longest_substring", "minimum_window_substring"],
                optional_problems=["max_sliding_window", "substring_concatenation"],
                estimated_hours=10,
                skills_gained=["Window management", "Two pointers", "Optimization"],
                assessment_criteria={
                    "pattern_identification": "Identifies sliding window problems",
                    "implementation": "Implements window logic correctly",
                    "optimization": "Optimizes window operations"
                }
            ),

            TrackMilestone(
                id="two_pointers_mastery",
                title="Two Pointers Technique",
                description="Master two pointers for various scenarios",
                required_problems=["two_sum", "three_sum", "container_water"],
                optional_problems=["four_sum", "two_sum_ii"],
                estimated_hours=12,
                skills_gained=["Pointer manipulation", "Search optimization", "Duplicate handling"],
                assessment_criteria={
                    "pointer_logic": "Manages pointers correctly",
                    "edge_cases": "Handles boundary conditions",
                    "efficiency": "Achieves optimal time complexity"
                }
            ),

            TrackMilestone(
                id="fast_slow_pointers",
                title="Fast & Slow Pointers",
                description="Cycle detection and related algorithms",
                required_problems=["linked_list_cycle", "find_duplicate_number"],
                optional_problems=["happy_number", "circular_array_loop"],
                prerequisites=["two_pointers_mastery"],
                estimated_hours=8,
                skills_gained=["Cycle detection", "Mathematical algorithms", "Space optimization"],
                assessment_criteria={
                    "cycle_detection": "Detects cycles efficiently",
                    "mathematical_insight": "Understands underlying math",
                    "space_efficiency": "Achieves O(1) space solutions"
                }
            )
        ]

        return LearningTrack(
            id="algorithm_patterns",
            type=TrackType.ALGORITHM_PATTERN,
            title="Algorithm Pattern Mastery",
            description="Master fundamental algorithmic patterns for efficient problem solving",
            target_audience=["Algorithm Enthusiasts", "Competitive Programmers", "Interview Candidates"],
            prerequisites=["Basic programming", "Understanding of arrays and pointers"],
            milestones=milestones,
            estimated_duration_weeks=6,
            difficulty_progression=[
                DifficultyLevel.EASY_PLUS, DifficultyLevel.MEDIUM,
                DifficultyLevel.MEDIUM_PLUS, DifficultyLevel.HARD_MINUS
            ],
            learning_styles=[LearningStyle.HANDS_ON, LearningStyle.THEORETICAL],
            success_metrics={
                "pattern_recognition": "Quickly identifies applicable patterns",
                "implementation_speed": "Implements patterns efficiently",
                "pattern_adaptation": "Adapts patterns to new problems",
                "teaching_ability": "Can explain patterns to others"
            }
        )

    def _create_optimization_track(self) -> LearningTrack:
        """Create performance optimization track"""

        milestones = [
            TrackMilestone(
                id="time_complexity_optimization",
                title="Time Complexity Optimization",
                description="Master techniques to improve time complexity",
                required_problems=["two_sum", "three_sum"],
                optional_problems=["four_sum", "longest_substring"],
                estimated_hours=15,
                skills_gained=["Big O analysis", "Algorithm selection", "Performance profiling"],
                assessment_criteria={
                    "complexity_analysis": "Analyzes time complexity correctly",
                    "optimization_techniques": "Applies optimization strategies",
                    "performance_measurement": "Measures performance improvements"
                }
            ),

            TrackMilestone(
                id="space_complexity_optimization",
                title="Space Complexity Optimization",
                description="Minimize space usage while maintaining efficiency",
                required_problems=["reverse_linked_list", "binary_tree_inorder"],
                optional_problems=["merge_sort_inplace", "quick_sort_optimization"],
                prerequisites=["time_complexity_optimization"],
                estimated_hours=12,
                skills_gained=["Memory management", "In-place algorithms", "Space-time tradeoffs"],
                assessment_criteria={
                    "space_analysis": "Analyzes space complexity accurately",
                    "memory_optimization": "Reduces memory usage effectively",
                    "tradeoff_understanding": "Balances time vs space tradeoffs"
                }
            )
        ]

        return LearningTrack(
            id="performance_optimization",
            type=TrackType.PERFORMANCE_OPTIMIZATION,
            title="Performance Optimization Mastery",
            description="Advanced techniques for optimizing algorithm performance",
            target_audience=["Senior Developers", "Performance Engineers", "System Architects"],
            prerequisites=["Strong algorithm background", "Understanding of complexity analysis"],
            milestones=milestones,
            estimated_duration_weeks=4,
            difficulty_progression=[
                DifficultyLevel.MEDIUM, DifficultyLevel.MEDIUM_PLUS,
                DifficultyLevel.HARD_MINUS, DifficultyLevel.HARD
            ],
            learning_styles=[LearningStyle.THEORETICAL, LearningStyle.PROJECT_BASED],
            success_metrics={
                "optimization_skills": "Consistently optimizes solutions",
                "performance_analysis": "Accurately analyzes performance",
                "real_world_application": "Applies optimizations to real systems",
                "teaching_optimization": "Mentors others in optimization"
            }
        )

    def enroll_user(self, user_id: str, track_id: str) -> bool:
        """Enroll user in a learning track"""
        if track_id not in self.tracks:
            return False

        if user_id not in self.user_progress:
            self.user_progress[user_id] = []

        # Check if already enrolled
        for progress in self.user_progress[user_id]:
            if progress.track_id == track_id:
                return False  # Already enrolled

        track = self.tracks[track_id]
        progress = TrackProgress(
            user_id=user_id,
            track_id=track_id,
            current_milestone=0,
            completed_milestones=set(),
            milestone_scores={},
            start_date=datetime.now(),
            estimated_completion=datetime.now(),  # Calculate based on track duration
            actual_time_spent=0,
            last_activity=datetime.now()
        )

        self.user_progress[user_id].append(progress)
        return True

    def get_next_problems(self, user_id: str, track_id: str) -> List[Tuple[Problem, str]]:
        """Get next problems for user in specific track"""
        progress = self._get_user_track_progress(user_id, track_id)
        if not progress:
            return []

        track = self.tracks[track_id]
        if progress.current_milestone >= len(track.milestones):
            return []  # Track completed

        current_milestone = track.milestones[progress.current_milestone]
        problems_with_context = []

        # Get required problems not yet completed
        for problem_id in current_milestone.required_problems:
            if problem_id in self.problem_matrix.problems:
                problem = self.problem_matrix.problems[problem_id]
                context = f"Required for milestone: {current_milestone.title}"
                problems_with_context.append((problem, context))

        # Add optional problems if user is progressing well
        milestone_score = progress.milestone_scores.get(current_milestone.id, 0)
        if milestone_score > 0.7:  # Good performance, add optional challenges
            for problem_id in current_milestone.optional_problems:
                if problem_id in self.problem_matrix.problems:
                    problem = self.problem_matrix.problems[problem_id]
                    context = f"Optional challenge for: {current_milestone.title}"
                    problems_with_context.append((problem, context))

        return problems_with_context[:5]  # Limit to 5 problems

    def update_milestone_progress(self, user_id: str, track_id: str,
                                problem_id: str, solved: bool, performance_score: float):
        """Update progress on milestone problems"""
        progress = self._get_user_track_progress(user_id, track_id)
        if not progress:
            return

        track = self.tracks[track_id]
        current_milestone = track.milestones[progress.current_milestone]

        # Update milestone score
        if current_milestone.id not in progress.milestone_scores:
            progress.milestone_scores[current_milestone.id] = 0.0

        # Simple scoring: average of problem performances
        milestone_problems = current_milestone.required_problems + current_milestone.optional_problems
        problem_scores = progress.milestone_scores.get(f"{current_milestone.id}_problems", {})
        if isinstance(problem_scores, dict):
            problem_scores[problem_id] = performance_score
        else:
            problem_scores = {problem_id: performance_score}

        progress.milestone_scores[f"{current_milestone.id}_problems"] = problem_scores
        progress.milestone_scores[current_milestone.id] = sum(problem_scores.values()) / len(problem_scores)

        # Check if milestone is completed
        required_completed = all(
            pid in problem_scores and problem_scores[pid] >= 0.6
            for pid in current_milestone.required_problems
        )

        if required_completed and progress.milestone_scores[current_milestone.id] >= 0.7:
            progress.completed_milestones.add(current_milestone.id)
            progress.current_milestone += 1

        progress.last_activity = datetime.now()

    def get_track_recommendations(self, user_id: str, learner_profile: LearnerProfile) -> List[Tuple[LearningTrack, str]]:
        """Recommend tracks based on user profile and goals"""
        recommendations = []

        # Analyze user's current level and goals
        performance_level = learner_profile.current_performance_level

        # Recommend based on performance level
        if performance_level in [PerformanceLevel.STRUGGLING, PerformanceLevel.LEARNING]:
            track = self.tracks.get("data_structure_mastery")
            if track:
                recommendations.append((
                    track,
                    "Build solid foundations with comprehensive data structure mastery"
                ))

        if performance_level in [PerformanceLevel.PROFICIENT, PerformanceLevel.MASTERING]:
            track = self.tracks.get("interview_preparation")
            if track:
                recommendations.append((
                    track,
                    "Ready for interview preparation with advanced problem solving"
                ))

        # Recommend based on goals
        if "interview" in learner_profile.target_goals:
            track = self.tracks.get("interview_preparation")
            if track:
                recommendations.append((
                    track,
                    "Targeted preparation for technical interviews"
                ))

        if "algorithms" in learner_profile.target_goals:
            track = self.tracks.get("algorithm_patterns")
            if track:
                recommendations.append((
                    track,
                    "Master algorithmic patterns for efficient problem solving"
                ))

        if "optimization" in learner_profile.target_goals:
            track = self.tracks.get("performance_optimization")
            if track:
                recommendations.append((
                    track,
                    "Advanced performance optimization techniques"
                ))

        return recommendations

    def _get_user_track_progress(self, user_id: str, track_id: str) -> Optional[TrackProgress]:
        """Get user's progress in specific track"""
        if user_id not in self.user_progress:
            return None

        for progress in self.user_progress[user_id]:
            if progress.track_id == track_id:
                return progress

        return None

    def get_track_analytics(self, track_id: str) -> Dict:
        """Get analytics for a specific track"""
        if track_id not in self.tracks:
            return {}

        track = self.tracks[track_id]
        enrolled_users = []

        for user_id, progress_list in self.user_progress.items():
            for progress in progress_list:
                if progress.track_id == track_id:
                    enrolled_users.append(progress)

        if not enrolled_users:
            return {
                "track_title": track.title,
                "enrolled_users": 0,
                "completion_rate": 0,
                "average_time_to_complete": 0,
                "milestone_completion_rates": {}
            }

        completed_tracks = len([p for p in enrolled_users if len(p.completed_milestones) == len(track.milestones)])
        completion_rate = completed_tracks / len(enrolled_users)

        milestone_completion = {}
        for milestone in track.milestones:
            completed = len([p for p in enrolled_users if milestone.id in p.completed_milestones])
            milestone_completion[milestone.title] = completed / len(enrolled_users)

        return {
            "track_title": track.title,
            "enrolled_users": len(enrolled_users),
            "completion_rate": completion_rate,
            "average_time_to_complete": sum(p.actual_time_spent for p in enrolled_users) / len(enrolled_users),
            "milestone_completion_rates": milestone_completion
        }

# Example usage
if __name__ == "__main__":
    from ..cross_reference.problem_matrix import create_comprehensive_problem_set

    # Create systems
    matrix = create_comprehensive_problem_set()
    track_system = LearningTrackSystem(matrix)

    # Test track recommendations
    test_profile = LearnerProfile(
        user_id="test_user",
        completed_problems=set(),
        attempt_history=[],
        current_performance_level=PerformanceLevel.LEARNING,
        weak_areas=["arrays"],
        strong_areas=[],
        preferred_learning_style="visual",
        target_goals=["interview", "algorithms"]
    )

    recommendations = track_system.get_track_recommendations("test_user", test_profile)

    print("=== Track Recommendations ===")
    for track, reason in recommendations:
        print(f"{track.title}: {reason}")

    print("\n=== Available Tracks ===")
    for track_id, track in track_system.tracks.items():
        print(f"{track.title} ({track.estimated_duration_weeks} weeks)")
        print(f"  Target: {', '.join(track.target_audience)}")
        print(f"  Milestones: {len(track.milestones)}")
        print()