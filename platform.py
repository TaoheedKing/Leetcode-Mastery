#!/usr/bin/env python3
"""
Data Structures & LeetCode Mastery Platform
Interactive learning platform with comprehensive course management

Usage:
    python platform.py                    # Start interactive platform
    python platform.py --course          # Course content browser
    python platform.py --practice        # Practice problem system
    python platform.py --assess          # Assessment framework
    python platform.py --interview       # Mock interview system
    python platform.py --track           # Learning track management
"""

import os
import sys
import json
import time
import random
import argparse
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from pathlib import Path

# Add the project root to Python path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

@dataclass
class UserProgress:
    """Track user progress across the platform"""
    user_id: str
    skill_levels: Dict[str, str]  # {'arrays': 'intermediate', ...}
    completed_problems: List[str]
    assessment_scores: Dict[str, float]
    learning_track: Optional[str]
    current_module: str
    time_spent: Dict[str, int]  # minutes spent per topic
    badges_earned: List[str]
    last_active: str
    streak_days: int

    def save_to_file(self, filepath: str):
        """Save progress to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(asdict(self), f, indent=2)

    @classmethod
    def load_from_file(cls, filepath: str):
        """Load progress from JSON file"""
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                return cls(**data)
        except FileNotFoundError:
            # Create default progress for new user
            return cls(
                user_id="user_1",
                skill_levels={},
                completed_problems=[],
                assessment_scores={},
                learning_track=None,
                current_module="big_o_analysis",
                time_spent={},
                badges_earned=[],
                last_active=datetime.now().isoformat(),
                streak_days=0
            )

class PlatformCore:
    """Core platform functionality"""

    def __init__(self):
        self.project_root = PROJECT_ROOT
        self.user_data_dir = self.project_root / "user_data"
        self.user_data_dir.mkdir(exist_ok=True)

        self.progress_file = self.user_data_dir / "progress.json"
        self.user_progress = UserProgress.load_from_file(str(self.progress_file))

        self.modules = {
            "big_o_analysis": "Big O Notation & Complexity Analysis",
            "arrays_lists": "Arrays and Lists",
            "dictionaries": "Dictionaries and Hash Tables",
            "sets": "Sets and Set Operations",
            "strings": "String Processing",
            "tuples": "Tuples and Immutable Sequences",
            "linked_lists": "Linked Lists",
            "stacks_queues": "Stacks and Queues",
            "trees": "Trees and Tree Algorithms",
            "graphs": "Graph Algorithms",
            "advanced_structures": "Advanced Data Structures",
            "dynamic_programming": "Dynamic Programming"
        }

        self.learning_tracks = {
            "mastery": "Data Structure Mastery Track (8 weeks)",
            "interview_prep": "Interview Preparation Track (6 weeks)",
            "algorithm_pattern": "Algorithm Pattern Recognition (4 weeks)",
            "performance_optimization": "Performance Optimization (6 weeks)"
        }

    def display_header(self, title: str):
        """Display formatted header"""
        print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.END}")
        print(f"{Colors.HEADER}{Colors.BOLD}{title.center(60)}{Colors.END}")
        print(f"{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.END}\n")

    def display_progress_summary(self):
        """Display user progress summary"""
        progress = self.user_progress

        print(f"{Colors.CYAN}📊 Your Progress Summary{Colors.END}")
        print(f"Current Module: {Colors.GREEN}{self.modules.get(progress.current_module, 'Unknown')}{Colors.END}")

        if progress.learning_track:
            track_name = self.learning_tracks.get(progress.learning_track, progress.learning_track)
            print(f"Learning Track: {Colors.BLUE}{track_name}{Colors.END}")

        print(f"Problems Completed: {Colors.YELLOW}{len(progress.completed_problems)}{Colors.END}")
        print(f"Streak: {Colors.GREEN}{progress.streak_days} days{Colors.END}")

        if progress.badges_earned:
            print(f"Badges: {Colors.YELLOW}{', '.join(progress.badges_earned)}{Colors.END}")

    def save_progress(self):
        """Save current progress"""
        self.user_progress.last_active = datetime.now().isoformat()
        self.user_progress.save_to_file(str(self.progress_file))

class CourseManager:
    """Manage course content and navigation"""

    def __init__(self, platform_core: PlatformCore):
        self.core = platform_core

    def show_course_menu(self):
        """Display course navigation menu"""
        self.core.display_header("📚 Course Content Browser")

        print(f"{Colors.CYAN}Available Modules:{Colors.END}")
        for i, (module_id, module_name) in enumerate(self.core.modules.items(), 1):
            status = "✅" if module_id in self.core.user_progress.skill_levels else "📖"
            current = "👉 " if module_id == self.core.user_progress.current_module else "   "
            print(f"{current}{i:2}. {status} {module_name}")

        print(f"\n{Colors.YELLOW}Commands:{Colors.END}")
        print("• Enter module number to view content")
        print("• 'progress' - View detailed progress")
        print("• 'search <topic>' - Search course content")
        print("• 'back' - Return to main menu")

        while True:
            choice = input(f"\n{Colors.BLUE}Course> {Colors.END}").strip().lower()

            if choice == 'back':
                break
            elif choice == 'progress':
                self.show_detailed_progress()
            elif choice.startswith('search '):
                topic = choice[7:]
                self.search_content(topic)
            else:
                try:
                    module_num = int(choice)
                    if 1 <= module_num <= len(self.core.modules):
                        module_id = list(self.core.modules.keys())[module_num - 1]
                        self.view_module(module_id)
                    else:
                        print(f"{Colors.RED}Invalid module number{Colors.END}")
                except ValueError:
                    print(f"{Colors.RED}Invalid input. Enter a number or command.{Colors.END}")

    def view_module(self, module_id: str):
        """View specific module content"""
        module_name = self.core.modules[module_id]
        print(f"\n{Colors.HEADER}📖 {module_name}{Colors.END}")

        # Check if module content exists
        module_path = self.core.project_root / "01_foundations" / module_id
        if module_path.exists():
            print(f"{Colors.GREEN}✅ Module content available{Colors.END}")

            # List module files
            content_files = list(module_path.glob("*.md"))
            if content_files:
                print(f"\n{Colors.CYAN}Content Files:{Colors.END}")
                for i, file_path in enumerate(content_files, 1):
                    print(f"  {i}. {file_path.name}")

                file_choice = input(f"\n{Colors.BLUE}Enter file number to view (or press Enter to continue): {Colors.END}")
                if file_choice.isdigit():
                    file_num = int(file_choice) - 1
                    if 0 <= file_num < len(content_files):
                        self.display_file_content(content_files[file_num])
        else:
            print(f"{Colors.YELLOW}📝 Module content coming soon...{Colors.END}")

        # Update current module
        self.core.user_progress.current_module = module_id
        self.core.save_progress()

    def display_file_content(self, file_path: Path):
        """Display content of a file with pagination"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            lines = content.split('\n')
            lines_per_page = 30
            current_line = 0

            while current_line < len(lines):
                # Clear screen and show content
                os.system('clear' if os.name == 'posix' else 'cls')

                print(f"{Colors.HEADER}📄 {file_path.name}{Colors.END}")
                print(f"{Colors.CYAN}Lines {current_line + 1}-{min(current_line + lines_per_page, len(lines))} of {len(lines)}{Colors.END}\n")

                # Display current page
                for i in range(current_line, min(current_line + lines_per_page, len(lines))):
                    print(lines[i])

                # Navigation prompt
                if current_line + lines_per_page >= len(lines):
                    input(f"\n{Colors.BLUE}End of file. Press Enter to continue...{Colors.END}")
                    break
                else:
                    choice = input(f"\n{Colors.BLUE}[N]ext page, [P]revious page, [Q]uit: {Colors.END}").lower()
                    if choice == 'n' or choice == '':
                        current_line += lines_per_page
                    elif choice == 'p':
                        current_line = max(0, current_line - lines_per_page)
                    elif choice == 'q':
                        break

        except Exception as e:
            print(f"{Colors.RED}Error reading file: {e}{Colors.END}")

    def search_content(self, topic: str):
        """Search for topic across all course content"""
        print(f"\n{Colors.CYAN}🔍 Searching for '{topic}'...{Colors.END}")

        results = []
        search_dirs = [
            self.core.project_root / "01_foundations",
            self.core.project_root / "02_practice_problems",
            self.core.project_root / "04_visual_aids"
        ]

        for search_dir in search_dirs:
            if search_dir.exists():
                for md_file in search_dir.rglob("*.md"):
                    try:
                        with open(md_file, 'r', encoding='utf-8') as f:
                            content = f.read().lower()
                            if topic.lower() in content:
                                results.append(md_file)
                    except Exception:
                        continue

        if results:
            print(f"{Colors.GREEN}Found {len(results)} files containing '{topic}':{Colors.END}")
            for i, file_path in enumerate(results[:10], 1):  # Show first 10 results
                rel_path = file_path.relative_to(self.core.project_root)
                print(f"  {i}. {rel_path}")

            if len(results) > 10:
                print(f"  ... and {len(results) - 10} more")
        else:
            print(f"{Colors.YELLOW}No results found for '{topic}'{Colors.END}")

    def show_detailed_progress(self):
        """Show detailed progress information"""
        progress = self.core.user_progress

        print(f"\n{Colors.HEADER}📊 Detailed Progress Report{Colors.END}")

        # Skill levels
        print(f"\n{Colors.CYAN}Skill Levels:{Colors.END}")
        for module_id, module_name in self.core.modules.items():
            level = progress.skill_levels.get(module_id, "Not Started")
            level_color = {
                "Not Started": Colors.RED,
                "Beginner": Colors.YELLOW,
                "Intermediate": Colors.BLUE,
                "Advanced": Colors.GREEN,
                "Expert": Colors.GREEN + Colors.BOLD
            }.get(level, Colors.END)

            print(f"  {module_name}: {level_color}{level}{Colors.END}")

        # Time spent
        if progress.time_spent:
            print(f"\n{Colors.CYAN}Time Spent:{Colors.END}")
            total_time = sum(progress.time_spent.values())
            for topic, minutes in progress.time_spent.items():
                hours = minutes // 60
                mins = minutes % 60
                print(f"  {topic}: {hours}h {mins}m")

            total_hours = total_time // 60
            total_mins = total_time % 60
            print(f"  {Colors.BOLD}Total: {total_hours}h {total_mins}m{Colors.END}")

