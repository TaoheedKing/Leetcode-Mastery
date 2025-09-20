"""
Interview-Specific Features and Spaced Repetition System
Comprehensive interview preparation with adaptive scheduling
"""

from typing import Dict, List, Set, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, timedelta
import json
import math
from abc import ABC, abstractmethod

from ..cross_reference.problem_matrix import Problem, CompanyStyle, DifficultyLevel
from ..by_difficulty.adaptive_difficulty import PerformanceLevel

class InterviewStage(Enum):
    PHONE_SCREEN = "Phone Screen"
    TECHNICAL_ROUND_1 = "Technical Round 1"
    TECHNICAL_ROUND_2 = "Technical Round 2"
    SYSTEM_DESIGN = "System Design"
    BEHAVIORAL = "Behavioral"
    FINAL_ROUND = "Final Round"

class CommunicationSkill(Enum):
    PROBLEM_CLARIFICATION = "Problem Clarification"
    APPROACH_EXPLANATION = "Approach Explanation"
    CODE_WALKTHROUGH = "Code Walkthrough"
    OPTIMIZATION_DISCUSSION = "Optimization Discussion"
    TESTING_STRATEGY = "Testing Strategy"
    TIME_MANAGEMENT = "Time Management"

class CommonMistake(Enum):
    INSUFFICIENT_CLARIFICATION = "Insufficient Problem Clarification"
    JUMPING_TO_CODE = "Jumping to Code Too Quickly"
    POOR_VARIABLE_NAMING = "Poor Variable Naming"
    MISSING_EDGE_CASES = "Missing Edge Cases"
    INEFFICIENT_FIRST_SOLUTION = "Not Starting with Brute Force"
    NO_OPTIMIZATION_DISCUSSION = "No Optimization Discussion"
    WEAK_TESTING = "Weak Testing Strategy"
    POOR_COMMUNICATION = "Poor Communication Throughout"

@dataclass
class InterviewQuestion:
    id: str
    problem: Problem
    interview_stage: InterviewStage
    company_frequency: Dict[str, float]  # Company -> frequency (0-1)
    typical_time_limit: int  # minutes
    follow_up_questions: List[str]
    hints_progression: List[str]
    communication_focus: List[CommunicationSkill]
    common_mistakes: List[CommonMistake]
    real_interview_context: str
    interviewer_notes: str
    success_criteria: Dict[str, str]

@dataclass
class MockInterviewSession:
    session_id: str
    user_id: str
    question_id: str
    start_time: datetime
    end_time: Optional[datetime]
    time_spent_minutes: int
    solution_provided: str
    communication_score: Dict[CommunicationSkill, float]
    technical_score: float
    overall_score: float
    feedback: str
    areas_for_improvement: List[str]
    strengths_demonstrated: List[str]
    follow_ups_handled: List[str]
    mistakes_made: List[CommonMistake]
    interviewer_feedback: str

@dataclass
class SpacedRepetitionCard:
    card_id: str
    problem_id: str
    user_id: str
    current_interval: int  # days
    ease_factor: float
    repetition_count: int
    last_reviewed: datetime
    next_review: datetime
    last_performance: float  # 0-1 scale
    total_reviews: int
    average_performance: float
    mastery_level: int  # 0-5 scale

@dataclass
class InterviewPreparationPlan:
    user_id: str
    target_companies: List[str]
    target_roles: List[str]
    preparation_timeline_weeks: int
    current_skill_level: PerformanceLevel
    focus_areas: List[str]
    weekly_schedule: Dict[str, List[str]]  # day -> activities
    milestone_goals: List[str]
    mock_interview_frequency: int  # per week

