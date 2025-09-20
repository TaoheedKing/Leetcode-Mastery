#!/usr/bin/env python3
"""
Algorithm Animation System
=========================

This module provides ASCII-based animations for various algorithms
to help visualize their execution step by step.
"""

import time
import os
import sys
from typing import List, Tuple, Optional, Dict, Any

class AnimationEngine:
    """Base class for creating algorithm animations."""

    def __init__(self, delay: float = 1.0):
        self.delay = delay
        self.frame_count = 0

    def clear_screen(self):
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def display_frame(self, content: str, title: str = ""):
        """Display a single animation frame."""
        self.clear_screen()
        print("=" * 60)
        if title:
            print(f"  {title}")
            print("=" * 60)
        print(content)
        print("=" * 60)
        print(f"Frame: {self.frame_count}")
        self.frame_count += 1
        time.sleep(self.delay)

    def animate(self, frames: List[Tuple[str, str]], title: str = "Algorithm Animation"):
        """Animate a sequence of frames."""
        print(f"Starting {title}")
        print("Press Ctrl+C to stop animation")
        time.sleep(1)

        try:
            for frame_content, frame_title in frames:
                self.display_frame(frame_content, frame_title)
        except KeyboardInterrupt:
            print("\nAnimation stopped by user")

class SortingAnimations:
    """Animations for sorting algorithms."""

    def __init__(self, delay: float = 1.5):
        self.engine = AnimationEngine(delay)

    def visualize_array(self, arr: List[int], highlight: List[int] = None,
                       comparing: List[int] = None, sorted_portion: int = -1) -> str:
        """Create ASCII visualization of an array."""
        if highlight is None:
            highlight = []
        if comparing is None:
            comparing = []

        # Create visual representation
        max_val = max(arr) if arr else 1
        height = min(max_val, 10)  # Limit height for display

        result = []

        # Create bars
        for level in range(height, 0, -1):
            line = ""
            for i, val in enumerate(arr):
                if val >= level:
                    if i in comparing:
                        line += "▓▓"  # Comparing elements
                    elif i in highlight:
                        line += "██"  # Highlighted elements
                    elif i >= len(arr) - sorted_portion and sorted_portion > 0:
                        line += "░░"  # Sorted portion
                    else:
                        line += "██"  # Normal elements
                else:
                    line += "  "
                line += " "
            result.append(line)

        # Add array values at bottom
        values_line = ""
        for i, val in enumerate(arr):
            if i in comparing:
                values_line += f"({val:2})"
            else:
                values_line += f" {val:2} "
        result.append(values_line)

        # Add indices
        indices_line = ""
        for i in range(len(arr)):
            indices_line += f" {i:2} "
        result.append(indices_line)

        return "\n".join(result)

    def bubble_sort_animation(self, arr: List[int]):
        """Animate bubble sort algorithm."""
        arr = arr.copy()
        frames = []
        n = len(arr)

        # Initial state
        frames.append((
            self.visualize_array(arr) + "\n\nInitial array",
            "Bubble Sort - Initial State"
        ))

        for i in range(n):
            for j in range(0, n - i - 1):
                # Show comparison
                comparison_text = f"Comparing {arr[j]} and {arr[j+1]}"
                frames.append((
                    self.visualize_array(arr, comparing=[j, j+1]) + f"\n\n{comparison_text}",
                    f"Bubble Sort - Pass {i+1}"
                ))

                if arr[j] > arr[j + 1]:
                    # Show swap
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swap_text = f"Swapped! {arr[j+1]} and {arr[j]} swapped positions"
                    frames.append((
                        self.visualize_array(arr, highlight=[j, j+1], sorted_portion=i) +
                        f"\n\n{swap_text}",
                        f"Bubble Sort - Pass {i+1}"
                    ))

            # Show pass completion
            frames.append((
                self.visualize_array(arr, sorted_portion=i+1) +
                f"\n\nPass {i+1} complete. Element {arr[n-i-1]} is in final position.",
                f"Bubble Sort - Pass {i+1} Complete"
            ))

        # Final result
        frames.append((
            self.visualize_array(arr, sorted_portion=n) + "\n\nSorting complete!",
            "Bubble Sort - Final Result"
        ))

        self.engine.animate(frames, "Bubble Sort Animation")

    def selection_sort_animation(self, arr: List[int]):
        """Animate selection sort algorithm."""
        arr = arr.copy()
        frames = []
        n = len(arr)

        # Initial state
        frames.append((
            self.visualize_array(arr) + "\n\nInitial array",
            "Selection Sort - Initial State"
        ))

        for i in range(n):
            min_idx = i

            # Show current position
            frames.append((
                self.visualize_array(arr, highlight=[i]) +
                f"\n\nFinding minimum element from position {i} onwards",
                f"Selection Sort - Step {i+1}"
            ))

            for j in range(i + 1, n):
                # Show comparison
                comparison_text = f"Comparing {arr[min_idx]} (current min) with {arr[j]}"
                frames.append((
                    self.visualize_array(arr, highlight=[min_idx], comparing=[j]) +
                    f"\n\n{comparison_text}",
                    f"Selection Sort - Step {i+1}"
                ))

                if arr[j] < arr[min_idx]:
                    min_idx = j
                    frames.append((
                        self.visualize_array(arr, highlight=[min_idx]) +
                        f"\n\nNew minimum found: {arr[min_idx]} at position {min_idx}",
                        f"Selection Sort - Step {i+1}"
                    ))

            # Show swap if needed
            if min_idx != i:
                arr[i], arr[min_idx] = arr[min_idx], arr[i]
                frames.append((
                    self.visualize_array(arr, highlight=[i, min_idx]) +
                    f"\n\nSwapped {arr[min_idx]} and {arr[i]}",
                    f"Selection Sort - Step {i+1}"
                ))

            # Show step completion
            frames.append((
                self.visualize_array(arr, sorted_portion=-(n-i-1)) +
                f"\n\nPosition {i} now has its final value: {arr[i]}",
                f"Selection Sort - Step {i+1} Complete"
            ))

        # Final result
        frames.append((
            self.visualize_array(arr) + "\n\nSelection sort complete!",
            "Selection Sort - Final Result"
        ))

        self.engine.animate(frames, "Selection Sort Animation")

