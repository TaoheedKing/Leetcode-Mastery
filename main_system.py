"""
Complete LeetCode Data Structures Mastery System
Integrated system combining all components for comprehensive learning
"""

from typing import Dict, List, Optional, Tuple
from datetime import datetime

# Import all subsystems
from 02_practice_problems.cross_reference.problem_matrix import create_comprehensive_problem_set, ProblemMatrix
from 02_practice_problems.by_difficulty.adaptive_difficulty import AdaptiveDifficultySystem, LearnerProfile, PerformanceLevel
from 03_learning_tracks.learning_track_system import LearningTrackSystem, TrackType
from 06_assessments.competency_system import CompetencyMilestoneSystem, CompetencyLevel
from 04_visual_aids.universal_visual_system import UniversalVisualLearningSystem, LearningStyle
from 05_interview_prep.interview_system import InterviewPreparationSystem, SpacedRepetitionSystem

class LeetCodeMasterySystem:
    """
    Comprehensive system integrating all components for complete LeetCode mastery
    """

    def __init__(self):
        # Initialize core problem matrix
        self.problem_matrix = create_comprehensive_problem_set()

        # Initialize all subsystems
        self.adaptive_difficulty = AdaptiveDifficultySystem(self.problem_matrix)
        self.learning_tracks = LearningTrackSystem(self.problem_matrix)
        self.competency_system = CompetencyMilestoneSystem()
        self.visual_system = UniversalVisualLearningSystem()
        self.interview_system = InterviewPreparationSystem(self.problem_matrix)
        self.spaced_repetition = SpacedRepetitionSystem()

        # User data storage
        self.user_profiles: Dict[str, Dict] = {}

    def onboard_new_user(self, user_id: str, goals: List[str],
                        learning_style: List[LearningStyle],
                        experience_level: str,
                        target_companies: List[str] = None,
                        timeline_weeks: int = 12) -> Dict:
        """Complete onboarding process for new users"""

        # Create comprehensive user profile
        user_profile = {
            "user_id": user_id,
            "goals": goals,
            "learning_style": learning_style,
            "experience_level": experience_level,
            "target_companies": target_companies or [],
            "timeline_weeks": timeline_weeks,
            "start_date": datetime.now(),
            "current_track": None,
            "learning_plan": None,
            "interview_plan": None
        }

        # Initialize learner profile for adaptive system
        performance_level = self._map_experience_to_performance(experience_level)
        learner_profile = LearnerProfile(
            user_id=user_id,
            completed_problems=set(),
            attempt_history=[],
            current_performance_level=performance_level,
            weak_areas=[],
            strong_areas=[],
            preferred_learning_style="visual",
            target_goals=goals
        )

        # Store profile
        self.user_profiles[user_id] = user_profile

        # Generate personalized recommendations
        recommendations = self.get_personalized_recommendations(user_id)

        return {
            "user_profile": user_profile,
            "recommendations": recommendations,
            "next_steps": self._generate_next_steps(user_id)
        }

    def get_personalized_recommendations(self, user_id: str) -> Dict:
        """Get comprehensive personalized recommendations"""

        if user_id not in self.user_profiles:
            return {"error": "User not found"}

        user_profile = self.user_profiles[user_id]
        learner_profile = self._get_learner_profile(user_id)

        recommendations = {}

        # 1. Learning Track Recommendations
        track_recommendations = self.learning_tracks.get_track_recommendations(user_id, learner_profile)
        recommendations["learning_tracks"] = [
            {"track": track.title, "reason": reason}
            for track, reason in track_recommendations
        ]

        # 2. Problem Recommendations
        problem_recommendations = self.adaptive_difficulty.recommend_problems(user_id, 5)
        recommendations["next_problems"] = [
            {"problem": problem.title, "reason": reason}
            for problem, reason in problem_recommendations
        ]

        # 3. Competency Goals
        competency_goals = self.competency_system.get_next_competency_goals(user_id)
        recommendations["competency_goals"] = [
            {"requirement": req.title, "reason": reason}
            for req, reason in competency_goals[:3]
        ]

        # 4. Interview Preparation (if applicable)
        if "interview" in user_profile["goals"] and user_profile["target_companies"]:
            interview_prep = {}
            for company in user_profile["target_companies"][:2]:
                company_prep = self.interview_system.get_company_specific_preparation(company)
                if "error" not in company_prep:
                    interview_prep[company] = {
                        "style": company_prep["interview_style"],
                        "focus": company_prep["preparation_focus"],
                        "top_questions": company_prep["top_questions"][:3]
                    }
            recommendations["interview_prep"] = interview_prep

        # 5. Spaced Repetition Due Cards
        due_cards = self.spaced_repetition.get_due_cards(user_id)
        recommendations["spaced_repetition"] = {
            "due_count": len(due_cards),
            "due_problems": [card.problem_id for card in due_cards[:5]]
        }

        return recommendations

    def start_learning_session(self, user_id: str, session_type: str = "adaptive") -> Dict:
        """Start a personalized learning session"""

        if user_id not in self.user_profiles:
            return {"error": "User not found"}

        session_data = {
            "session_id": f"session_{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "user_id": user_id,
            "session_type": session_type,
            "start_time": datetime.now(),
            "problems": [],
            "visual_aids": [],
            "learning_objectives": []
        }

        if session_type == "adaptive":
            # Get adaptive problem recommendations
            problems = self.adaptive_difficulty.recommend_problems(user_id, 3)
            session_data["problems"] = [
                {
                    "problem": problem.title,
                    "difficulty": problem.difficulty.value,
                    "reason": reason,
                    "visual_plan": self.visual_system.generate_comprehensive_visual_plan(problem).export_visual_plan(problem.id)
                }
                for problem, reason in problems
            ]

        elif session_type == "spaced_repetition":
            # Get due cards for review
            due_cards = self.spaced_repetition.get_due_cards(user_id)
            session_data["problems"] = [
                {
                    "problem_id": card.problem_id,
                    "mastery_level": card.mastery_level,
                    "last_performance": card.last_performance,
                    "review_count": card.total_reviews
                }
                for card in due_cards[:5]
            ]

        elif session_type == "interview_practice":
            # Get interview-specific problems
            user_profile = self.user_profiles[user_id]
            if user_profile["target_companies"]:
                company = user_profile["target_companies"][0]
                company_prep = self.interview_system.get_company_specific_preparation(company)
                if "error" not in company_prep:
                    session_data["problems"] = company_prep["top_questions"][:3]

        return session_data

    def complete_problem_attempt(self, user_id: str, problem_id: str,
                                solution: str, time_taken: int,
                                hints_used: int, solved: bool) -> Dict:
        """Record and process a problem attempt"""

        # Record attempt in adaptive system
        from by_difficulty.adaptive_difficulty import AttemptResult
        attempt = AttemptResult(
            problem_id=problem_id,
            solved=solved,
            time_taken=time_taken,
            hints_used=hints_used,
            attempts=1,
            timestamp=datetime.now()
        )

        self.adaptive_difficulty.record_attempt(user_id, attempt)

        # Update spaced repetition if card exists
        card_id = f"{user_id}_{problem_id}"
        if card_id in self.spaced_repetition.cards:
            performance = 0.8 if solved else 0.3
            self.spaced_repetition.review_card(card_id, performance)
        else:
            # Create new card for future review
            self.spaced_repetition.create_card(user_id, problem_id)

        # Get updated recommendations
        updated_recommendations = self.get_personalized_recommendations(user_id)

        return {
            "attempt_recorded": True,
            "performance_level": self.adaptive_difficulty.calculate_performance_level(user_id).value,
            "updated_recommendations": updated_recommendations,
            "next_problems": updated_recommendations.get("next_problems", [])[:3]
        }

    def get_comprehensive_progress_report(self, user_id: str) -> Dict:
        """Generate comprehensive progress report"""

        if user_id not in self.user_profiles:
            return {"error": "User not found"}

        report = {
            "user_id": user_id,
            "generated_at": datetime.now().isoformat(),
            "overall_progress": {}
        }

        # 1. Adaptive Learning Progress
        adaptive_profile = self.adaptive_difficulty.export_profile(user_id)
        report["adaptive_learning"] = adaptive_profile

        # 2. Competency Progress
        competency_report = self.competency_system.generate_competency_report(user_id)
        report["competency_milestones"] = competency_report

        # 3. Interview Preparation Progress
        interview_analytics = self.interview_system.get_interview_analytics(user_id)
        report["interview_preparation"] = interview_analytics

        # 4. Spaced Repetition Statistics
        sr_stats = self.spaced_repetition.get_learning_statistics(user_id)
        report["spaced_repetition"] = sr_stats

        # 5. Learning Track Progress
        user_profile = self.user_profiles[user_id]
        if user_profile.get("current_track"):
            track_analytics = self.learning_tracks.get_track_analytics(user_profile["current_track"])
            report["learning_track"] = track_analytics

        # 6. Overall Assessment
        report["overall_assessment"] = self._calculate_overall_assessment(report)

        return report

    def _map_experience_to_performance(self, experience_level: str) -> PerformanceLevel:
        """Map experience level to performance level"""
        mapping = {
            "beginner": PerformanceLevel.LEARNING,
            "intermediate": PerformanceLevel.PROFICIENT,
            "advanced": PerformanceLevel.MASTERING,
            "expert": PerformanceLevel.MASTERING
        }
        return mapping.get(experience_level.lower(), PerformanceLevel.LEARNING)

    def _get_learner_profile(self, user_id: str) -> LearnerProfile:
        """Get or create learner profile"""
        if user_id in self.adaptive_difficulty.learner_profiles:
            return self.adaptive_difficulty.learner_profiles[user_id]

        # Create default profile
        user_profile = self.user_profiles.get(user_id, {})
        return LearnerProfile(
            user_id=user_id,
            completed_problems=set(),
            attempt_history=[],
            current_performance_level=PerformanceLevel.LEARNING,
            weak_areas=[],
            strong_areas=[],
            preferred_learning_style="visual",
            target_goals=user_profile.get("goals", [])
        )

    def _generate_next_steps(self, user_id: str) -> List[str]:
        """Generate personalized next steps"""
        user_profile = self.user_profiles[user_id]

        next_steps = [
            "Complete initial assessment problems to calibrate difficulty",
            "Choose a learning track based on your goals",
            "Start with foundational problems in your weak areas"
        ]

        if "interview" in user_profile["goals"]:
            next_steps.append("Begin mock interview practice")

        if user_profile["target_companies"]:
            next_steps.append(f"Study {user_profile['target_companies'][0]}-specific interview patterns")

        return next_steps

    def _calculate_overall_assessment(self, report: Dict) -> Dict:
        """Calculate overall learning assessment"""

        scores = []

        # Adaptive learning score
        if "success_rate" in report.get("adaptive_learning", {}):
            scores.append(report["adaptive_learning"]["success_rate"])

        # Competency score
        if "success_rate" in report.get("competency_milestones", {}):
            scores.append(report["competency_milestones"]["success_rate"])

        # Interview readiness score
        if "average_overall_score" in report.get("interview_preparation", {}):
            scores.append(report["interview_preparation"]["average_overall_score"])

        # Spaced repetition retention score
        if "retention_rate" in report.get("spaced_repetition", {}):
            scores.append(report["spaced_repetition"]["retention_rate"])

        overall_score = sum(scores) / len(scores) if scores else 0

        if overall_score >= 0.8:
            level = "Expert"
            recommendation = "Ready for advanced challenges and leadership roles"
        elif overall_score >= 0.6:
            level = "Proficient"
            recommendation = "Continue practicing complex problems and system design"
        elif overall_score >= 0.4:
            level = "Developing"
            recommendation = "Focus on consistent practice and pattern recognition"
        else:
            level = "Beginner"
            recommendation = "Build strong foundations with basic problems"

        return {
            "overall_score": overall_score,
            "proficiency_level": level,
            "recommendation": recommendation,
            "component_scores": {
                "adaptive_learning": scores[0] if len(scores) > 0 else 0,
                "competency": scores[1] if len(scores) > 1 else 0,
                "interview_prep": scores[2] if len(scores) > 2 else 0,
                "retention": scores[3] if len(scores) > 3 else 0
            }
        }

    def export_full_system_state(self) -> Dict:
        """Export complete system state for backup/analysis"""

        return {
            "system_version": "1.0",
            "export_timestamp": datetime.now().isoformat(),
            "total_problems": len(self.problem_matrix.problems),
            "total_users": len(self.user_profiles),
            "system_components": {
                "problem_matrix": "Comprehensive cross-referenced problem database",
                "adaptive_difficulty": "Performance-based problem recommendation",
                "learning_tracks": "Structured learning pathways",
                "competency_system": "Skill assessment and milestones",
                "visual_system": "Universal visual learning aids",
                "interview_prep": "Company-specific interview preparation",
                "spaced_repetition": "Long-term retention system"
            },
            "statistics": {
                "problems_by_difficulty": self._get_problem_distribution(),
                "learning_tracks_available": len(self.learning_tracks.tracks),
                "competency_requirements": len(self.competency_system.requirements),
                "interview_questions": len(self.interview_system.interview_questions),
                "spaced_repetition_cards": len(self.spaced_repetition.cards)
            }
        }

    def _get_problem_distribution(self) -> Dict:
        """Get distribution of problems by difficulty"""
        distribution = {}
        for problem in self.problem_matrix.problems.values():
            difficulty = problem.difficulty.value
            distribution[difficulty] = distribution.get(difficulty, 0) + 1
        return distribution

