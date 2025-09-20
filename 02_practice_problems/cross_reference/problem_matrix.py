"""
Cross-Referenced Problem Matrix System
Comprehensive problem organization with multiple access paths
"""

from dataclasses import dataclass, field
from typing import List, Dict, Set, Tuple
from enum import Enum

class DifficultyLevel(Enum):
    EASY_MINUS = "Easy-"
    EASY = "Easy"
    EASY_PLUS = "Easy+"
    MEDIUM_MINUS = "Medium-"
    MEDIUM = "Medium"
    MEDIUM_PLUS = "Medium+"
    HARD_MINUS = "Hard-"
    HARD = "Hard"
    HARD_PLUS = "Hard+"

class DataStructure(Enum):
    ARRAY = "Array"
    STRING = "String"
    LINKED_LIST = "Linked List"
    STACK = "Stack"
    QUEUE = "Queue"
    HASH_TABLE = "Hash Table"
    TREE = "Tree"
    GRAPH = "Graph"
    HEAP = "Heap"
    TRIE = "Trie"

class AlgorithmPattern(Enum):
    TWO_POINTERS = "Two Pointers"
    SLIDING_WINDOW = "Sliding Window"
    FAST_SLOW_POINTERS = "Fast & Slow Pointers"
    MERGE_INTERVALS = "Merge Intervals"
    CYCLIC_SORT = "Cyclic Sort"
    TREE_TRAVERSAL = "Tree Traversal"
    BINARY_SEARCH = "Binary Search"
    TOP_K_ELEMENTS = "Top K Elements"
    K_WAY_MERGE = "K-way Merge"
    DYNAMIC_PROGRAMMING = "Dynamic Programming"
    BACKTRACKING = "Backtracking"
    GRAPH_TRAVERSAL = "Graph Traversal"

class CompanyStyle(Enum):
    FAANG = "FAANG"
    STARTUP = "Startup"
    TRADITIONAL = "Traditional"
    FINTECH = "FinTech"
    GAMING = "Gaming"

class LearningObjective(Enum):
    CONCEPT = "Concept Understanding"
    IMPLEMENTATION = "Implementation Mastery"
    OPTIMIZATION = "Performance Optimization"
    PATTERN_RECOGNITION = "Pattern Recognition"
    SYSTEM_DESIGN = "System Design"

class IndustryApplication(Enum):
    WEB_DEVELOPMENT = "Web Development"
    DATA_ENGINEERING = "Data Engineering"
    MACHINE_LEARNING = "Machine Learning"
    GAME_DEVELOPMENT = "Game Development"
    FINANCE = "Finance"
    SYSTEM_INFRASTRUCTURE = "System Infrastructure"

@dataclass
class Problem:
    id: str
    title: str
    leetcode_number: int
    difficulty: DifficultyLevel
    primary_structure: DataStructure
    secondary_structures: List[DataStructure] = field(default_factory=list)
    algorithm_patterns: List[AlgorithmPattern] = field(default_factory=list)
    company_style: List[CompanyStyle] = field(default_factory=list)
    learning_objectives: List[LearningObjective] = field(default_factory=list)
    industry_applications: List[IndustryApplication] = field(default_factory=list)
    prerequisites: List[str] = field(default_factory=list)
    related_problems: List[str] = field(default_factory=list)
    follow_ups: List[str] = field(default_factory=list)
    time_complexity: str = ""
    space_complexity: str = ""
    description: str = ""
    hints: List[str] = field(default_factory=list)
    visual_aids_needed: List[str] = field(default_factory=list)
    real_world_context: str = ""