class SearchAnimations:
    """Animations for search algorithms."""

    def __init__(self, delay: float = 1.5):
        self.engine = AnimationEngine(delay)

    def visualize_search(self, arr: List[int], left: int, right: int,
                        mid: int = -1, target: int = None, found: bool = False) -> str:
        """Create ASCII visualization of binary search."""
        result = []

        # Create array visualization
        array_line = ""
        pointer_line = ""

        for i, val in enumerate(arr):
            if found and i == mid:
                array_line += f"[{val:3}]"  # Found target
            elif i == mid:
                array_line += f"({val:3})"  # Current middle
            elif left <= i <= right:
                array_line += f" {val:3} "  # In search range
            else:
                array_line += f" {val:3} "  # Outside range (grayed)

        result.append(array_line)

        # Create pointer line
        pointer_line = ""
        for i in range(len(arr)):
            if i == left:
                pointer_line += "  L  "
            elif i == right:
                pointer_line += "  R  "
            elif i == mid:
                pointer_line += "  M  "
            else:
                pointer_line += "     "

        result.append(pointer_line)

        # Add indices
        indices_line = ""
        for i in range(len(arr)):
            indices_line += f" {i:3} "
        result.append(indices_line)

        return "\n".join(result)

    def binary_search_animation(self, arr: List[int], target: int):
        """Animate binary search algorithm."""
        frames = []
        left, right = 0, len(arr) - 1
        step = 1

        # Initial state
        frames.append((
            self.visualize_search(arr, left, right, target=target) +
            f"\n\nSearching for {target} in sorted array\nInitial range: [{left}, {right}]",
            "Binary Search - Initial State"
        ))

        while left <= right:
            mid = (left + right) // 2

            # Show middle calculation
            frames.append((
                self.visualize_search(arr, left, right, mid, target) +
                f"\n\nStep {step}: Calculate middle\nleft = {left}, right = {right}\nmid = ({left} + {right}) // 2 = {mid}\nChecking arr[{mid}] = {arr[mid]}",
                f"Binary Search - Step {step}"
            ))

            if arr[mid] == target:
                # Found target
                frames.append((
                    self.visualize_search(arr, left, right, mid, target, found=True) +
                    f"\n\n🎉 FOUND! arr[{mid}] = {arr[mid]} = {target}\nTarget found at index {mid}",
                    "Binary Search - Target Found!"
                ))
                break
            elif arr[mid] < target:
                # Search right half
                frames.append((
                    self.visualize_search(arr, left, right, mid, target) +
                    f"\n\narr[{mid}] = {arr[mid]} < {target}\nTarget must be in right half\nNew range: [{mid + 1}, {right}]",
                    f"Binary Search - Step {step}"
                ))
                left = mid + 1
            else:
                # Search left half
                frames.append((
                    self.visualize_search(arr, left, right, mid, target) +
                    f"\n\narr[{mid}] = {arr[mid]} > {target}\nTarget must be in left half\nNew range: [{left}, {mid - 1}]",
                    f"Binary Search - Step {step}"
                ))
                right = mid - 1

            step += 1

        else:
            # Target not found
            frames.append((
                f"Search range exhausted (left > right)\n{target} is not in the array",
                "Binary Search - Target Not Found"
            ))

        self.engine.animate(frames, "Binary Search Animation")