class InterviewPreparationSystem:
    def __init__(self, problem_matrix):
        self.problem_matrix = problem_matrix
        self.interview_questions: Dict[str, InterviewQuestion] = {}
        self.mock_sessions: Dict[str, List[MockInterviewSession]] = {}
        self.preparation_plans: Dict[str, InterviewPreparationPlan] = {}
        self.company_profiles: Dict[str, Dict] = {}
        self._initialize_interview_questions()
        self._initialize_company_profiles()

    def _initialize_interview_questions(self):
        """Initialize comprehensive interview question database"""

        # Get problems from matrix
        two_sum = self.problem_matrix.problems.get("two_sum")
        three_sum = self.problem_matrix.problems.get("three_sum")
        reverse_list = self.problem_matrix.problems.get("reverse_linked_list")
        tree_inorder = self.problem_matrix.problems.get("binary_tree_inorder")

        if two_sum:
            self.interview_questions["two_sum_interview"] = InterviewQuestion(
                id="two_sum_interview",
                problem=two_sum,
                interview_stage=InterviewStage.PHONE_SCREEN,
                company_frequency={
                    "Google": 0.8,
                    "Facebook": 0.9,
                    "Amazon": 0.7,
                    "Microsoft": 0.6,
                    "Apple": 0.5
                },
                typical_time_limit=15,
                follow_up_questions=[
                    "What if the array is sorted?",
                    "What if we need to find all pairs?",
                    "What if we can't use extra space?",
                    "How would you handle duplicates?",
                    "What if the target sum changes frequently?"
                ],
                hints_progression=[
                    "Think about what information you need to store as you iterate",
                    "Consider using a hash map to store complements",
                    "Remember that hash map lookup is O(1)",
                    "You can solve this in a single pass"
                ],
                communication_focus=[
                    CommunicationSkill.PROBLEM_CLARIFICATION,
                    CommunicationSkill.APPROACH_EXPLANATION,
                    CommunicationSkill.OPTIMIZATION_DISCUSSION
                ],
                common_mistakes=[
                    CommonMistake.JUMPING_TO_CODE,
                    CommonMistake.MISSING_EDGE_CASES,
                    CommonMistake.POOR_VARIABLE_NAMING
                ],
                real_interview_context="Often used as a warm-up question to assess basic problem-solving skills",
                interviewer_notes="Look for clear thinking process, consideration of edge cases, and ability to optimize",
                success_criteria={
                    "correct_solution": "Implements working O(n) solution",
                    "edge_cases": "Considers empty array, no solution, duplicates",
                    "communication": "Explains approach clearly before coding",
                    "optimization": "Discusses time/space complexity"
                }
            )

        if three_sum:
            self.interview_questions["three_sum_interview"] = InterviewQuestion(
                id="three_sum_interview",
                problem=three_sum,
                interview_stage=InterviewStage.TECHNICAL_ROUND_1,
                company_frequency={
                    "Google": 0.6,
                    "Facebook": 0.7,
                    "Amazon": 0.5,
                    "Microsoft": 0.4,
                    "Netflix": 0.3
                },
                typical_time_limit=25,
                follow_up_questions=[
                    "How do you avoid duplicate triplets?",
                    "What if we need K-sum instead of 3-sum?",
                    "Can you optimize further?",
                    "How would you handle very large arrays?"
                ],
                hints_progression=[
                    "Start by sorting the array",
                    "Fix one element and use two pointers for the rest",
                    "Think about how to skip duplicates",
                    "Consider the relationship to two sum"
                ],
                communication_focus=[
                    CommunicationSkill.APPROACH_EXPLANATION,
                    CommunicationSkill.CODE_WALKTHROUGH,
                    CommunicationSkill.OPTIMIZATION_DISCUSSION
                ],
                common_mistakes=[
                    CommonMistake.MISSING_EDGE_CASES,
                    CommonMistake.NO_OPTIMIZATION_DISCUSSION,
                    CommonMistake.INEFFICIENT_FIRST_SOLUTION
                ],
                real_interview_context="Tests ability to extend simpler problems and handle complexity",
                interviewer_notes="Assess systematic problem-solving approach and handling of duplicates",
                success_criteria={
                    "correct_solution": "Implements O(n²) solution with duplicate handling",
                    "systematic_approach": "Shows clear progression from two sum",
                    "edge_case_handling": "Properly handles duplicates and empty arrays",
                    "code_quality": "Clean, readable implementation"
                }
            )

        if reverse_list:
            self.interview_questions["reverse_list_interview"] = InterviewQuestion(
                id="reverse_list_interview",
                problem=reverse_list,
                interview_stage=InterviewStage.TECHNICAL_ROUND_1,
                company_frequency={
                    "Google": 0.5,
                    "Facebook": 0.6,
                    "Amazon": 0.8,
                    "Microsoft": 0.7,
                    "Uber": 0.4
                },
                typical_time_limit=20,
                follow_up_questions=[
                    "Can you do it recursively?",
                    "What if you can only reverse part of the list?",
                    "How would you reverse in groups of K?",
                    "What about doubly linked lists?"
                ],
                hints_progression=[
                    "Think about what you need to track while iterating",
                    "You need to reverse the direction of pointers",
                    "Consider using three pointers: prev, current, next",
                    "Draw out the pointer movements"
                ],
                communication_focus=[
                    CommunicationSkill.APPROACH_EXPLANATION,
                    CommunicationSkill.CODE_WALKTHROUGH,
                    CommunicationSkill.TESTING_STRATEGY
                ],
                common_mistakes=[
                    CommonMistake.POOR_VARIABLE_NAMING,
                    CommonMistake.MISSING_EDGE_CASES,
                    CommonMistake.WEAK_TESTING
                ],
                real_interview_context="Tests pointer manipulation skills and attention to detail",
                interviewer_notes="Look for careful pointer management and consideration of edge cases",
                success_criteria={
                    "correct_implementation": "Properly reverses all pointers",
                    "edge_cases": "Handles null, single node, two nodes",
                    "clean_code": "Clear variable names and logic flow",
                    "testing": "Walks through solution with examples"
                }
            )

    def _initialize_company_profiles(self):
        """Initialize company-specific interview profiles"""

        self.company_profiles = {
            "Google": {
                "interview_style": "Analytical and thorough",
                "typical_stages": [
                    InterviewStage.PHONE_SCREEN,
                    InterviewStage.TECHNICAL_ROUND_1,
                    InterviewStage.TECHNICAL_ROUND_2,
                    InterviewStage.SYSTEM_DESIGN,
                    InterviewStage.BEHAVIORAL
                ],
                "emphasis": ["Algorithm efficiency", "Code quality", "Problem-solving approach"],
                "common_patterns": ["Two pointers", "Binary search", "Graph algorithms"],
                "difficulty_range": [DifficultyLevel.MEDIUM, DifficultyLevel.HARD],
                "interview_tips": [
                    "Always discuss approach before coding",
                    "Consider multiple solutions and trade-offs",
                    "Write clean, production-quality code",
                    "Test thoroughly with edge cases"
                ],
                "cultural_fit": ["Googleyness", "Leadership", "Role-related knowledge"],
                "preparation_focus": "Deep algorithmic thinking and system design"
            },

            "Facebook": {
                "interview_style": "Fast-paced and practical",
                "typical_stages": [
                    InterviewStage.PHONE_SCREEN,
                    InterviewStage.TECHNICAL_ROUND_1,
                    InterviewStage.TECHNICAL_ROUND_2,
                    InterviewStage.BEHAVIORAL
                ],
                "emphasis": ["Speed and accuracy", "Practical problem solving", "Communication"],
                "common_patterns": ["Hash tables", "Trees", "Dynamic programming"],
                "difficulty_range": [DifficultyLevel.EASY_PLUS, DifficultyLevel.MEDIUM_PLUS],
                "interview_tips": [
                    "Move quickly but don't rush",
                    "Focus on working solutions first",
                    "Communicate clearly and concisely",
                    "Show practical thinking"
                ],
                "cultural_fit": ["Move fast", "Be bold", "Focus on impact"],
                "preparation_focus": "Speed and practical problem-solving skills"
            },

            "Amazon": {
                "interview_style": "Behavioral-heavy with technical depth",
                "typical_stages": [
                    InterviewStage.PHONE_SCREEN,
                    InterviewStage.TECHNICAL_ROUND_1,
                    InterviewStage.BEHAVIORAL,
                    InterviewStage.BEHAVIORAL,
                    InterviewStage.FINAL_ROUND
                ],
                "emphasis": ["Leadership principles", "Practical solutions", "Scalability thinking"],
                "common_patterns": ["Arrays", "Strings", "Basic algorithms"],
                "difficulty_range": [DifficultyLevel.EASY, DifficultyLevel.MEDIUM],
                "interview_tips": [
                    "Prepare strong STAR method examples",
                    "Connect technical solutions to business impact",
                    "Show customer obsession in technical decisions",
                    "Demonstrate ownership and bias for action"
                ],
                "cultural_fit": ["14 Leadership Principles", "Customer obsession", "Ownership"],
                "preparation_focus": "Leadership principles with solid technical fundamentals"
            },

            "Microsoft": {
                "interview_style": "Collaborative and thorough",
                "typical_stages": [
                    InterviewStage.PHONE_SCREEN,
                    InterviewStage.TECHNICAL_ROUND_1,
                    InterviewStage.TECHNICAL_ROUND_2,
                    InterviewStage.SYSTEM_DESIGN,
                    InterviewStage.BEHAVIORAL
                ],
                "emphasis": ["Collaboration", "Problem-solving process", "Technical depth"],
                "common_patterns": ["Trees", "Graphs", "System design"],
                "difficulty_range": [DifficultyLevel.MEDIUM_MINUS, DifficultyLevel.HARD_MINUS],
                "interview_tips": [
                    "Show collaborative approach",
                    "Explain your thinking process clearly",
                    "Consider scalability and maintainability",
                    "Ask clarifying questions"
                ],
                "cultural_fit": ["Growth mindset", "Inclusivity", "Innovation"],
                "preparation_focus": "Collaborative problem-solving and system thinking"
            }
        }

    def create_preparation_plan(self, user_id: str, target_companies: List[str],
                              target_roles: List[str], timeline_weeks: int,
                              current_level: PerformanceLevel) -> InterviewPreparationPlan:
        """Create personalized interview preparation plan"""

        # Analyze target companies
        focus_areas = self._analyze_company_requirements(target_companies)

        # Create weekly schedule based on timeline and current level
        weekly_schedule = self._create_weekly_schedule(timeline_weeks, current_level, focus_areas)

        # Set milestone goals
        milestone_goals = self._create_milestone_goals(timeline_weeks, target_companies)

        # Determine mock interview frequency
        mock_frequency = self._calculate_mock_frequency(timeline_weeks, current_level)

        plan = InterviewPreparationPlan(
            user_id=user_id,
            target_companies=target_companies,
            target_roles=target_roles,
            preparation_timeline_weeks=timeline_weeks,
            current_skill_level=current_level,
            focus_areas=focus_areas,
            weekly_schedule=weekly_schedule,
            milestone_goals=milestone_goals,
            mock_interview_frequency=mock_frequency
        )

        self.preparation_plans[user_id] = plan
        return plan

    def _analyze_company_requirements(self, target_companies: List[str]) -> List[str]:
        """Analyze requirements across target companies"""

        all_patterns = set()
        all_emphasis = set()

        for company in target_companies:
            if company in self.company_profiles:
                profile = self.company_profiles[company]
                all_patterns.update(profile.get("common_patterns", []))
                all_emphasis.update(profile.get("emphasis", []))

        # Convert to prioritized list
        focus_areas = list(all_emphasis) + list(all_patterns)
        return focus_areas[:8]  # Top 8 focus areas

    def _create_weekly_schedule(self, timeline_weeks: int, current_level: PerformanceLevel,
                               focus_areas: List[str]) -> Dict[str, List[str]]:
        """Create detailed weekly schedule"""

        base_schedule = {
            "Monday": ["Problem solving practice", "Algorithm study"],
            "Tuesday": ["Data structure deep dive", "Implementation practice"],
            "Wednesday": ["Mock interview", "Communication practice"],
            "Thursday": ["System design study", "Company research"],
            "Friday": ["Review and consolidation", "Spaced repetition"],
            "Saturday": ["Project work", "Behavioral prep"],
            "Sunday": ["Rest and reflection", "Light review"]
        }

        # Adjust based on current level
        if current_level == PerformanceLevel.STRUGGLING:
            base_schedule["Monday"].insert(0, "Fundamentals review")
            base_schedule["Tuesday"].insert(0, "Basic concepts study")

        elif current_level == PerformanceLevel.MASTERING:
            base_schedule["Monday"].append("Advanced algorithms")
            base_schedule["Thursday"].append("System design practice")

        # Incorporate focus areas
        for i, area in enumerate(focus_areas[:4]):  # Top 4 areas
            day = ["Monday", "Tuesday", "Wednesday", "Thursday"][i % 4]
            base_schedule[day].append(f"Focus: {area}")

        return base_schedule

    def _create_milestone_goals(self, timeline_weeks: int, target_companies: List[str]) -> List[str]:
        """Create milestone goals based on timeline"""

        milestones = []

        if timeline_weeks >= 12:  # 3+ months
            milestones.extend([
                "Week 2: Complete data structure fundamentals",
                "Week 4: Master basic algorithm patterns",
                "Week 6: Comfortable with medium difficulty problems",
                "Week 8: Complete first full mock interview cycle",
                "Week 10: System design basics understood",
                "Week 12: Ready for actual interviews"
            ])

        elif timeline_weeks >= 8:  # 2 months
            milestones.extend([
                "Week 2: Solid foundation in core data structures",
                "Week 4: Comfortable with common interview patterns",
                "Week 6: Complete mock interview preparation",
                "Week 8: Interview-ready confidence level"
            ])

        elif timeline_weeks >= 4:  # 1 month intensive
            milestones.extend([
                "Week 1: Review fundamentals, identify weak areas",
                "Week 2: Intensive pattern practice",
                "Week 3: Mock interviews and feedback incorporation",
                "Week 4: Final preparation and confidence building"
            ])

        # Add company-specific milestones
        for company in target_companies:
            if company in self.company_profiles:
                profile = self.company_profiles[company]
                milestones.append(f"Master {company}-specific interview style")

        return milestones

    def _calculate_mock_frequency(self, timeline_weeks: int, current_level: PerformanceLevel) -> int:
        """Calculate optimal mock interview frequency"""

        base_frequency = 1  # per week

        if timeline_weeks < 4:
            base_frequency = 2  # Intensive preparation

        elif timeline_weeks > 12:
            base_frequency = 1  # Steady pace

        # Adjust for skill level
        if current_level in [PerformanceLevel.STRUGGLING, PerformanceLevel.LEARNING]:
            base_frequency = max(1, base_frequency - 1)  # Less frequent initially

        elif current_level == PerformanceLevel.MASTERING:
            base_frequency += 1  # More practice for advanced learners

        return base_frequency

    def conduct_mock_interview(self, user_id: str, question_id: str,
                              time_limit_minutes: int = 30) -> MockInterviewSession:
        """Conduct a structured mock interview session"""

        if question_id not in self.interview_questions:
            raise ValueError(f"Interview question {question_id} not found")

        question = self.interview_questions[question_id]
        session_id = f"mock_{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        # Simulate interview session (in real implementation, this would be interactive)
        session = MockInterviewSession(
            session_id=session_id,
            user_id=user_id,
            question_id=question_id,
            start_time=datetime.now(),
            end_time=None,
            time_spent_minutes=0,
            solution_provided="",
            communication_score={},
            technical_score=0.0,
            overall_score=0.0,
            feedback="",
            areas_for_improvement=[],
            strengths_demonstrated=[],
            follow_ups_handled=[],
            mistakes_made=[],
            interviewer_feedback=""
        )

        # Add to user's session history
        if user_id not in self.mock_sessions:
            self.mock_sessions[user_id] = []

        self.mock_sessions[user_id].append(session)

        return session

    def complete_mock_interview(self, session_id: str, solution: str,
                               communication_notes: str, time_spent: int) -> MockInterviewSession:
        """Complete and score a mock interview session"""

        # Find session
        session = None
        for user_sessions in self.mock_sessions.values():
            for s in user_sessions:
                if s.session_id == session_id:
                    session = s
                    break

        if not session:
            raise ValueError(f"Session {session_id} not found")

        # Score the session (simplified scoring)
        session.end_time = datetime.now()
        session.time_spent_minutes = time_spent
        session.solution_provided = solution

        question = self.interview_questions[session.question_id]

        # Technical scoring
        technical_score = self._score_technical_solution(solution, question)
        session.technical_score = technical_score

        # Communication scoring (simulated)
        communication_score = self._score_communication(communication_notes, question)
        session.communication_score = communication_score

        # Overall scoring
        session.overall_score = (technical_score + sum(communication_score.values()) / len(communication_score)) / 2

        # Generate feedback
        session.feedback = self._generate_interview_feedback(session, question)
        session.areas_for_improvement = self._identify_improvement_areas(session, question)
        session.strengths_demonstrated = self._identify_strengths(session, question)

        return session

    def _score_technical_solution(self, solution: str, question: InterviewQuestion) -> float:
        """Score the technical quality of the solution"""

        score = 0.0

        # Basic correctness (simplified check)
        if "def " in solution and "return" in solution:
            score += 0.3

        # Efficiency considerations
        if any(keyword in solution.lower() for keyword in ["hash", "dict", "set"]):
            score += 0.2

        if any(keyword in solution for keyword in ["O(n)", "O(1)", "complexity"]):
            score += 0.2

        # Edge case handling
        if any(keyword in solution for keyword in ["if not", "is None", "len("]):
            score += 0.15

        # Code quality
        if len(solution.split('\n')) > 5:  # Non-trivial solution
            score += 0.15

        return min(1.0, score)

    def _score_communication(self, notes: str, question: InterviewQuestion) -> Dict[CommunicationSkill, float]:
        """Score communication skills based on notes"""

        scores = {}

        for skill in question.communication_focus:
            # Simplified scoring based on keyword presence
            if skill == CommunicationSkill.PROBLEM_CLARIFICATION:
                scores[skill] = 0.8 if "clarify" in notes.lower() else 0.4

            elif skill == CommunicationSkill.APPROACH_EXPLANATION:
                scores[skill] = 0.8 if "approach" in notes.lower() else 0.5

            elif skill == CommunicationSkill.OPTIMIZATION_DISCUSSION:
                scores[skill] = 0.8 if "optimize" in notes.lower() else 0.4

            else:
                scores[skill] = 0.6  # Default score

        return scores

    def _generate_interview_feedback(self, session: MockInterviewSession,
                                   question: InterviewQuestion) -> str:
        """Generate comprehensive interview feedback"""

        feedback_parts = []

        # Technical feedback
        if session.technical_score >= 0.8:
            feedback_parts.append("Strong technical solution with good efficiency considerations.")
        elif session.technical_score >= 0.6:
            feedback_parts.append("Solid technical solution with room for optimization.")
        else:
            feedback_parts.append("Technical solution needs improvement in correctness and efficiency.")

        # Communication feedback
        avg_comm_score = sum(session.communication_score.values()) / len(session.communication_score)
        if avg_comm_score >= 0.7:
            feedback_parts.append("Good communication throughout the interview.")
        else:
            feedback_parts.append("Communication could be clearer, especially in explaining approach.")

        # Time management
        if session.time_spent_minutes <= question.typical_time_limit:
            feedback_parts.append("Good time management.")
        else:
            feedback_parts.append("Consider practicing time management - solution took longer than typical.")

        return " ".join(feedback_parts)

    def _identify_improvement_areas(self, session: MockInterviewSession,
                                  question: InterviewQuestion) -> List[str]:
        """Identify specific areas for improvement"""

        improvements = []

        if session.technical_score < 0.7:
            improvements.append("Algorithm efficiency and correctness")

        for skill, score in session.communication_score.items():
            if score < 0.6:
                improvements.append(f"Communication: {skill.value}")

        if session.time_spent_minutes > question.typical_time_limit * 1.2:
            improvements.append("Time management and problem-solving speed")

        return improvements

    def _identify_strengths(self, session: MockInterviewSession,
                          question: InterviewQuestion) -> List[str]:
        """Identify demonstrated strengths"""

        strengths = []

        if session.technical_score >= 0.8:
            strengths.append("Strong technical implementation")

        for skill, score in session.communication_score.items():
            if score >= 0.8:
                strengths.append(f"Excellent {skill.value.lower()}")

        if session.time_spent_minutes <= question.typical_time_limit * 0.8:
            strengths.append("Efficient problem-solving speed")

        return strengths

    def get_company_specific_preparation(self, company: str) -> Dict:
        """Get company-specific preparation recommendations"""

        if company not in self.company_profiles:
            return {"error": f"Company profile for {company} not found"}

        profile = self.company_profiles[company]

        # Get relevant questions for this company
        relevant_questions = []
        for q_id, question in self.interview_questions.items():
            if company in question.company_frequency:
                relevant_questions.append({
                    "id": q_id,
                    "title": question.problem.title,
                    "frequency": question.company_frequency[company],
                    "stage": question.interview_stage.value,
                    "time_limit": question.typical_time_limit
                })

        # Sort by frequency
        relevant_questions.sort(key=lambda x: x["frequency"], reverse=True)

        return {
            "company": company,
            "interview_style": profile["interview_style"],
            "preparation_focus": profile["preparation_focus"],
            "key_emphasis": profile["emphasis"],
            "common_patterns": profile["common_patterns"],
            "interview_tips": profile["interview_tips"],
            "cultural_fit": profile["cultural_fit"],
            "top_questions": relevant_questions[:10],
            "difficulty_range": [d.value for d in profile["difficulty_range"]]
        }

    def get_interview_analytics(self, user_id: str) -> Dict:
        """Get comprehensive interview preparation analytics"""

        if user_id not in self.mock_sessions:
            return {"error": "No interview data found"}

        sessions = self.mock_sessions[user_id]

        if not sessions:
            return {"total_sessions": 0}

        # Calculate statistics
        total_sessions = len(sessions)
        avg_technical_score = sum(s.technical_score for s in sessions) / total_sessions
        avg_overall_score = sum(s.overall_score for s in sessions) / total_sessions

        # Recent performance (last 5 sessions)
        recent_sessions = sessions[-5:] if len(sessions) >= 5 else sessions
        recent_avg = sum(s.overall_score for s in recent_sessions) / len(recent_sessions)

        # Most common improvement areas
        all_improvements = []
        for session in sessions:
            all_improvements.extend(session.areas_for_improvement)

        improvement_frequency = {}
        for improvement in all_improvements:
            improvement_frequency[improvement] = improvement_frequency.get(improvement, 0) + 1

        top_improvements = sorted(improvement_frequency.items(), key=lambda x: x[1], reverse=True)[:5]

        # Performance by question type
        question_performance = {}
        for session in sessions:
            question = self.interview_questions.get(session.question_id)
            if question:
                stage = question.interview_stage.value
                if stage not in question_performance:
                    question_performance[stage] = []
                question_performance[stage].append(session.overall_score)

        # Average by stage
        stage_averages = {}
        for stage, scores in question_performance.items():
            stage_averages[stage] = sum(scores) / len(scores)

        return {
            "total_sessions": total_sessions,
            "average_technical_score": avg_technical_score,
            "average_overall_score": avg_overall_score,
            "recent_performance": recent_avg,
            "performance_trend": "improving" if recent_avg > avg_overall_score else "stable",
            "top_improvement_areas": [area for area, _ in top_improvements],
            "performance_by_stage": stage_averages,
            "readiness_level": self._calculate_readiness_level(sessions)
        }

    def _calculate_readiness_level(self, sessions: List[MockInterviewSession]) -> str:
        """Calculate overall interview readiness level"""

        if not sessions:
            return "Not assessed"

        recent_sessions = sessions[-3:] if len(sessions) >= 3 else sessions
        avg_score = sum(s.overall_score for s in recent_sessions) / len(recent_sessions)

        if avg_score >= 0.8:
            return "Interview ready"
        elif avg_score >= 0.6:
            return "Nearly ready - continue practice"
        elif avg_score >= 0.4:
            return "Developing - focus on weak areas"
        else:
            return "Needs significant preparation"

