"""
Universal Visual Learning Aids System
Comprehensive visual learning support for ALL problem types
"""

from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
import json
from abc import ABC, abstractmethod

from ..cross_reference.problem_matrix import Problem, DataStructure, AlgorithmPattern

class VisualizationType(Enum):
    STEP_BY_STEP_ANIMATION = "Step-by-step Animation"
    ALGORITHM_FLOW_DIAGRAM = "Algorithm Flow Diagram"
    MEMORY_LAYOUT_DIAGRAM = "Memory Layout Diagram"
    COMPLEXITY_ANALYSIS_CHART = "Complexity Analysis Chart"
    STATE_TRANSITION_DIAGRAM = "State Transition Diagram"
    EXECUTION_TRACE = "Execution Trace"
    COMPARISON_TABLE = "Comparison Table"
    INTERACTIVE_SIMULATION = "Interactive Simulation"

class LearningStyle(Enum):
    VISUAL_SPATIAL = "Visual-Spatial"
    KINESTHETIC = "Kinesthetic"
    LOGICAL_MATHEMATICAL = "Logical-Mathematical"
    VERBAL_LINGUISTIC = "Verbal-Linguistic"

@dataclass
class VisualElement:
    id: str
    type: VisualizationType
    title: str
    description: str
    target_learning_styles: List[LearningStyle]
    content: Dict[str, Any]
    complexity_level: str
    estimated_time_minutes: int
    prerequisites: List[str] = field(default_factory=list)
    follow_up_activities: List[str] = field(default_factory=list)

@dataclass
class AnimationFrame:
    frame_number: int
    description: str
    state: Dict[str, Any]
    highlighted_elements: List[str]
    explanation_text: str
    code_line: Optional[int] = None
    time_complexity_note: str = ""
    space_complexity_note: str = ""

@dataclass
class VisualLearningPlan:
    problem_id: str
    visual_elements: List[VisualElement]
    recommended_sequence: List[str]
    adaptive_branches: Dict[str, List[str]]  # For different learning paths
    assessment_checkpoints: List[str]

class VisualContentGenerator(ABC):
    """Base class for generating visual content"""

    @abstractmethod
    def generate_step_by_step_animation(self, problem: Problem, solution_code: str) -> List[AnimationFrame]:
        pass

    @abstractmethod
    def generate_memory_diagram(self, problem: Problem, solution_code: str) -> VisualElement:
        pass

    @abstractmethod
    def generate_complexity_chart(self, problem: Problem, solutions: List[str]) -> VisualElement:
        pass

