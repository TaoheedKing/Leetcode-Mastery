"""
Adaptive Difficulty System
Dynamic problem selection based on learner performance
"""

from typing import Dict, List, Tuple, Set
from dataclasses import dataclass
from enum import Enum
import json
from datetime import datetime, timedelta

from ..cross_reference.problem_matrix import Problem, DifficultyLevel, ProblemMatrix

class PerformanceLevel(Enum):
    STRUGGLING = "struggling"
    LEARNING = "learning"
    PROFICIENT = "proficient"
    MASTERING = "mastering"

@dataclass
class AttemptResult:
    problem_id: str
    solved: bool
    time_taken: int  # minutes
    hints_used: int
    attempts: int
    timestamp: datetime

@dataclass
class LearnerProfile:
    user_id: str
    completed_problems: Set[str]
    attempt_history: List[AttemptResult]
    current_performance_level: PerformanceLevel
    weak_areas: List[str]
    strong_areas: List[str]
    preferred_learning_style: str
    target_goals: List[str]

class AdaptiveDifficultySystem:
    def __init__(self, problem_matrix: ProblemMatrix):
        self.problem_matrix = problem_matrix
        self.learner_profiles: Dict[str, LearnerProfile] = {}

    def calculate_performance_level(self, user_id: str) -> PerformanceLevel:
        """Calculate current performance level based on recent attempts"""
        if user_id not in self.learner_profiles:
            return PerformanceLevel.LEARNING

        profile = self.learner_profiles[user_id]
        recent_attempts = [a for a in profile.attempt_history
                          if a.timestamp > datetime.now() - timedelta(days=7)]

        if not recent_attempts:
            return PerformanceLevel.LEARNING

        # Calculate success rate
        success_rate = sum(1 for a in recent_attempts if a.solved) / len(recent_attempts)

        # Calculate average hints used
        avg_hints = sum(a.hints_used for a in recent_attempts) / len(recent_attempts)

        # Calculate average attempts per problem
        avg_attempts = sum(a.attempts for a in recent_attempts) / len(recent_attempts)

        # Performance scoring
        if success_rate >= 0.8 and avg_hints <= 1 and avg_attempts <= 1.5:
            return PerformanceLevel.MASTERING
        elif success_rate >= 0.6 and avg_hints <= 2 and avg_attempts <= 2:
            return PerformanceLevel.PROFICIENT
        elif success_rate >= 0.3:
            return PerformanceLevel.LEARNING
        else:
            return PerformanceLevel.STRUGGLING

    def get_adaptive_difficulty(self, base_difficulty: DifficultyLevel,
                               performance_level: PerformanceLevel) -> DifficultyLevel:
        """Adjust difficulty based on performance level"""
        difficulty_map = {
            DifficultyLevel.EASY_MINUS: 1,
            DifficultyLevel.EASY: 2,
            DifficultyLevel.EASY_PLUS: 3,
            DifficultyLevel.MEDIUM_MINUS: 4,
            DifficultyLevel.MEDIUM: 5,
            DifficultyLevel.MEDIUM_PLUS: 6,
            DifficultyLevel.HARD_MINUS: 7,
            DifficultyLevel.HARD: 8,
            DifficultyLevel.HARD_PLUS: 9
        }

        reverse_map = {v: k for k, v in difficulty_map.items()}
        base_level = difficulty_map[base_difficulty]

        # Adjust based on performance
        if performance_level == PerformanceLevel.STRUGGLING:
            adjusted_level = max(1, base_level - 2)
        elif performance_level == PerformanceLevel.LEARNING:
            adjusted_level = max(1, base_level - 1)
        elif performance_level == PerformanceLevel.PROFICIENT:
            adjusted_level = base_level
        else:  # MASTERING
            adjusted_level = min(9, base_level + 1)

        return reverse_map[adjusted_level]

    def recommend_problems(self, user_id: str, count: int = 5) -> List[Tuple[Problem, str]]:
        """Recommend problems with reasoning"""
        if user_id not in self.learner_profiles:
            # New user - start with easy fundamentals
            problems = self.problem_matrix.get_problems_by_difficulty(DifficultyLevel.EASY)
            return [(p, "Starting with fundamentals") for p in problems[:count]]

        profile = self.learner_profiles[user_id]
        performance_level = self.calculate_performance_level(user_id)

        recommendations = []

        # Strategy 1: Address weak areas
        if profile.weak_areas:
            for weak_area in profile.weak_areas[:2]:
                weak_problems = self._get_problems_for_weak_area(weak_area, profile)
                if weak_problems:
                    adjusted_difficulty = self.get_adaptive_difficulty(
                        weak_problems[0].difficulty, performance_level
                    )
                    suitable_problems = [p for p in weak_problems
                                       if p.difficulty == adjusted_difficulty]
                    if suitable_problems:
                        recommendations.append((
                            suitable_problems[0],
                            f"Addressing weak area: {weak_area}"
                        ))

        # Strategy 2: Progressive difficulty in strong areas
        if profile.strong_areas and len(recommendations) < count:
            for strong_area in profile.strong_areas:
                strong_problems = self._get_problems_for_strong_area(strong_area, profile)
                if strong_problems:
                    # Slightly increase difficulty in strong areas
                    base_difficulty = strong_problems[0].difficulty
                    adjusted_difficulty = self.get_adaptive_difficulty(
                        base_difficulty, PerformanceLevel.PROFICIENT
                    )
                    suitable_problems = [p for p in strong_problems
                                       if p.difficulty == adjusted_difficulty]
                    if suitable_problems:
                        recommendations.append((
                            suitable_problems[0],
                            f"Building on strength: {strong_area}"
                        ))

        # Strategy 3: Prerequisites for target goals
        if profile.target_goals and len(recommendations) < count:
            for goal in profile.target_goals:
                goal_problems = self._get_problems_for_goal(goal, profile)
                if goal_problems:
                    recommendations.append((
                        goal_problems[0],
                        f"Working toward goal: {goal}"
                    ))

        # Strategy 4: Fill with adaptive general recommendations
        while len(recommendations) < count:
            general_problems = self._get_general_recommendations(profile, performance_level)
            if general_problems:
                recommendations.append((
                    general_problems[0],
                    "General skill building"
                ))
            else:
                break

        return recommendations[:count]

    def _get_problems_for_weak_area(self, weak_area: str, profile: LearnerProfile) -> List[Problem]:
        """Get problems to address weak areas"""
        # This would be implemented based on weak area categorization
        # For now, return problems not in completed set
        all_problems = list(self.problem_matrix.problems.values())
        return [p for p in all_problems if p.id not in profile.completed_problems][:3]

    def _get_problems_for_strong_area(self, strong_area: str, profile: LearnerProfile) -> List[Problem]:
        """Get problems to build on strong areas"""
        all_problems = list(self.problem_matrix.problems.values())
        return [p for p in all_problems if p.id not in profile.completed_problems][:3]

    def _get_problems_for_goal(self, goal: str, profile: LearnerProfile) -> List[Problem]:
        """Get problems aligned with target goals"""
        all_problems = list(self.problem_matrix.problems.values())
        return [p for p in all_problems if p.id not in profile.completed_problems][:3]

    def _get_general_recommendations(self, profile: LearnerProfile,
                                   performance_level: PerformanceLevel) -> List[Problem]:
        """Get general problem recommendations"""
        all_problems = list(self.problem_matrix.problems.values())
        available_problems = [p for p in all_problems if p.id not in profile.completed_problems]

        # Sort by prerequisite satisfaction
        def prereq_score(problem):
            satisfied = sum(1 for prereq in problem.prerequisites
                          if prereq in profile.completed_problems)
            total = len(problem.prerequisites)
            return satisfied / max(total, 1)

        available_problems.sort(key=prereq_score, reverse=True)
        return available_problems[:5]

    def record_attempt(self, user_id: str, attempt_result: AttemptResult):
        """Record a problem attempt and update profile"""
        if user_id not in self.learner_profiles:
            self.learner_profiles[user_id] = LearnerProfile(
                user_id=user_id,
                completed_problems=set(),
                attempt_history=[],
                current_performance_level=PerformanceLevel.LEARNING,
                weak_areas=[],
                strong_areas=[],
                preferred_learning_style="visual",
                target_goals=[]
            )

        profile = self.learner_profiles[user_id]
        profile.attempt_history.append(attempt_result)

        if attempt_result.solved:
            profile.completed_problems.add(attempt_result.problem_id)

        # Update performance level
        profile.current_performance_level = self.calculate_performance_level(user_id)

        # Update weak/strong areas based on recent performance
        self._update_skill_areas(profile)

    def _update_skill_areas(self, profile: LearnerProfile):
        """Update weak and strong areas based on performance"""
        # Group attempts by problem characteristics
        recent_attempts = [a for a in profile.attempt_history
                          if a.timestamp > datetime.now() - timedelta(days=14)]

        # This would analyze patterns in the attempts to identify weak/strong areas
        # For now, simplified implementation
        structure_performance = {}
        pattern_performance = {}

        for attempt in recent_attempts:
            if attempt.problem_id in self.problem_matrix.problems:
                problem = self.problem_matrix.problems[attempt.problem_id]

                # Track structure performance
                structure = problem.primary_structure.value
                if structure not in structure_performance:
                    structure_performance[structure] = []
                structure_performance[structure].append(attempt.solved)

                # Track pattern performance
                for pattern in problem.algorithm_patterns:
                    pattern_name = pattern.value
                    if pattern_name not in pattern_performance:
                        pattern_performance[pattern_name] = []
                    pattern_performance[pattern_name].append(attempt.solved)

        # Identify weak areas (success rate < 50%)
        weak_areas = []
        for area, results in {**structure_performance, **pattern_performance}.items():
            if len(results) >= 3:  # Need at least 3 attempts to judge
                success_rate = sum(results) / len(results)
                if success_rate < 0.5:
                    weak_areas.append(area)

        # Identify strong areas (success rate > 80%)
        strong_areas = []
        for area, results in {**structure_performance, **pattern_performance}.items():
            if len(results) >= 3:
                success_rate = sum(results) / len(results)
                if success_rate > 0.8:
                    strong_areas.append(area)

        profile.weak_areas = weak_areas
        profile.strong_areas = strong_areas

    def get_difficulty_progression(self, user_id: str) -> List[DifficultyLevel]:
        """Get recommended difficulty progression for user"""
        performance_level = self.calculate_performance_level(user_id)

        progressions = {
            PerformanceLevel.STRUGGLING: [
                DifficultyLevel.EASY_MINUS,
                DifficultyLevel.EASY,
                DifficultyLevel.EASY_PLUS
            ],
            PerformanceLevel.LEARNING: [
                DifficultyLevel.EASY,
                DifficultyLevel.EASY_PLUS,
                DifficultyLevel.MEDIUM_MINUS
            ],
            PerformanceLevel.PROFICIENT: [
                DifficultyLevel.EASY_PLUS,
                DifficultyLevel.MEDIUM_MINUS,
                DifficultyLevel.MEDIUM,
                DifficultyLevel.MEDIUM_PLUS
            ],
            PerformanceLevel.MASTERING: [
                DifficultyLevel.MEDIUM,
                DifficultyLevel.MEDIUM_PLUS,
                DifficultyLevel.HARD_MINUS,
                DifficultyLevel.HARD,
                DifficultyLevel.HARD_PLUS
            ]
        }

        return progressions.get(performance_level, [DifficultyLevel.EASY])

    def export_profile(self, user_id: str) -> Dict:
        """Export learner profile for analysis"""
        if user_id not in self.learner_profiles:
            return {}

        profile = self.learner_profiles[user_id]
        return {
            'user_id': profile.user_id,
            'completed_problems': list(profile.completed_problems),
            'current_performance_level': profile.current_performance_level.value,
            'weak_areas': profile.weak_areas,
            'strong_areas': profile.strong_areas,
            'total_attempts': len(profile.attempt_history),
            'success_rate': sum(1 for a in profile.attempt_history if a.solved) / len(profile.attempt_history) if profile.attempt_history else 0,
            'recent_performance': self.calculate_performance_level(user_id).value
        }