# Spaced Repetition System
class SpacedRepetitionSystem:
    """Advanced spaced repetition for long-term retention"""

    def __init__(self):
        self.cards: Dict[str, SpacedRepetitionCard] = {}

    def create_card(self, user_id: str, problem_id: str) -> SpacedRepetitionCard:
        """Create a new spaced repetition card"""

        card_id = f"{user_id}_{problem_id}"

        card = SpacedRepetitionCard(
            card_id=card_id,
            problem_id=problem_id,
            user_id=user_id,
            current_interval=1,  # Start with 1 day
            ease_factor=2.5,  # Standard starting ease
            repetition_count=0,
            last_reviewed=datetime.now(),
            next_review=datetime.now() + timedelta(days=1),
            last_performance=0.0,
            total_reviews=0,
            average_performance=0.0,
            mastery_level=0
        )

        self.cards[card_id] = card
        return card

    def review_card(self, card_id: str, performance: float) -> SpacedRepetitionCard:
        """Review a card and update its scheduling using SM-2 algorithm"""

        if card_id not in self.cards:
            raise ValueError(f"Card {card_id} not found")

        card = self.cards[card_id]

        # Update statistics
        card.last_reviewed = datetime.now()
        card.last_performance = performance
        card.total_reviews += 1
        card.average_performance = ((card.average_performance * (card.total_reviews - 1) + performance) /
                                   card.total_reviews)

        # SM-2 Algorithm implementation
        if performance >= 0.6:  # Successful review
            if card.repetition_count == 0:
                card.current_interval = 1
            elif card.repetition_count == 1:
                card.current_interval = 6
            else:
                card.current_interval = int(card.current_interval * card.ease_factor)

            card.repetition_count += 1

            # Update ease factor
            card.ease_factor = max(1.3, card.ease_factor + (0.1 - (5 - performance * 5) *
                                                          (0.08 + (5 - performance * 5) * 0.02)))

        else:  # Failed review
            card.repetition_count = 0
            card.current_interval = 1
            card.ease_factor = max(1.3, card.ease_factor - 0.2)

        # Update mastery level
        card.mastery_level = self._calculate_mastery_level(card)

        # Schedule next review
        card.next_review = datetime.now() + timedelta(days=card.current_interval)

        return card

    def _calculate_mastery_level(self, card: SpacedRepetitionCard) -> int:
        """Calculate mastery level (0-5) based on performance and reviews"""

        if card.total_reviews < 3:
            return 0

        avg_performance = card.average_performance
        review_count = card.total_reviews
        current_interval = card.current_interval

        # Scoring factors
        performance_score = min(5, int(avg_performance * 5))
        consistency_score = min(5, review_count // 3)
        retention_score = min(5, int(math.log(current_interval + 1, 2)))

        # Weighted average
        mastery = int((performance_score * 0.5 + consistency_score * 0.3 + retention_score * 0.2))

        return min(5, mastery)

    def get_due_cards(self, user_id: str) -> List[SpacedRepetitionCard]:
        """Get cards that are due for review"""

        now = datetime.now()
        due_cards = []

        for card in self.cards.values():
            if card.user_id == user_id and card.next_review <= now:
                due_cards.append(card)

        # Sort by priority (overdue cards first, then by interval)
        due_cards.sort(key=lambda c: (c.next_review, c.current_interval))

        return due_cards

    def get_learning_statistics(self, user_id: str) -> Dict:
        """Get spaced repetition learning statistics"""

        user_cards = [card for card in self.cards.values() if card.user_id == user_id]

        if not user_cards:
            return {"total_cards": 0}

        total_cards = len(user_cards)
        mastery_distribution = {}

        for level in range(6):
            count = len([card for card in user_cards if card.mastery_level == level])
            mastery_distribution[f"level_{level}"] = count

        avg_performance = sum(card.average_performance for card in user_cards) / total_cards
        total_reviews = sum(card.total_reviews for card in user_cards)

        due_today = len(self.get_due_cards(user_id))

        return {
            "total_cards": total_cards,
            "average_performance": avg_performance,
            "total_reviews": total_reviews,
            "mastery_distribution": mastery_distribution,
            "cards_due_today": due_today,
            "retention_rate": avg_performance,
            "study_streak": self._calculate_study_streak(user_id)
        }

    def _calculate_study_streak(self, user_id: str) -> int:
        """Calculate current study streak in days"""

        user_cards = [card for card in self.cards.values() if card.user_id == user_id]

        if not user_cards:
            return 0

        # Get all review dates
        review_dates = set()
        for card in user_cards:
            if card.total_reviews > 0:
                review_dates.add(card.last_reviewed.date())

        if not review_dates:
            return 0

        # Calculate streak
        streak = 0
        current_date = datetime.now().date()

        while current_date in review_dates:
            streak += 1
            current_date -= timedelta(days=1)

        return streak

# Example usage
if __name__ == "__main__":
    from ..cross_reference.problem_matrix import create_comprehensive_problem_set

    # Create systems
    matrix = create_comprehensive_problem_set()
    interview_system = InterviewPreparationSystem(matrix)
    spaced_repetition = SpacedRepetitionSystem()

    # Test interview preparation
    user_id = "test_user"
    target_companies = ["Google", "Facebook"]
    timeline_weeks = 8

    print("=== Interview Preparation Plan ===")
    prep_plan = interview_system.create_preparation_plan(
        user_id, target_companies, ["Software Engineer"], timeline_weeks,
        PerformanceLevel.LEARNING
    )

    print(f"Timeline: {prep_plan.preparation_timeline_weeks} weeks")
    print(f"Focus areas: {prep_plan.focus_areas}")
    print(f"Mock interview frequency: {prep_plan.mock_interview_frequency}/week")

    print("\n=== Company-Specific Preparation ===")
    google_prep = interview_system.get_company_specific_preparation("Google")
    print(f"Google style: {google_prep['interview_style']}")
    print(f"Key patterns: {google_prep['common_patterns']}")

    print("\n=== Mock Interview ===")
    if "two_sum_interview" in interview_system.interview_questions:
        mock_session = interview_system.conduct_mock_interview(user_id, "two_sum_interview")
        print(f"Session ID: {mock_session.session_id}")

        # Simulate completion
        completed_session = interview_system.complete_mock_interview(
            mock_session.session_id,
            "def two_sum(nums, target): # solution",
            "explained approach clearly",
            18
        )
        print(f"Technical score: {completed_session.technical_score}")
        print(f"Feedback: {completed_session.feedback}")

    print("\n=== Spaced Repetition ===")
    # Create and review cards
    card = spaced_repetition.create_card(user_id, "two_sum")
    print(f"Created card: {card.card_id}")

    # Simulate reviews
    reviewed_card = spaced_repetition.review_card(card.card_id, 0.8)
    print(f"Next review: {reviewed_card.next_review}")
    print(f"Mastery level: {reviewed_card.mastery_level}")

    stats = spaced_repetition.get_learning_statistics(user_id)
    print(f"Learning stats: {stats}")