class ArrayVisualGenerator(VisualContentGenerator):
    """Visual content generator for array problems"""

    def generate_step_by_step_animation(self, problem: Problem, solution_code: str) -> List[AnimationFrame]:
        """Generate step-by-step animation for array problems"""
        frames = []

        if problem.id == "two_sum":
            frames = [
                AnimationFrame(
                    frame_number=1,
                    description="Initialize hash map and iterate through array",
                    state={
                        "array": [2, 7, 11, 15],
                        "target": 9,
                        "hash_map": {},
                        "current_index": 0,
                        "current_value": 2
                    },
                    highlighted_elements=["current_index"],
                    explanation_text="Start with empty hash map. Check first element (2).",
                    code_line=1,
                    time_complexity_note="O(1) hash map lookup",
                    space_complexity_note="O(n) hash map storage"
                ),

                AnimationFrame(
                    frame_number=2,
                    description="Calculate complement and check hash map",
                    state={
                        "array": [2, 7, 11, 15],
                        "target": 9,
                        "hash_map": {},
                        "current_index": 0,
                        "current_value": 2,
                        "complement": 7
                    },
                    highlighted_elements=["complement", "hash_map"],
                    explanation_text="Complement = 9 - 2 = 7. Check if 7 exists in hash map (it doesn't).",
                    code_line=2,
                    time_complexity_note="O(1) hash map lookup"
                ),

                AnimationFrame(
                    frame_number=3,
                    description="Store current value in hash map",
                    state={
                        "array": [2, 7, 11, 15],
                        "target": 9,
                        "hash_map": {2: 0},
                        "current_index": 1,
                        "current_value": 7
                    },
                    highlighted_elements=["hash_map"],
                    explanation_text="Store value 2 with index 0 in hash map. Move to next element (7).",
                    code_line=3
                ),

                AnimationFrame(
                    frame_number=4,
                    description="Found solution!",
                    state={
                        "array": [2, 7, 11, 15],
                        "target": 9,
                        "hash_map": {2: 0},
                        "current_index": 1,
                        "current_value": 7,
                        "complement": 2,
                        "solution": [0, 1]
                    },
                    highlighted_elements=["solution", "array[0]", "array[1]"],
                    explanation_text="Complement = 9 - 7 = 2. Found 2 in hash map at index 0. Return [0, 1].",
                    code_line=4,
                    time_complexity_note="Total: O(n)",
                    space_complexity_note="Total: O(n)"
                )
            ]

        elif problem.id == "three_sum":
            frames = [
                AnimationFrame(
                    frame_number=1,
                    description="Sort array for two pointers approach",
                    state={
                        "original_array": [-1, 0, 1, 2, -1, -4],
                        "sorted_array": [-4, -1, -1, 0, 1, 2],
                        "result": []
                    },
                    highlighted_elements=["sorted_array"],
                    explanation_text="First, sort the array to enable two pointers technique.",
                    time_complexity_note="O(n log n) for sorting"
                ),

                AnimationFrame(
                    frame_number=2,
                    description="Fix first element, use two pointers for remaining",
                    state={
                        "array": [-4, -1, -1, 0, 1, 2],
                        "fixed_index": 0,
                        "fixed_value": -4,
                        "left_pointer": 1,
                        "right_pointer": 5,
                        "target_sum": 4  # Need to find 4 to make total 0
                    },
                    highlighted_elements=["fixed_index", "left_pointer", "right_pointer"],
                    explanation_text="Fix first element (-4). Use two pointers to find pair that sums to 4.",
                    time_complexity_note="O(n) for each fixed element"
                ),

                AnimationFrame(
                    frame_number=3,
                    description="Current sum too small, move left pointer right",
                    state={
                        "array": [-4, -1, -1, 0, 1, 2],
                        "fixed_index": 0,
                        "left_pointer": 2,
                        "right_pointer": 5,
                        "current_sum": -3,  # -4 + (-1) + 2 = -3
                        "target_sum": 0
                    },
                    highlighted_elements=["left_pointer"],
                    explanation_text="Sum = -4 + (-1) + 2 = -3 < 0. Move left pointer right to increase sum.",
                    space_complexity_note="O(1) additional space for pointers"
                )
            ]

        return frames

    def generate_memory_diagram(self, problem: Problem, solution_code: str) -> VisualElement:
        """Generate memory layout diagram for array problems"""

        if problem.id == "two_sum":
            content = {
                "memory_sections": [
                    {
                        "name": "Input Array",
                        "type": "array",
                        "size": "n elements",
                        "memory_usage": "O(1) - given input",
                        "visualization": {
                            "type": "horizontal_boxes",
                            "elements": ["2", "7", "11", "15"],
                            "indices": ["0", "1", "2", "3"],
                            "colors": ["blue", "blue", "blue", "blue"]
                        }
                    },
                    {
                        "name": "Hash Map",
                        "type": "hash_table",
                        "size": "up to n elements",
                        "memory_usage": "O(n) - worst case",
                        "visualization": {
                            "type": "key_value_pairs",
                            "pairs": [
                                {"key": "2", "value": "0", "hash": "h(2)"},
                                {"key": "7", "value": "1", "hash": "h(7)"}
                            ],
                            "colors": ["green", "green"]
                        }
                    },
                    {
                        "name": "Result Array",
                        "type": "array",
                        "size": "2 elements",
                        "memory_usage": "O(1) - constant size",
                        "visualization": {
                            "type": "horizontal_boxes",
                            "elements": ["0", "1"],
                            "colors": ["red", "red"]
                        }
                    }
                ],
                "memory_timeline": [
                    {"step": 1, "action": "Allocate hash map", "memory_used": "O(1)"},
                    {"step": 2, "action": "Add elements to hash map", "memory_used": "O(k) where k = current elements"},
                    {"step": 3, "action": "Return result array", "memory_used": "O(1)"}
                ],
                "optimization_notes": [
                    "Hash map grows dynamically - not all n elements may be stored",
                    "Early return saves memory when solution found quickly",
                    "Trade-off: O(n) extra space for O(n) time instead of O(n²) time with O(1) space"
                ]
            }

        else:  # Generic array problem
            content = {
                "memory_sections": [
                    {
                        "name": "Input Array",
                        "type": "array",
                        "memory_usage": "O(1) - input space",
                        "visualization": {"type": "array_representation"}
                    }
                ],
                "optimization_notes": ["Analyze specific problem for detailed memory layout"]
            }

        return VisualElement(
            id=f"{problem.id}_memory_diagram",
            type=VisualizationType.MEMORY_LAYOUT_DIAGRAM,
            title=f"Memory Layout: {problem.title}",
            description=f"Visual representation of memory usage in {problem.title}",
            target_learning_styles=[LearningStyle.VISUAL_SPATIAL, LearningStyle.LOGICAL_MATHEMATICAL],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=8
        )

    def generate_complexity_chart(self, problem: Problem, solutions: List[str]) -> VisualElement:
        """Generate complexity analysis chart"""

        if problem.id == "two_sum":
            content = {
                "approaches": [
                    {
                        "name": "Brute Force",
                        "time_complexity": "O(n²)",
                        "space_complexity": "O(1)",
                        "description": "Check all pairs of elements",
                        "implementation": "Nested loops",
                        "pros": ["Simple to understand", "No extra space"],
                        "cons": ["Poor time complexity", "Not scalable"]
                    },
                    {
                        "name": "Hash Map",
                        "time_complexity": "O(n)",
                        "space_complexity": "O(n)",
                        "description": "Use hash map for O(1) lookups",
                        "implementation": "Single pass with hash map",
                        "pros": ["Optimal time complexity", "Single pass"],
                        "cons": ["Extra space required", "Hash collisions possible"]
                    },
                    {
                        "name": "Two Pointers (if sorted)",
                        "time_complexity": "O(n log n)",
                        "space_complexity": "O(1)",
                        "description": "Sort first, then use two pointers",
                        "implementation": "Sort + two pointers",
                        "pros": ["No extra space", "Works for sorted input"],
                        "cons": ["Sorting overhead", "Changes input order"]
                    }
                ],
                "comparison_chart": {
                    "x_axis": "Input Size (n)",
                    "y_axis": "Operations Count",
                    "curves": [
                        {
                            "name": "Brute Force O(n²)",
                            "data_points": [(10, 100), (100, 10000), (1000, 1000000)],
                            "color": "red"
                        },
                        {
                            "name": "Hash Map O(n)",
                            "data_points": [(10, 10), (100, 100), (1000, 1000)],
                            "color": "green"
                        },
                        {
                            "name": "Two Pointers O(n log n)",
                            "data_points": [(10, 33), (100, 664), (1000, 9966)],
                            "color": "blue"
                        }
                    ]
                },
                "scalability_analysis": {
                    "small_input": "n < 100: All approaches work fine",
                    "medium_input": "100 < n < 10000: Hash map clearly better",
                    "large_input": "n > 10000: Hash map essential, brute force impractical"
                },
                "real_world_considerations": [
                    "Memory constraints may favor O(1) space solutions",
                    "Hash map constants matter for small inputs",
                    "Sorting overhead affects two-pointers approach"
                ]
            }

        else:  # Generic complexity chart
            content = {
                "approaches": [
                    {
                        "name": "Solution Analysis",
                        "description": "Analyze time and space complexity for this problem"
                    }
                ]
            }

        return VisualElement(
            id=f"{problem.id}_complexity_chart",
            type=VisualizationType.COMPLEXITY_ANALYSIS_CHART,
            title=f"Complexity Analysis: {problem.title}",
            description=f"Compare different approaches for {problem.title}",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL, LearningStyle.VISUAL_SPATIAL],
            content=content,
            complexity_level="advanced",
            estimated_time_minutes=12
        )