class ProblemMatrix:
    def __init__(self):
        self.problems: Dict[str, Problem] = {}
        self.by_structure: Dict[DataStructure, List[str]] = {}
        self.by_pattern: Dict[AlgorithmPattern, List[str]] = {}
        self.by_company: Dict[CompanyStyle, List[str]] = {}
        self.by_difficulty: Dict[DifficultyLevel, List[str]] = {}
        self.by_objective: Dict[LearningObjective, List[str]] = {}
        self.by_industry: Dict[IndustryApplication, List[str]] = {}

    def add_problem(self, problem: Problem):
        """Add a problem to the matrix with all cross-references"""
        self.problems[problem.id] = problem

        # Index by primary structure
        if problem.primary_structure not in self.by_structure:
            self.by_structure[problem.primary_structure] = []
        self.by_structure[problem.primary_structure].append(problem.id)

        # Index by algorithm patterns
        for pattern in problem.algorithm_patterns:
            if pattern not in self.by_pattern:
                self.by_pattern[pattern] = []
            self.by_pattern[pattern].append(problem.id)

        # Index by company style
        for company in problem.company_style:
            if company not in self.by_company:
                self.by_company[company] = []
            self.by_company[company].append(problem.id)

        # Index by difficulty
        if problem.difficulty not in self.by_difficulty:
            self.by_difficulty[problem.difficulty] = []
        self.by_difficulty[problem.difficulty].append(problem.id)

        # Index by learning objective
        for objective in problem.learning_objectives:
            if objective not in self.by_objective:
                self.by_objective[objective] = []
            self.by_objective[objective].append(problem.id)

        # Index by industry application
        for industry in problem.industry_applications:
            if industry not in self.by_industry:
                self.by_industry[industry] = []
            self.by_industry[industry].append(problem.id)

    def get_problems_by_structure(self, structure: DataStructure) -> List[Problem]:
        """Get all problems for a specific data structure"""
        problem_ids = self.by_structure.get(structure, [])
        return [self.problems[pid] for pid in problem_ids]

    def get_problems_by_pattern(self, pattern: AlgorithmPattern) -> List[Problem]:
        """Get all problems for a specific algorithm pattern"""
        problem_ids = self.by_pattern.get(pattern, [])
        return [self.problems[pid] for pid in problem_ids]

    def get_problems_by_company(self, company: CompanyStyle) -> List[Problem]:
        """Get all problems for a specific company style"""
        problem_ids = self.by_company.get(company, [])
        return [self.problems[pid] for pid in problem_ids]

    def get_related_problems(self, problem_id: str) -> List[Problem]:
        """Get problems related to a specific problem"""
        if problem_id not in self.problems:
            return []

        problem = self.problems[problem_id]
        related_ids = problem.related_problems
        return [self.problems[pid] for pid in related_ids if pid in self.problems]

    def get_prerequisite_chain(self, problem_id: str) -> List[str]:
        """Get the prerequisite chain for a problem"""
        if problem_id not in self.problems:
            return []

        visited = set()
        chain = []

        def dfs(pid):
            if pid in visited or pid not in self.problems:
                return
            visited.add(pid)
            problem = self.problems[pid]
            for prereq in problem.prerequisites:
                dfs(prereq)
            chain.append(pid)

        dfs(problem_id)
        return chain

    def recommend_next_problems(self, completed_problems: Set[str],
                               target_structure: DataStructure = None,
                               target_pattern: AlgorithmPattern = None) -> List[Problem]:
        """Recommend next problems based on completed ones"""
        candidates = []

        # Filter by target criteria if specified
        if target_structure:
            candidates.extend(self.get_problems_by_structure(target_structure))
        elif target_pattern:
            candidates.extend(self.get_problems_by_pattern(target_pattern))
        else:
            candidates = list(self.problems.values())

        # Filter out completed problems
        candidates = [p for p in candidates if p.id not in completed_problems]

        # Sort by prerequisites satisfied
        def prereq_score(problem):
            satisfied = sum(1 for prereq in problem.prerequisites
                          if prereq in completed_problems)
            total = len(problem.prerequisites)
            return satisfied / max(total, 1)

        candidates.sort(key=prereq_score, reverse=True)
        return candidates[:10]  # Return top 10 recommendations