# Example usage and testing
if __name__ == "__main__":
    from ..cross_reference.problem_matrix import create_comprehensive_problem_set

    # Create systems
    matrix = create_comprehensive_problem_set()
    adaptive_system = AdaptiveDifficultySystem(matrix)

    # Simulate user attempts
    user_id = "test_user"

    # Record some attempts
    attempts = [
        AttemptResult("two_sum", True, 15, 1, 2, datetime.now() - timedelta(days=5)),
        AttemptResult("three_sum", False, 45, 3, 4, datetime.now() - timedelta(days=4)),
        AttemptResult("container_water", True, 20, 2, 2, datetime.now() - timedelta(days=3)),
        AttemptResult("longest_substring", True, 25, 1, 1, datetime.now() - timedelta(days=2)),
        AttemptResult("valid_anagram", True, 10, 0, 1, datetime.now() - timedelta(days=1))
    ]

    for attempt in attempts:
        adaptive_system.record_attempt(user_id, attempt)

    # Get recommendations
    recommendations = adaptive_system.recommend_problems(user_id)

    print("=== User Profile ===")
    profile_data = adaptive_system.export_profile(user_id)
    for key, value in profile_data.items():
        print(f"{key}: {value}")

    print("\n=== Recommendations ===")
    for problem, reason in recommendations:
        print(f"{problem.title} ({problem.difficulty.value}) - {reason}")

    print("\n=== Difficulty Progression ===")
    progression = adaptive_system.get_difficulty_progression(user_id)
    print([d.value for d in progression])