class StringVisualGenerator(VisualContentGenerator):
    """Visual content generator for string problems"""

    def generate_step_by_step_animation(self, problem: Problem, solution_code: str) -> List[AnimationFrame]:
        if problem.id == "longest_substring":
            return [
                AnimationFrame(
                    frame_number=1,
                    description="Initialize sliding window",
                    state={
                        "string": "abcabcbb",
                        "window_start": 0,
                        "window_end": 0,
                        "seen_chars": set(),
                        "max_length": 0,
                        "current_substring": "a"
                    },
                    highlighted_elements=["window_start", "window_end"],
                    explanation_text="Start with window of size 1. Track seen characters.",
                    code_line=1
                ),

                AnimationFrame(
                    frame_number=2,
                    description="Expand window while characters are unique",
                    state={
                        "string": "abcabcbb",
                        "window_start": 0,
                        "window_end": 2,
                        "seen_chars": {"a", "b", "c"},
                        "max_length": 3,
                        "current_substring": "abc"
                    },
                    highlighted_elements=["current_substring"],
                    explanation_text="Window expanded to 'abc'. All characters unique, length = 3.",
                    time_complexity_note="O(1) set operations"
                ),

                AnimationFrame(
                    frame_number=3,
                    description="Duplicate found, shrink window",
                    state={
                        "string": "abcabcbb",
                        "window_start": 1,
                        "window_end": 3,
                        "seen_chars": {"b", "c", "a"},
                        "max_length": 3,
                        "current_substring": "bca",
                        "duplicate_char": "a"
                    },
                    highlighted_elements=["duplicate_char", "window_start"],
                    explanation_text="Found duplicate 'a'. Move start pointer past first 'a'.",
                    space_complexity_note="O(min(m,n)) for character set"
                )
            ]

        return []

    def generate_memory_diagram(self, problem: Problem, solution_code: str) -> VisualElement:
        content = {
            "memory_sections": [
                {
                    "name": "Input String",
                    "type": "string",
                    "memory_usage": "O(1) - input",
                    "visualization": {"type": "character_array"}
                },
                {
                    "name": "Character Set",
                    "type": "hash_set",
                    "memory_usage": "O(min(m,n))",
                    "visualization": {"type": "hash_set_representation"}
                }
            ]
        }

        return VisualElement(
            id=f"{problem.id}_memory_diagram",
            type=VisualizationType.MEMORY_LAYOUT_DIAGRAM,
            title=f"Memory Layout: {problem.title}",
            description="String problem memory visualization",
            target_learning_styles=[LearningStyle.VISUAL_SPATIAL],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=6
        )

    def generate_complexity_chart(self, problem: Problem, solutions: List[str]) -> VisualElement:
        return self._generate_generic_complexity_chart(problem)

    def _generate_generic_complexity_chart(self, problem: Problem) -> VisualElement:
        content = {
            "approaches": [
                {
                    "name": "Sliding Window",
                    "time_complexity": "O(n)",
                    "space_complexity": "O(min(m,n))",
                    "description": "Optimal approach for most string problems"
                }
            ]
        }

        return VisualElement(
            id=f"{problem.id}_complexity_chart",
            type=VisualizationType.COMPLEXITY_ANALYSIS_CHART,
            title=f"Complexity Analysis: {problem.title}",
            description="Complexity analysis for string problem",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=8
        )