class TreeAnimations:
    """Animations for tree algorithms."""

    def __init__(self, delay: float = 2.0):
        self.engine = AnimationEngine(delay)

    def visualize_tree(self, tree_dict: Dict, root: str, visited: List[str] = None,
                      current: str = None, highlight: List[str] = None) -> str:
        """Create ASCII visualization of a tree."""
        if visited is None:
            visited = []
        if highlight is None:
            highlight = []

        def build_tree_lines(node, prefix="", is_last=True):
            if node not in tree_dict:
                return []

            lines = []
            # Node representation
            node_symbol = "●" if node in visited else "○"
            if node == current:
                node_symbol = "◉"
            elif node in highlight:
                node_symbol = "◎"

            lines.append(prefix + ("└── " if is_last else "├── ") + f"{node_symbol} {node}")

            children = tree_dict.get(node, [])
            for i, child in enumerate(children):
                child_prefix = prefix + ("    " if is_last else "│   ")
                is_last_child = (i == len(children) - 1)
                lines.extend(build_tree_lines(child, child_prefix, is_last_child))

            return lines

        return "\n".join(build_tree_lines(root))

    def dfs_animation(self, tree_dict: Dict, root: str):
        """Animate Depth-First Search on a tree."""
        frames = []
        visited = []
        stack = [root]

        # Initial state
        frames.append((
            self.visualize_tree(tree_dict, root) +
            f"\n\nDFS Traversal starting from {root}\nStack: {stack}\nVisited: {visited}",
            "DFS Tree Traversal - Initial State"
        ))

        step = 1
        while stack:
            current = stack.pop()

            # Show current node being processed
            frames.append((
                self.visualize_tree(tree_dict, root, visited, current) +
                f"\n\nStep {step}: Processing node {current}\nStack: {stack}\nVisited: {visited}",
                f"DFS Tree Traversal - Step {step}"
            ))

            if current not in visited:
                visited.append(current)

                # Show node being visited
                frames.append((
                    self.visualize_tree(tree_dict, root, visited, current) +
                    f"\n\nNode {current} visited and added to result\nStack: {stack}\nVisited: {visited}",
                    f"DFS Tree Traversal - Step {step}"
                ))

                # Add children to stack (in reverse order for left-to-right traversal)
                children = tree_dict.get(current, [])
                if children:
                    for child in reversed(children):
                        if child not in visited:
                            stack.append(child)

                    frames.append((
                        self.visualize_tree(tree_dict, root, visited, highlight=children) +
                        f"\n\nAdded children of {current} to stack: {children}\nStack: {stack}\nVisited: {visited}",
                        f"DFS Tree Traversal - Step {step}"
                    ))

            step += 1

        # Final result
        frames.append((
            self.visualize_tree(tree_dict, root, visited) +
            f"\n\nDFS Traversal complete!\nFinal order: {visited}",
            "DFS Tree Traversal - Complete"
        ))

        self.engine.animate(frames, "DFS Tree Traversal Animation")

    def bfs_animation(self, tree_dict: Dict, root: str):
        """Animate Breadth-First Search on a tree."""
        frames = []
        visited = []
        queue = [root]

        # Initial state
        frames.append((
            self.visualize_tree(tree_dict, root) +
            f"\n\nBFS Traversal starting from {root}\nQueue: {queue}\nVisited: {visited}",
            "BFS Tree Traversal - Initial State"
        ))

        step = 1
        while queue:
            current = queue.pop(0)

            # Show current node being processed
            frames.append((
                self.visualize_tree(tree_dict, root, visited, current) +
                f"\n\nStep {step}: Processing node {current}\nQueue: {queue}\nVisited: {visited}",
                f"BFS Tree Traversal - Step {step}"
            ))

            if current not in visited:
                visited.append(current)

                # Show node being visited
                frames.append((
                    self.visualize_tree(tree_dict, root, visited, current) +
                    f"\n\nNode {current} visited and added to result\nQueue: {queue}\nVisited: {visited}",
                    f"BFS Tree Traversal - Step {step}"
                ))

                # Add children to queue
                children = tree_dict.get(current, [])
                if children:
                    for child in children:
                        if child not in visited:
                            queue.append(child)

                    frames.append((
                        self.visualize_tree(tree_dict, root, visited, highlight=children) +
                        f"\n\nAdded children of {current} to queue: {children}\nQueue: {queue}\nVisited: {visited}",
                        f"BFS Tree Traversal - Step {step}"
                    ))

            step += 1

        # Final result
        frames.append((
            self.visualize_tree(tree_dict, root, visited) +
            f"\n\nBFS Traversal complete!\nFinal order: {visited}",
            "BFS Tree Traversal - Complete"
        ))

        self.engine.animate(frames, "BFS Tree Traversal Animation")