# Initialize the problem matrix with comprehensive problem set
def create_comprehensive_problem_set():
    matrix = ProblemMatrix()

    # Array Problems
    array_problems = [
        Problem(
            id="two_sum",
            title="Two Sum",
            leetcode_number=1,
            difficulty=DifficultyLevel.EASY,
            primary_structure=DataStructure.ARRAY,
            secondary_structures=[DataStructure.HASH_TABLE],
            algorithm_patterns=[AlgorithmPattern.TWO_POINTERS],
            company_style=[CompanyStyle.FAANG, CompanyStyle.TRADITIONAL],
            learning_objectives=[LearningObjective.CONCEPT, LearningObjective.PATTERN_RECOGNITION],
            industry_applications=[IndustryApplication.WEB_DEVELOPMENT],
            time_complexity="O(n)",
            space_complexity="O(n)",
            description="Find two numbers in array that add up to target",
            hints=["Use hash table for O(n) solution", "Consider space-time tradeoffs"],
            visual_aids_needed=["Hash table lookup animation", "Two pointer movement"],
            real_world_context="Finding complementary items in e-commerce recommendations",
            related_problems=["three_sum", "two_sum_ii", "four_sum"],
            follow_ups=["What if array is sorted?", "What if multiple solutions exist?"]
        ),

        Problem(
            id="three_sum",
            title="3Sum",
            leetcode_number=15,
            difficulty=DifficultyLevel.MEDIUM,
            primary_structure=DataStructure.ARRAY,
            algorithm_patterns=[AlgorithmPattern.TWO_POINTERS],
            company_style=[CompanyStyle.FAANG],
            learning_objectives=[LearningObjective.OPTIMIZATION, LearningObjective.PATTERN_RECOGNITION],
            industry_applications=[IndustryApplication.DATA_ENGINEERING],
            prerequisites=["two_sum"],
            time_complexity="O(n²)",
            space_complexity="O(1)",
            description="Find all unique triplets that sum to zero",
            hints=["Sort array first", "Use two pointers after fixing first element"],
            visual_aids_needed=["Sorting visualization", "Three pointer movement animation"],
            real_world_context="Portfolio optimization - finding balanced asset combinations",
            related_problems=["two_sum", "four_sum", "3sum_closest"],
            follow_ups=["How to avoid duplicates?", "Can we do better than O(n²)?"]
        ),

        Problem(
            id="container_water",
            title="Container With Most Water",
            leetcode_number=11,
            difficulty=DifficultyLevel.MEDIUM,
            primary_structure=DataStructure.ARRAY,
            algorithm_patterns=[AlgorithmPattern.TWO_POINTERS],
            company_style=[CompanyStyle.FAANG, CompanyStyle.STARTUP],
            learning_objectives=[LearningObjective.OPTIMIZATION],
            industry_applications=[IndustryApplication.SYSTEM_INFRASTRUCTURE],
            time_complexity="O(n)",
            space_complexity="O(1)",
            description="Find two lines that form container with most water",
            hints=["Use two pointers from ends", "Move pointer at shorter line"],
            visual_aids_needed=["Water container visualization", "Pointer movement strategy"],
            real_world_context="Resource allocation and capacity planning",
            related_problems=["trapping_rain_water"],
            follow_ups=["What if we have multiple containers?"]
        )
    ]

    # String Problems
    string_problems = [
        Problem(
            id="longest_substring",
            title="Longest Substring Without Repeating Characters",
            leetcode_number=3,
            difficulty=DifficultyLevel.MEDIUM,
            primary_structure=DataStructure.STRING,
            secondary_structures=[DataStructure.HASH_TABLE],
            algorithm_patterns=[AlgorithmPattern.SLIDING_WINDOW],
            company_style=[CompanyStyle.FAANG, CompanyStyle.STARTUP],
            learning_objectives=[LearningObjective.PATTERN_RECOGNITION, LearningObjective.OPTIMIZATION],
            industry_applications=[IndustryApplication.WEB_DEVELOPMENT, IndustryApplication.DATA_ENGINEERING],
            time_complexity="O(n)",
            space_complexity="O(min(m,n))",
            description="Find length of longest substring without repeating characters",
            hints=["Use sliding window technique", "Track characters with hash set"],
            visual_aids_needed=["Sliding window animation", "Character set tracking"],
            real_world_context="Finding unique user sessions in web analytics",
            related_problems=["longest_palindrome", "minimum_window_substring"],
            follow_ups=["What if we need the actual substring?", "Multiple character sets?"]
        ),

        Problem(
            id="valid_anagram",
            title="Valid Anagram",
            leetcode_number=242,
            difficulty=DifficultyLevel.EASY,
            primary_structure=DataStructure.STRING,
            secondary_structures=[DataStructure.HASH_TABLE],
            company_style=[CompanyStyle.TRADITIONAL, CompanyStyle.STARTUP],
            learning_objectives=[LearningObjective.CONCEPT, LearningObjective.IMPLEMENTATION],
            industry_applications=[IndustryApplication.WEB_DEVELOPMENT],
            time_complexity="O(n)",
            space_complexity="O(1)",
            description="Check if two strings are anagrams",
            hints=["Count character frequencies", "Sort strings and compare"],
            visual_aids_needed=["Character frequency comparison", "Sorting visualization"],
            real_world_context="Word games and spell checkers",
            related_problems=["group_anagrams", "find_anagrams"],
            follow_ups=["Unicode characters?", "Case sensitivity?"]
        )
    ]

    # Linked List Problems
    linked_list_problems = [
        Problem(
            id="reverse_linked_list",
            title="Reverse Linked List",
            leetcode_number=206,
            difficulty=DifficultyLevel.EASY,
            primary_structure=DataStructure.LINKED_LIST,
            algorithm_patterns=[AlgorithmPattern.TWO_POINTERS],
            company_style=[CompanyStyle.FAANG, CompanyStyle.TRADITIONAL],
            learning_objectives=[LearningObjective.IMPLEMENTATION, LearningObjective.CONCEPT],
            industry_applications=[IndustryApplication.SYSTEM_INFRASTRUCTURE],
            time_complexity="O(n)",
            space_complexity="O(1)",
            description="Reverse a singly linked list",
            hints=["Use three pointers", "Consider iterative vs recursive"],
            visual_aids_needed=["Pointer manipulation animation", "Before/after state diagram"],
            real_world_context="Undo functionality in applications",
            related_problems=["reverse_list_ii", "palindrome_linked_list"],
            follow_ups=["Reverse only part of list?", "Recursive solution?"]
        ),

        Problem(
            id="linked_list_cycle",
            title="Linked List Cycle",
            leetcode_number=141,
            difficulty=DifficultyLevel.EASY,
            primary_structure=DataStructure.LINKED_LIST,
            algorithm_patterns=[AlgorithmPattern.FAST_SLOW_POINTERS],
            company_style=[CompanyStyle.FAANG],
            learning_objectives=[LearningObjective.PATTERN_RECOGNITION],
            industry_applications=[IndustryApplication.SYSTEM_INFRASTRUCTURE],
            time_complexity="O(n)",
            space_complexity="O(1)",
            description="Detect if linked list has a cycle",
            hints=["Floyd's cycle detection", "Two pointers at different speeds"],
            visual_aids_needed=["Fast/slow pointer animation", "Cycle detection visualization"],
            real_world_context="Detecting infinite loops in systems",
            related_problems=["linked_list_cycle_ii", "find_duplicate_number"],
            follow_ups=["Find cycle start position?", "Cycle length?"]
        )
    ]

    # Tree Problems
    tree_problems = [
        Problem(
            id="binary_tree_inorder",
            title="Binary Tree Inorder Traversal",
            leetcode_number=94,
            difficulty=DifficultyLevel.EASY,
            primary_structure=DataStructure.TREE,
            secondary_structures=[DataStructure.STACK],
            algorithm_patterns=[AlgorithmPattern.TREE_TRAVERSAL],
            company_style=[CompanyStyle.FAANG, CompanyStyle.TRADITIONAL],
            learning_objectives=[LearningObjective.CONCEPT, LearningObjective.IMPLEMENTATION],
            industry_applications=[IndustryApplication.DATA_ENGINEERING, IndustryApplication.SYSTEM_INFRASTRUCTURE],
            time_complexity="O(n)",
            space_complexity="O(h)",
            description="Traverse binary tree in inorder sequence",
            hints=["Left -> Root -> Right", "Use recursion or stack"],
            visual_aids_needed=["Tree traversal animation", "Recursion stack visualization"],
            real_world_context="Processing hierarchical data structures",
            related_problems=["preorder_traversal", "postorder_traversal"],
            follow_ups=["Iterative solution?", "Morris traversal?"]
        ),

        Problem(
            id="maximum_depth",
            title="Maximum Depth of Binary Tree",
            leetcode_number=104,
            difficulty=DifficultyLevel.EASY,
            primary_structure=DataStructure.TREE,
            algorithm_patterns=[AlgorithmPattern.TREE_TRAVERSAL],
            company_style=[CompanyStyle.TRADITIONAL, CompanyStyle.STARTUP],
            learning_objectives=[LearningObjective.CONCEPT],
            industry_applications=[IndustryApplication.SYSTEM_INFRASTRUCTURE],
            time_complexity="O(n)",
            space_complexity="O(h)",
            description="Find maximum depth of binary tree",
            hints=["Recursive approach", "Level-order traversal"],
            visual_aids_needed=["Tree depth visualization", "Recursive call stack"],
            real_world_context="Analyzing organizational hierarchies",
            related_problems=["minimum_depth", "balanced_binary_tree"],
            follow_ups=["Minimum depth?", "Check if balanced?"]
        )
    ]

    # Add all problems to matrix
    all_problems = array_problems + string_problems + linked_list_problems + tree_problems
    for problem in all_problems:
        matrix.add_problem(problem)

    return matrix

if __name__ == "__main__":
    # Create and test the problem matrix
    matrix = create_comprehensive_problem_set()

    # Example usage
    print("=== Array Problems ===")
    array_problems = matrix.get_problems_by_structure(DataStructure.ARRAY)
    for p in array_problems:
        print(f"{p.title} ({p.difficulty.value}) - {p.time_complexity}")

    print("\n=== Two Pointers Pattern ===")
    two_pointer_problems = matrix.get_problems_by_pattern(AlgorithmPattern.TWO_POINTERS)
    for p in two_pointer_problems:
        print(f"{p.title} - {p.primary_structure.value}")

    print("\n=== FAANG Style Problems ===")
    faang_problems = matrix.get_problems_by_company(CompanyStyle.FAANG)
    for p in faang_problems:
        print(f"{p.title} - {p.difficulty.value}")