class LinkedListVisualGenerator(VisualContentGenerator):
    """Visual content generator for linked list problems"""

    def generate_step_by_step_animation(self, problem: Problem, solution_code: str) -> List[AnimationFrame]:
        if problem.id == "reverse_linked_list":
            return [
                AnimationFrame(
                    frame_number=1,
                    description="Initialize three pointers",
                    state={
                        "original_list": "1 -> 2 -> 3 -> 4 -> 5 -> NULL",
                        "prev": "NULL",
                        "current": "1",
                        "next": "2"
                    },
                    highlighted_elements=["prev", "current", "next"],
                    explanation_text="Start with prev=NULL, current=head, next=current.next",
                    code_line=1
                ),

                AnimationFrame(
                    frame_number=2,
                    description="Reverse first link",
                    state={
                        "list_state": "NULL <- 1    2 -> 3 -> 4 -> 5 -> NULL",
                        "prev": "1",
                        "current": "2",
                        "next": "3"
                    },
                    highlighted_elements=["reversed_link"],
                    explanation_text="Point current.next to prev. Move all pointers forward.",
                    space_complexity_note="O(1) - only using 3 pointers"
                ),

                AnimationFrame(
                    frame_number=3,
                    description="Continue reversing",
                    state={
                        "list_state": "NULL <- 1 <- 2    3 -> 4 -> 5 -> NULL",
                        "prev": "2",
                        "current": "3",
                        "next": "4"
                    },
                    highlighted_elements=["prev", "current"],
                    explanation_text="Repeat: reverse link, move pointers. Pattern continues.",
                    time_complexity_note="O(n) - visit each node once"
                )
            ]

        return []

    def generate_memory_diagram(self, problem: Problem, solution_code: str) -> VisualElement:
        content = {
            "memory_sections": [
                {
                    "name": "Original Nodes",
                    "type": "linked_nodes",
                    "memory_usage": "O(1) - modifying in place",
                    "visualization": {
                        "type": "linked_list_nodes",
                        "nodes": [
                            {"value": "1", "next_ptr": "node2"},
                            {"value": "2", "next_ptr": "node3"},
                            {"value": "3", "next_ptr": "NULL"}
                        ]
                    }
                },
                {
                    "name": "Pointer Variables",
                    "type": "variables",
                    "memory_usage": "O(1) - three pointers",
                    "visualization": {
                        "type": "pointer_diagram",
                        "pointers": ["prev", "current", "next"]
                    }
                }
            ],
            "transformation_steps": [
                "Only pointer directions change",
                "Node values remain the same",
                "No additional memory allocated",
                "In-place reversal achieved"
            ]
        }

        return VisualElement(
            id=f"{problem.id}_memory_diagram",
            type=VisualizationType.MEMORY_LAYOUT_DIAGRAM,
            title=f"Memory Layout: {problem.title}",
            description="Linked list memory visualization",
            target_learning_styles=[LearningStyle.VISUAL_SPATIAL, LearningStyle.KINESTHETIC],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=10
        )

    def generate_complexity_chart(self, problem: Problem, solutions: List[str]) -> VisualElement:
        content = {
            "approaches": [
                {
                    "name": "Iterative (3 pointers)",
                    "time_complexity": "O(n)",
                    "space_complexity": "O(1)",
                    "description": "In-place reversal using three pointers",
                    "pros": ["Optimal space", "Simple logic"],
                    "cons": ["Multiple pointer management"]
                },
                {
                    "name": "Recursive",
                    "time_complexity": "O(n)",
                    "space_complexity": "O(n)",
                    "description": "Recursive reversal with call stack",
                    "pros": ["Elegant solution", "Clear logic"],
                    "cons": ["Call stack overhead", "Stack overflow risk"]
                }
            ]
        }

        return VisualElement(
            id=f"{problem.id}_complexity_chart",
            type=VisualizationType.COMPLEXITY_ANALYSIS_CHART,
            title=f"Complexity Analysis: {problem.title}",
            description="Compare iterative vs recursive approaches",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=8
        )