class PracticeManager:
    """Manage practice problems and solutions"""

    def __init__(self, platform_core: PlatformCore):
        self.core = platform_core
        self.problems_db = self.load_problems_database()

    def load_problems_database(self) -> Dict:
        """Load problems from the practice problems directory"""
        problems = {
            "arrays": [],
            "hash_tables": [],
            "strings": [],
            "trees": [],
            "graphs": [],
            "dynamic_programming": []
        }

        # This would normally load from the actual problem files
        # For now, we'll use sample data
        sample_problems = [
            {
                "id": "P001",
                "title": "Two Sum",
                "difficulty": "Easy",
                "category": "arrays",
                "description": "Find two numbers that add up to target",
                "leetcode_url": "https://leetcode.com/problems/two-sum/",
                "companies": ["Google", "Amazon", "Facebook"],
                "patterns": ["Hash Table", "Array"]
            },
            {
                "id": "P002",
                "title": "Valid Parentheses",
                "difficulty": "Easy",
                "category": "strings",
                "description": "Determine if parentheses are valid",
                "leetcode_url": "https://leetcode.com/problems/valid-parentheses/",
                "companies": ["Google", "Amazon"],
                "patterns": ["Stack", "String"]
            }
            # Add more sample problems as needed
        ]

        # Organize problems by category
        for problem in sample_problems:
            category = problem["category"]
            if category in problems:
                problems[category].append(problem)

        return problems

    def show_practice_menu(self):
        """Display practice problems menu"""
        self.core.display_header("💻 Practice Problems")

        print(f"{Colors.CYAN}Problem Categories:{Colors.END}")
        total_problems = sum(len(probs) for probs in self.problems_db.values())

        for i, (category, problems) in enumerate(self.problems_db.items(), 1):
            completed = len([p for p in problems if p["id"] in self.core.user_progress.completed_problems])
            status = f"({completed}/{len(problems)} completed)"
            print(f"  {i}. {category.title()}: {len(problems)} problems {Colors.GREEN}{status}{Colors.END}")

        print(f"\n{Colors.YELLOW}Total Problems: {total_problems}{Colors.END}")

        print(f"\n{Colors.YELLOW}Commands:{Colors.END}")
        print("• Enter category number to browse problems")
        print("• 'random' - Get random problem")
        print("• 'daily' - Today's recommended problem")
        print("• 'progress' - View problem-solving progress")
        print("• 'back' - Return to main menu")

        while True:
            choice = input(f"\n{Colors.BLUE}Practice> {Colors.END}").strip().lower()

            if choice == 'back':
                break
            elif choice == 'random':
                self.show_random_problem()
            elif choice == 'daily':
                self.show_daily_problem()
            elif choice == 'progress':
                self.show_practice_progress()
            else:
                try:
                    category_num = int(choice)
                    categories = list(self.problems_db.keys())
                    if 1 <= category_num <= len(categories):
                        category = categories[category_num - 1]
                        self.browse_category(category)
                    else:
                        print(f"{Colors.RED}Invalid category number{Colors.END}")
                except ValueError:
                    print(f"{Colors.RED}Invalid input. Enter a number or command.{Colors.END}")

    def browse_category(self, category: str):
        """Browse problems in a specific category"""
        problems = self.problems_db[category]

        print(f"\n{Colors.HEADER}📝 {category.title()} Problems{Colors.END}")

        if not problems:
            print(f"{Colors.YELLOW}No problems available in this category yet.{Colors.END}")
            return

        for i, problem in enumerate(problems, 1):
            status = "✅" if problem["id"] in self.core.user_progress.completed_problems else "📝"
            difficulty_color = {
                "Easy": Colors.GREEN,
                "Medium": Colors.YELLOW,
                "Hard": Colors.RED
            }.get(problem["difficulty"], Colors.END)

            print(f"  {i}. {status} {problem['title']} "
                  f"{difficulty_color}[{problem['difficulty']}]{Colors.END}")

        choice = input(f"\n{Colors.BLUE}Enter problem number to view (or press Enter to go back): {Colors.END}")
        if choice.isdigit():
            problem_num = int(choice) - 1
            if 0 <= problem_num < len(problems):
                self.view_problem(problems[problem_num])

    def view_problem(self, problem: Dict):
        """View detailed problem information"""
        print(f"\n{Colors.HEADER}🎯 {problem['title']}{Colors.END}")

        difficulty_color = {
            "Easy": Colors.GREEN,
            "Medium": Colors.YELLOW,
            "Hard": Colors.RED
        }.get(problem["difficulty"], Colors.END)

        print(f"Difficulty: {difficulty_color}{problem['difficulty']}{Colors.END}")
        print(f"Description: {problem['description']}")
        print(f"Companies: {', '.join(problem['companies'])}")
        print(f"Patterns: {', '.join(problem['patterns'])}")
        print(f"LeetCode: {problem['leetcode_url']}")

        is_completed = problem["id"] in self.core.user_progress.completed_problems
        status = f"{Colors.GREEN}✅ Completed{Colors.END}" if is_completed else f"{Colors.YELLOW}📝 Not completed{Colors.END}"
        print(f"Status: {status}")

        print(f"\n{Colors.YELLOW}Actions:{Colors.END}")
        print("• 'solve' - Start solving this problem")
        print("• 'solution' - View solution approaches")
        print("• 'hints' - Get hints for this problem")
        print("• 'mark' - Mark as completed")
        print("• 'back' - Return to problem list")

        while True:
            action = input(f"\n{Colors.BLUE}Action> {Colors.END}").strip().lower()

            if action == 'back':
                break
            elif action == 'solve':
                self.start_problem_solving(problem)
            elif action == 'solution':
                self.show_solution(problem)
            elif action == 'hints':
                self.show_hints(problem)
            elif action == 'mark':
                self.mark_completed(problem)
            else:
                print(f"{Colors.RED}Invalid action{Colors.END}")

    def show_random_problem(self):
        """Show a random problem based on user's level"""
        all_problems = []
        for problems in self.problems_db.values():
            all_problems.extend(problems)

        if not all_problems:
            print(f"{Colors.YELLOW}No problems available yet.{Colors.END}")
            return

        # Filter problems based on user's progress
        uncompleted = [p for p in all_problems if p["id"] not in self.core.user_progress.completed_problems]

        if uncompleted:
            problem = random.choice(uncompleted)
        else:
            problem = random.choice(all_problems)

        print(f"\n{Colors.CYAN}🎲 Random Problem:{Colors.END}")
        self.view_problem(problem)

    def show_daily_problem(self):
        """Show today's recommended problem"""
        # Use date as seed for consistent daily problem
        today = datetime.now().strftime("%Y-%m-%d")
        random.seed(today)

        all_problems = []
        for problems in self.problems_db.values():
            all_problems.extend(problems)

        if all_problems:
            daily_problem = random.choice(all_problems)
            print(f"\n{Colors.CYAN}📅 Today's Problem ({today}):{Colors.END}")
            self.view_problem(daily_problem)
        else:
            print(f"{Colors.YELLOW}No problems available yet.{Colors.END}")

    def start_problem_solving(self, problem: Dict):
        """Start solving a problem with timer"""
        print(f"\n{Colors.HEADER}⏱️  Solving: {problem['title']}{Colors.END}")
        print(f"{Colors.CYAN}Timer started! Good luck!{Colors.END}")

        start_time = time.time()
        input(f"\n{Colors.BLUE}Press Enter when you're done (or Ctrl+C to cancel)...{Colors.END}")

        elapsed_time = time.time() - start_time
        minutes = int(elapsed_time // 60)
        seconds = int(elapsed_time % 60)

        print(f"\n{Colors.GREEN}⏰ Time taken: {minutes}m {seconds}s{Colors.END}")

        # Ask if they want to mark as completed
        mark = input(f"{Colors.BLUE}Mark as completed? (y/n): {Colors.END}").lower()
        if mark == 'y':
            self.mark_completed(problem)

    def show_solution(self, problem: Dict):
        """Show solution approaches for a problem"""
        print(f"\n{Colors.HEADER}💡 Solution for: {problem['title']}{Colors.END}")
        print(f"{Colors.YELLOW}Coming soon: Multiple solution approaches with complexity analysis{Colors.END}")

    def show_hints(self, problem: Dict):
        """Show hints for a problem"""
        print(f"\n{Colors.HEADER}💭 Hints for: {problem['title']}{Colors.END}")
        print(f"{Colors.YELLOW}Coming soon: Progressive hints system{Colors.END}")

    def mark_completed(self, problem: Dict):
        """Mark a problem as completed"""
        if problem["id"] not in self.core.user_progress.completed_problems:
            self.core.user_progress.completed_problems.append(problem["id"])
            self.core.save_progress()
            print(f"{Colors.GREEN}✅ Marked '{problem['title']}' as completed!{Colors.END}")
        else:
            print(f"{Colors.YELLOW}Problem already marked as completed{Colors.END}")

    def show_practice_progress(self):
        """Show practice progress statistics"""
        total_problems = sum(len(probs) for probs in self.problems_db.values())
        completed_count = len(self.core.user_progress.completed_problems)

        print(f"\n{Colors.HEADER}📊 Practice Progress{Colors.END}")
        print(f"Problems Completed: {Colors.GREEN}{completed_count}/{total_problems}{Colors.END}")

        if total_problems > 0:
            percentage = (completed_count / total_problems) * 100
            print(f"Completion Rate: {Colors.CYAN}{percentage:.1f}%{Colors.END}")

        # Progress by category
        print(f"\n{Colors.CYAN}Progress by Category:{Colors.END}")
        for category, problems in self.problems_db.items():
            completed = len([p for p in problems if p["id"] in self.core.user_progress.completed_problems])
            if len(problems) > 0:
                cat_percentage = (completed / len(problems)) * 100
                print(f"  {category.title()}: {completed}/{len(problems)} ({cat_percentage:.1f}%)")

class MainPlatform:
    """Main platform interface"""

    def __init__(self):
        self.core = PlatformCore()
        self.course_manager = CourseManager(self.core)
        self.practice_manager = PracticeManager(self.core)

    def show_welcome(self):
        """Display welcome message and platform overview"""
        self.core.display_header("🚀 Data Structures & LeetCode Mastery Platform")

        print(f"{Colors.CYAN}Welcome to your comprehensive learning platform!{Colors.END}")
        print(f"This platform provides everything you need to master data structures")
        print(f"and excel at technical interviews.\n")

        self.core.display_progress_summary()

    def show_main_menu(self):
        """Display main menu options"""
        print(f"\n{Colors.CYAN}🎯 What would you like to do today?{Colors.END}")
        print(f"  1. 📚 Browse Course Content")
        print(f"  2. 💻 Practice Problems")
        print(f"  3. 📊 Take Assessment")
        print(f"  4. 🎭 Mock Interview")
        print(f"  5. 🛤️  Learning Tracks")
        print(f"  6. ⚙️  Settings & Progress")
        print(f"  7. ❓ Help & Documentation")
        print(f"  8. 🚪 Exit")

    def run(self):
        """Main platform loop"""
        self.show_welcome()

        while True:
            self.show_main_menu()

            choice = input(f"\n{Colors.BLUE}Enter your choice (1-8): {Colors.END}").strip()

            if choice == '1':
                self.course_manager.show_course_menu()
            elif choice == '2':
                self.practice_manager.show_practice_menu()
            elif choice == '3':
                self.show_assessment_menu()
            elif choice == '4':
                self.show_interview_menu()
            elif choice == '5':
                self.show_learning_tracks_menu()
            elif choice == '6':
                self.show_settings_menu()
            elif choice == '7':
                self.show_help()
            elif choice == '8':
                print(f"\n{Colors.GREEN}Thanks for using the platform! Keep learning! 🚀{Colors.END}")
                self.core.save_progress()
                break
            else:
                print(f"{Colors.RED}Invalid choice. Please enter a number between 1-8.{Colors.END}")

    def show_assessment_menu(self):
        """Show assessment options"""
        self.core.display_header("📊 Assessment Center")
        print(f"{Colors.YELLOW}Assessment features coming soon!{Colors.END}")
        print("• Skill level assessments")
        print("• Progress tracking")
        print("• Personalized recommendations")

    def show_interview_menu(self):
        """Show mock interview options"""
        self.core.display_header("🎭 Mock Interview Center")
        print(f"{Colors.YELLOW}Mock interview features coming soon!{Colors.END}")
        print("• FAANG-style coding interviews")
        print("• System design interviews")
        print("• Behavioral questions")

    def show_learning_tracks_menu(self):
        """Show learning track options"""
        self.core.display_header("🛤️ Learning Tracks")

        current_track = self.core.user_progress.learning_track

        print(f"{Colors.CYAN}Available Learning Tracks:{Colors.END}")
        for i, (track_id, track_name) in enumerate(self.core.learning_tracks.items(), 1):
            current_marker = "👉 " if track_id == current_track else "   "
            print(f"{current_marker}{i}. {track_name}")

        if current_track:
            print(f"\n{Colors.GREEN}Current Track: {self.core.learning_tracks[current_track]}{Colors.END}")
        else:
            print(f"\n{Colors.YELLOW}No learning track selected{Colors.END}")

    def show_settings_menu(self):
        """Show settings and progress options"""
        self.core.display_header("⚙️ Settings & Progress")

        progress = self.core.user_progress

        print(f"{Colors.CYAN}User Information:{Colors.END}")
        print(f"  User ID: {progress.user_id}")
        print(f"  Current Module: {self.core.modules.get(progress.current_module, 'Unknown')}")
        print(f"  Last Active: {progress.last_active}")
        print(f"  Streak: {progress.streak_days} days")

        print(f"\n{Colors.CYAN}Statistics:{Colors.END}")
        print(f"  Completed Problems: {len(progress.completed_problems)}")
        print(f"  Badges Earned: {len(progress.badges_earned)}")

        if progress.time_spent:
            total_time = sum(progress.time_spent.values())
            hours = total_time // 60
            minutes = total_time % 60
            print(f"  Total Study Time: {hours}h {minutes}m")

    def show_help(self):
        """Show help and documentation"""
        self.core.display_header("❓ Help & Documentation")

        print(f"{Colors.CYAN}Platform Features:{Colors.END}")
        print("• 📚 Course Content: Complete modules on data structures")
        print("• 💻 Practice Problems: 200+ LeetCode-style problems")
        print("• 📊 Assessments: Track your progress and skill level")
        print("• 🎭 Mock Interviews: Simulate real technical interviews")
        print("• 🛤️ Learning Tracks: Structured learning paths")

        print(f"\n{Colors.CYAN}Navigation Tips:{Colors.END}")
        print("• Use numbers to select menu options")
        print("• Type 'back' to return to previous menu")
        print("• Type 'help' in any section for specific help")
        print("• Your progress is automatically saved")

        print(f"\n{Colors.CYAN}Getting Started:{Colors.END}")
        print("1. Choose a learning track that matches your goals")
        print("2. Start with foundational modules")
        print("3. Practice problems regularly")
        print("4. Take assessments to track progress")
        print("5. Use mock interviews to prepare for real interviews")

def create_sample_content():
    """Create sample content for empty directories"""
    platform = PlatformCore()

    # Create foundational content for empty directories
    foundations_dir = platform.project_root / "01_foundations"

    # Create content for each foundation module
    foundation_modules = {
        "arrays": "Arrays and Dynamic Arrays",
        "lists": "Lists and List Operations",
        "dictionaries": "Dictionaries and Hash Tables",
        "sets": "Sets and Set Operations",
        "strings": "String Processing and Algorithms",
        "tuples": "Tuples and Immutable Sequences"
    }

    for module_dir, module_title in foundation_modules.items():
        module_path = foundations_dir / module_dir
        module_path.mkdir(exist_ok=True)

        # Create a basic content file
        content_file = module_path / f"{module_dir}_overview.md"
        if not content_file.exists():
            content = f"""# {module_title}

## Overview
This module covers the fundamentals of {module_title.lower()}.

## Learning Objectives
- Understand the core concepts
- Master the operations and methods
- Recognize patterns and use cases
- Analyze time and space complexity

## Content Coming Soon
This section will be filled with comprehensive content including:
- Detailed explanations
- Code examples
- Practice problems
- Visual diagrams
- Real-world applications

## Quick Reference
Basic operations and their complexities will be documented here.
"""
            with open(content_file, 'w') as f:
                f.write(content)

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Data Structures & LeetCode Mastery Platform")
    parser.add_argument('--course', action='store_true', help="Course content browser")
    parser.add_argument('--practice', action='store_true', help="Practice problem system")
    parser.add_argument('--assess', action='store_true', help="Assessment framework")
    parser.add_argument('--interview', action='store_true', help="Mock interview system")
    parser.add_argument('--track', action='store_true', help="Learning track management")
    parser.add_argument('--setup', action='store_true', help="Setup sample content")

    args = parser.parse_args()

    if args.setup:
        print("Setting up sample content...")
        create_sample_content()
        print("Sample content created!")
        return

    platform = MainPlatform()

    if args.course:
        platform.course_manager.show_course_menu()
    elif args.practice:
        platform.practice_manager.show_practice_menu()
    elif args.assess:
        platform.show_assessment_menu()
    elif args.interview:
        platform.show_interview_menu()
    elif args.track:
        platform.show_learning_tracks_menu()
    else:
        platform.run()

if __name__ == "__main__":
    main()