# Example comprehensive usage
if __name__ == "__main__":
    # Initialize the complete system
    mastery_system = LeetCodeMasterySystem()

    # Onboard a new user
    user_id = "demo_user"
    onboarding_result = mastery_system.onboard_new_user(
        user_id=user_id,
        goals=["interview", "algorithms", "system_design"],
        learning_style=[LearningStyle.VISUAL_SPATIAL, LearningStyle.HANDS_ON],
        experience_level="intermediate",
        target_companies=["Google", "Facebook"],
        timeline_weeks=10
    )

    print("=== User Onboarded ===")
    print(f"User ID: {onboarding_result['user_profile']['user_id']}")
    print(f"Goals: {onboarding_result['user_profile']['goals']}")
    print(f"Next steps: {onboarding_result['next_steps']}")

    print("\n=== Personalized Recommendations ===")
    recommendations = onboarding_result['recommendations']
    print(f"Learning tracks: {len(recommendations['learning_tracks'])}")
    print(f"Next problems: {len(recommendations['next_problems'])}")
    print(f"Competency goals: {len(recommendations['competency_goals'])}")

    print("\n=== Learning Session ===")
    session = mastery_system.start_learning_session(user_id, "adaptive")
    print(f"Session ID: {session['session_id']}")
    print(f"Problems in session: {len(session['problems'])}")

    print("\n=== Problem Attempt Simulation ===")
    if session['problems']:
        first_problem = session['problems'][0]
        attempt_result = mastery_system.complete_problem_attempt(
            user_id=user_id,
            problem_id="two_sum",  # Simulate attempt
            solution="def two_sum(nums, target): return []",
            time_taken=15,
            hints_used=1,
            solved=True
        )
        print(f"Attempt recorded: {attempt_result['attempt_recorded']}")
        print(f"Performance level: {attempt_result['performance_level']}")

    print("\n=== Comprehensive Progress Report ===")
    progress_report = mastery_system.get_comprehensive_progress_report(user_id)
    overall_assessment = progress_report['overall_assessment']
    print(f"Overall score: {overall_assessment['overall_score']:.2f}")
    print(f"Proficiency level: {overall_assessment['proficiency_level']}")
    print(f"Recommendation: {overall_assessment['recommendation']}")

    print("\n=== System Statistics ===")
    system_state = mastery_system.export_full_system_state()
    stats = system_state['statistics']
    print(f"Total problems: {system_state['total_problems']}")
    print(f"Learning tracks: {stats['learning_tracks_available']}")
    print(f"Competency requirements: {stats['competency_requirements']}")
    print(f"Interview questions: {stats['interview_questions']}")

    print("\n=== System Components ===")
    for component, description in system_state['system_components'].items():
        print(f"- {component}: {description}")

    print(f"\n✅ Complete LeetCode Mastery System Ready!")
    print(f"🎯 Multi-dimensional problem organization")
    print(f"📈 Adaptive learning with visual aids for ALL problem types")
    print(f"🏆 Competency milestones with real-world applications")
    print(f"💼 Company-specific interview preparation")
    print(f"🧠 Spaced repetition for long-term retention")
    print(f"📊 Comprehensive progress tracking and analytics")