class TreeVisualGenerator(VisualContentGenerator):
    """Visual content generator for tree problems"""

    def generate_step_by_step_animation(self, problem: Problem, solution_code: str) -> List[AnimationFrame]:
        if problem.id == "binary_tree_inorder":
            return [
                AnimationFrame(
                    frame_number=1,
                    description="Start at root, go left",
                    state={
                        "tree_structure": "Tree with root 1",
                        "current_node": "1",
                        "stack": ["1"],
                        "result": [],
                        "phase": "going_left"
                    },
                    highlighted_elements=["current_node", "stack"],
                    explanation_text="Start at root. Push onto stack and go left as far as possible.",
                    code_line=1
                ),

                AnimationFrame(
                    frame_number=2,
                    description="Reached leftmost node",
                    state={
                        "current_node": "NULL",
                        "stack": ["1", "2", "4"],
                        "result": [],
                        "leftmost_reached": True
                    },
                    highlighted_elements=["stack", "leftmost_node"],
                    explanation_text="Reached leftmost node (4). Stack contains path from root.",
                    space_complexity_note="O(h) stack space where h = height"
                ),

                AnimationFrame(
                    frame_number=3,
                    description="Process node and go right",
                    state={
                        "current_node": "4",
                        "stack": ["1", "2"],
                        "result": ["4"],
                        "processing_node": "4"
                    },
                    highlighted_elements=["result", "processing_node"],
                    explanation_text="Pop from stack (4), add to result, go right (NULL for 4).",
                    time_complexity_note="O(n) - visit each node once"
                )
            ]

        return []

    def generate_memory_diagram(self, problem: Problem, solution_code: str) -> VisualElement:
        content = {
            "memory_sections": [
                {
                    "name": "Tree Nodes",
                    "type": "tree_structure",
                    "memory_usage": "O(n) - input tree",
                    "visualization": {
                        "type": "binary_tree",
                        "structure": "Hierarchical node layout"
                    }
                },
                {
                    "name": "Call Stack / Explicit Stack",
                    "type": "stack",
                    "memory_usage": "O(h) - height of tree",
                    "visualization": {
                        "type": "stack_visualization",
                        "max_depth": "log(n) for balanced, n for skewed"
                    }
                },
                {
                    "name": "Result Array",
                    "type": "array",
                    "memory_usage": "O(n) - output space",
                    "visualization": {
                        "type": "dynamic_array",
                        "growth": "Linear with number of nodes"
                    }
                }
            ]
        }

        return VisualElement(
            id=f"{problem.id}_memory_diagram",
            type=VisualizationType.MEMORY_LAYOUT_DIAGRAM,
            title=f"Memory Layout: {problem.title}",
            description="Tree traversal memory visualization",
            target_learning_styles=[LearningStyle.VISUAL_SPATIAL],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=10
        )

    def generate_complexity_chart(self, problem: Problem, solutions: List[str]) -> VisualElement:
        content = {
            "approaches": [
                {
                    "name": "Recursive",
                    "time_complexity": "O(n)",
                    "space_complexity": "O(h)",
                    "description": "Natural recursive implementation",
                    "space_details": "O(log n) for balanced, O(n) for skewed tree"
                },
                {
                    "name": "Iterative with Stack",
                    "time_complexity": "O(n)",
                    "space_complexity": "O(h)",
                    "description": "Explicit stack to simulate recursion",
                    "space_details": "Same space as recursive but explicit control"
                },
                {
                    "name": "Morris Traversal",
                    "time_complexity": "O(n)",
                    "space_complexity": "O(1)",
                    "description": "Threaded binary tree approach",
                    "space_details": "Modifies tree temporarily, then restores"
                }
            ]
        }

        return VisualElement(
            id=f"{problem.id}_complexity_chart",
            type=VisualizationType.COMPLEXITY_ANALYSIS_CHART,
            title=f"Complexity Analysis: {problem.title}",
            description="Compare tree traversal approaches",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL],
            content=content,
            complexity_level="advanced",
            estimated_time_minutes=12
        )