def demo_sorting_animations():
    """Demonstrate sorting algorithm animations."""
    sorter = SortingAnimations(delay=1.0)

    print("Choose a sorting algorithm to animate:")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    choice = input("Enter choice (1-2): ")

    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"Array to sort: {arr}")

    if choice == "1":
        sorter.bubble_sort_animation(arr)
    elif choice == "2":
        sorter.selection_sort_animation(arr)
    else:
        print("Invalid choice")

def demo_search_animations():
    """Demonstrate search algorithm animations."""
    searcher = SearchAnimations(delay=1.0)

    arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target = int(input(f"Array: {arr}\nEnter target to search for: "))

    searcher.binary_search_animation(arr, target)

def demo_tree_animations():
    """Demonstrate tree algorithm animations."""
    tree_animator = TreeAnimations(delay=1.5)

    # Sample tree structure
    tree = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F', 'G'],
        'D': [],
        'E': ['H'],
        'F': [],
        'G': [],
        'H': []
    }

    print("Choose a tree traversal to animate:")
    print("1. Depth-First Search (DFS)")
    print("2. Breadth-First Search (BFS)")
    choice = input("Enter choice (1-2): ")

    if choice == "1":
        tree_animator.dfs_animation(tree, 'A')
    elif choice == "2":
        tree_animator.bfs_animation(tree, 'A')
    else:
        print("Invalid choice")

def main():
    """Main animation demo program."""
    print("Algorithm Animation System")
    print("=" * 40)
    print("1. Sorting Algorithms")
    print("2. Search Algorithms")
    print("3. Tree Algorithms")
    print("4. Exit")

    choice = input("Select category (1-4): ")

    if choice == "1":
        demo_sorting_animations()
    elif choice == "2":
        demo_search_animations()
    elif choice == "3":
        demo_tree_animations()
    elif choice == "4":
        print("Goodbye!")
        sys.exit(0)
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()