class UniversalVisualLearningSystem:
    """Universal system for generating visual learning aids for ALL problem types"""

    def __init__(self):
        self.generators: Dict[DataStructure, VisualContentGenerator] = {
            DataStructure.ARRAY: ArrayVisualGenerator(),
            DataStructure.STRING: StringVisualGenerator(),
            DataStructure.LINKED_LIST: LinkedListVisualGenerator(),
            DataStructure.TREE: TreeVisualGenerator(),
            # Add more generators as needed
        }

        self.visual_plans: Dict[str, VisualLearningPlan] = {}
        self.user_preferences: Dict[str, List[LearningStyle]] = {}

    def generate_comprehensive_visual_plan(self, problem: Problem, solution_code: str = "") -> VisualLearningPlan:
        """Generate comprehensive visual learning plan for any problem"""

        generator = self.generators.get(problem.primary_structure)
        if not generator:
            generator = self._get_default_generator()

        visual_elements = []

        # 1. Step-by-step Animation (Universal)
        animation_frames = generator.generate_step_by_step_animation(problem, solution_code)
        if animation_frames:
            visual_elements.append(VisualElement(
                id=f"{problem.id}_animation",
                type=VisualizationType.STEP_BY_STEP_ANIMATION,
                title=f"Step-by-Step: {problem.title}",
                description=f"Animated walkthrough of {problem.title} solution",
                target_learning_styles=[LearningStyle.VISUAL_SPATIAL, LearningStyle.KINESTHETIC],
                content={"frames": [frame.__dict__ for frame in animation_frames]},
                complexity_level="beginner",
                estimated_time_minutes=15
            ))

        # 2. Memory Layout Diagram (Universal)
        memory_diagram = generator.generate_memory_diagram(problem, solution_code)
        visual_elements.append(memory_diagram)

        # 3. Complexity Analysis Chart (Universal)
        complexity_chart = generator.generate_complexity_chart(problem, [solution_code])
        visual_elements.append(complexity_chart)

        # 4. Algorithm Flow Diagram (Universal)
        flow_diagram = self._generate_algorithm_flow_diagram(problem, solution_code)
        visual_elements.append(flow_diagram)

        # 5. State Transition Diagram (For applicable problems)
        if self._needs_state_diagram(problem):
            state_diagram = self._generate_state_transition_diagram(problem)
            visual_elements.append(state_diagram)

        # 6. Execution Trace (Universal)
        execution_trace = self._generate_execution_trace(problem, solution_code)
        visual_elements.append(execution_trace)

        # 7. Comparison Table (Universal)
        comparison_table = self._generate_comparison_table(problem)
        visual_elements.append(comparison_table)

        # 8. Interactive Simulation (Universal)
        interactive_sim = self._generate_interactive_simulation(problem)
        visual_elements.append(interactive_sim)

        # Create adaptive learning sequence
        recommended_sequence = self._create_adaptive_sequence(visual_elements)
        adaptive_branches = self._create_adaptive_branches(visual_elements)

        plan = VisualLearningPlan(
            problem_id=problem.id,
            visual_elements=visual_elements,
            recommended_sequence=recommended_sequence,
            adaptive_branches=adaptive_branches,
            assessment_checkpoints=self._create_assessment_checkpoints(visual_elements)
        )

        self.visual_plans[problem.id] = plan
        return plan

    def _generate_algorithm_flow_diagram(self, problem: Problem, solution_code: str) -> VisualElement:
        """Generate algorithm flow diagram for any problem"""

        # Generic flow diagram structure
        content = {
            "flow_steps": [
                {
                    "id": "input",
                    "type": "input",
                    "label": "Input Analysis",
                    "description": "Understand problem constraints and requirements",
                    "next": ["approach_selection"]
                },
                {
                    "id": "approach_selection",
                    "type": "decision",
                    "label": "Choose Approach",
                    "description": "Select optimal algorithm/data structure",
                    "options": ["brute_force", "optimized"],
                    "next": ["implementation"]
                },
                {
                    "id": "implementation",
                    "type": "process",
                    "label": "Core Implementation",
                    "description": "Implement the chosen algorithm",
                    "next": ["edge_cases"]
                },
                {
                    "id": "edge_cases",
                    "type": "process",
                    "label": "Handle Edge Cases",
                    "description": "Consider boundary conditions",
                    "next": ["output"]
                },
                {
                    "id": "output",
                    "type": "output",
                    "label": "Return Result",
                    "description": "Format and return solution",
                    "next": []
                }
            ],
            "decision_points": [
                "Time vs Space trade-offs",
                "Input size considerations",
                "Edge case handling"
            ],
            "optimization_opportunities": [
                "Early termination conditions",
                "Caching/memoization",
                "Data structure choice"
            ]
        }

        # Customize based on problem type
        if problem.primary_structure == DataStructure.ARRAY:
            content["array_specific"] = {
                "index_management": "Careful pointer/index handling",
                "bounds_checking": "Prevent index out of bounds",
                "sorting_consideration": "Sort if beneficial for algorithm"
            }
        elif problem.primary_structure == DataStructure.TREE:
            content["tree_specific"] = {
                "traversal_choice": "Choose appropriate traversal method",
                "null_handling": "Handle null nodes properly",
                "recursion_vs_iteration": "Consider call stack limits"
            }

        return VisualElement(
            id=f"{problem.id}_flow_diagram",
            type=VisualizationType.ALGORITHM_FLOW_DIAGRAM,
            title=f"Algorithm Flow: {problem.title}",
            description=f"Step-by-step algorithm flow for {problem.title}",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL, LearningStyle.VISUAL_SPATIAL],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=10
        )

    def _generate_state_transition_diagram(self, problem: Problem) -> VisualElement:
        """Generate state transition diagram for applicable problems"""

        content = {
            "states": [
                {"id": "initial", "name": "Initial State", "description": "Problem setup"},
                {"id": "processing", "name": "Processing", "description": "Core algorithm execution"},
                {"id": "final", "name": "Final State", "description": "Solution found"}
            ],
            "transitions": [
                {"from": "initial", "to": "processing", "condition": "Start algorithm"},
                {"from": "processing", "to": "processing", "condition": "Continue iteration"},
                {"from": "processing", "to": "final", "condition": "Solution found/complete"}
            ],
            "invariants": [
                "Data structure integrity maintained",
                "Algorithm preconditions preserved"
            ]
        }

        return VisualElement(
            id=f"{problem.id}_state_diagram",
            type=VisualizationType.STATE_TRANSITION_DIAGRAM,
            title=f"State Transitions: {problem.title}",
            description=f"State changes during {problem.title} execution",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL],
            content=content,
            complexity_level="advanced",
            estimated_time_minutes=8
        )

    def _generate_execution_trace(self, problem: Problem, solution_code: str) -> VisualElement:
        """Generate detailed execution trace"""

        content = {
            "trace_format": "step_by_step",
            "trace_elements": [
                "Variable values at each step",
                "Function call stack",
                "Memory allocations/deallocations",
                "Conditional branch outcomes",
                "Loop iteration counts"
            ],
            "debugging_insights": [
                "Common places where bugs occur",
                "How to verify correctness at each step",
                "Performance bottlenecks identification"
            ],
            "profiling_data": {
                "time_spent_per_operation": "Breakdown of time usage",
                "memory_peak_usage": "Maximum memory consumption",
                "cache_hit_rates": "Memory access patterns"
            }
        }

        return VisualElement(
            id=f"{problem.id}_execution_trace",
            type=VisualizationType.EXECUTION_TRACE,
            title=f"Execution Trace: {problem.title}",
            description=f"Detailed execution analysis for {problem.title}",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL, LearningStyle.VERBAL_LINGUISTIC],
            content=content,
            complexity_level="advanced",
            estimated_time_minutes=15
        )

    def _generate_comparison_table(self, problem: Problem) -> VisualElement:
        """Generate comparison table of different approaches"""

        content = {
            "comparison_criteria": [
                "Time Complexity",
                "Space Complexity",
                "Implementation Difficulty",
                "Code Readability",
                "Real-world Performance",
                "Scalability"
            ],
            "approaches": [
                {
                    "name": "Approach 1",
                    "scores": {"time": "Good", "space": "Excellent", "difficulty": "Easy"}
                },
                {
                    "name": "Approach 2",
                    "scores": {"time": "Excellent", "space": "Good", "difficulty": "Medium"}
                }
            ],
            "recommendation_matrix": {
                "small_input": "Any approach works",
                "large_input": "Use optimal time complexity",
                "memory_constrained": "Use space-optimal approach",
                "interview_setting": "Balance clarity and optimality"
            }
        }

        return VisualElement(
            id=f"{problem.id}_comparison_table",
            type=VisualizationType.COMPARISON_TABLE,
            title=f"Approach Comparison: {problem.title}",
            description=f"Compare different solutions for {problem.title}",
            target_learning_styles=[LearningStyle.LOGICAL_MATHEMATICAL, LearningStyle.VERBAL_LINGUISTIC],
            content=content,
            complexity_level="intermediate",
            estimated_time_minutes=10
        )

    def _generate_interactive_simulation(self, problem: Problem) -> VisualElement:
        """Generate interactive simulation framework"""

        content = {
            "simulation_type": "interactive_step_through",
            "user_controls": [
                "Step forward/backward",
                "Speed control",
                "Pause/play",
                "Reset to beginning",
                "Jump to specific step"
            ],
            "interactive_elements": [
                "Click on data structures to inspect",
                "Modify input values to see changes",
                "Toggle different algorithm variants",
                "Compare multiple approaches side-by-side"
            ],
            "learning_objectives": [
                "Understand algorithm behavior",
                "Experiment with different inputs",
                "Visualize complexity differences",
                "Build intuition through interaction"
            ],
            "gamification_elements": [
                "Predict next step challenges",
                "Optimization puzzles",
                "Performance comparison leaderboards"
            ]
        }

        return VisualElement(
            id=f"{problem.id}_interactive_sim",
            type=VisualizationType.INTERACTIVE_SIMULATION,
            title=f"Interactive Simulation: {problem.title}",
            description=f"Hands-on exploration of {problem.title}",
            target_learning_styles=[LearningStyle.KINESTHETIC, LearningStyle.VISUAL_SPATIAL],
            content=content,
            complexity_level="beginner",
            estimated_time_minutes=20
        )

    def _create_adaptive_sequence(self, visual_elements: List[VisualElement]) -> List[str]:
        """Create recommended sequence based on complexity progression"""

        # Sort by complexity and estimated time
        sorted_elements = sorted(visual_elements, key=lambda x: (
            {"beginner": 1, "intermediate": 2, "advanced": 3}[x.complexity_level],
            x.estimated_time_minutes
        ))

        return [elem.id for elem in sorted_elements]

    def _create_adaptive_branches(self, visual_elements: List[VisualElement]) -> Dict[str, List[str]]:
        """Create adaptive branches for different learning styles"""

        branches = {
            "visual_first": [],
            "theory_first": [],
            "hands_on_first": []
        }

        for elem in visual_elements:
            if LearningStyle.VISUAL_SPATIAL in elem.target_learning_styles:
                branches["visual_first"].append(elem.id)
            if LearningStyle.LOGICAL_MATHEMATICAL in elem.target_learning_styles:
                branches["theory_first"].append(elem.id)
            if LearningStyle.KINESTHETIC in elem.target_learning_styles:
                branches["hands_on_first"].append(elem.id)

        return branches

    def _create_assessment_checkpoints(self, visual_elements: List[VisualElement]) -> List[str]:
        """Create assessment checkpoints throughout learning"""

        checkpoints = []
        cumulative_time = 0

        for elem in visual_elements:
            cumulative_time += elem.estimated_time_minutes
            if cumulative_time >= 20:  # Every 20 minutes
                checkpoints.append(f"checkpoint_after_{elem.id}")
                cumulative_time = 0

        return checkpoints

    def _needs_state_diagram(self, problem: Problem) -> bool:
        """Determine if problem benefits from state transition diagram"""

        state_beneficial_patterns = [
            AlgorithmPattern.DYNAMIC_PROGRAMMING,
            AlgorithmPattern.BACKTRACKING,
            AlgorithmPattern.GRAPH_TRAVERSAL
        ]

        return any(pattern in problem.algorithm_patterns for pattern in state_beneficial_patterns)

    def _get_default_generator(self) -> VisualContentGenerator:
        """Get default generator for unknown data structures"""
        return ArrayVisualGenerator()  # Use array generator as fallback

    def get_personalized_visual_plan(self, problem: Problem, user_id: str,
                                   learning_styles: List[LearningStyle]) -> VisualLearningPlan:
        """Get personalized visual plan based on user preferences"""

        base_plan = self.generate_comprehensive_visual_plan(problem)

        # Filter and reorder based on learning styles
        personalized_elements = []
        for elem in base_plan.visual_elements:
            if any(style in elem.target_learning_styles for style in learning_styles):
                personalized_elements.append(elem)

        # If no matches, include all elements
        if not personalized_elements:
            personalized_elements = base_plan.visual_elements

        # Reorder based on preference
        style_priority = {style: i for i, style in enumerate(learning_styles)}

        def style_score(elem):
            scores = [style_priority.get(style, 999) for style in elem.target_learning_styles]
            return min(scores) if scores else 999

        personalized_elements.sort(key=style_score)

        base_plan.visual_elements = personalized_elements
        base_plan.recommended_sequence = [elem.id for elem in personalized_elements]

        return base_plan

    def export_visual_plan(self, problem_id: str) -> Dict:
        """Export visual plan for external use"""

        if problem_id not in self.visual_plans:
            return {"error": "Visual plan not found"}

        plan = self.visual_plans[problem_id]

        return {
            "problem_id": plan.problem_id,
            "total_elements": len(plan.visual_elements),
            "estimated_total_time": sum(elem.estimated_time_minutes for elem in plan.visual_elements),
            "complexity_levels": list(set(elem.complexity_level for elem in plan.visual_elements)),
            "visualization_types": list(set(elem.type.value for elem in plan.visual_elements)),
            "recommended_sequence": plan.recommended_sequence,
            "adaptive_branches": plan.adaptive_branches,
            "assessment_checkpoints": plan.assessment_checkpoints
        }

# Example usage
if __name__ == "__main__":
    from ..cross_reference.problem_matrix import create_comprehensive_problem_set

    # Create system and problem matrix
    visual_system = UniversalVisualLearningSystem()
    matrix = create_comprehensive_problem_set()

    # Test with different problem types
    test_problems = ["two_sum", "longest_substring", "reverse_linked_list", "binary_tree_inorder"]

    for problem_id in test_problems:
        if problem_id in matrix.problems:
            problem = matrix.problems[problem_id]

            print(f"\n=== Visual Plan for {problem.title} ===")

            # Generate comprehensive plan
            visual_plan = visual_system.generate_comprehensive_visual_plan(problem)

            print(f"Total visual elements: {len(visual_plan.visual_elements)}")
            print(f"Estimated time: {sum(elem.estimated_time_minutes for elem in visual_plan.visual_elements)} minutes")

            print("\nVisual Elements:")
            for elem in visual_plan.visual_elements:
                print(f"  - {elem.title} ({elem.type.value}) - {elem.estimated_time_minutes}min")

            print(f"\nRecommended sequence: {visual_plan.recommended_sequence}")

            # Test personalized plan
            user_learning_styles = [LearningStyle.VISUAL_SPATIAL, LearningStyle.KINESTHETIC]
            personalized_plan = visual_system.get_personalized_visual_plan(
                problem, "test_user", user_learning_styles
            )

            print(f"\nPersonalized plan elements: {len(personalized_plan.visual_elements)}")

            # Export plan
            exported = visual_system.export_visual_plan(problem.id)
            print(f"\nExported plan summary: {exported}")