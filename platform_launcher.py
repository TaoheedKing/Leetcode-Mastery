#!/usr/bin/env python3
"""
Complete LeetCode Data Structures Mastery System
Simplified launcher for the comprehensive learning platform
"""

import os
import sys
from datetime import datetime

class LeetCodeMasteryPlatform:
    """
    Main platform launcher for the LeetCode Mastery System
    """
    
    def __init__(self):
        self.start_time = datetime.now()
        self.project_root = os.path.dirname(os.path.abspath(__file__))
        
    def display_welcome(self):
        """Display welcome message and system overview"""
        print("=" * 80)
        print("🎯 COMPLETE LEETCODE DATA STRUCTURES MASTERY SYSTEM")
        print("=" * 80)
        print()
        print("🌟 Welcome to the most comprehensive LeetCode learning platform!")
        print()
        print("📚 SYSTEM COMPONENTS:")
        print("├── 01_foundations/           # Complete theoretical foundations")
        print("├── 02_practice_problems/     # Cross-referenced problem matrix")
        print("├── 03_learning_tracks/       # Progressive learning pathways")
        print("├── 04_visual_aids/          # Universal visual learning system")
        print("├── 05_interview_prep/       # Interview-specific preparation")
        print("├── 06_assessments/          # Competency milestones & tracking")
        print("└── 07_solutions/            # Multi-language solutions")
        print()
        
    def display_features(self):
        """Display key features of the system"""
        print("🎪 KEY FEATURES:")
        print("✅ Multi-dimensional problem organization")
        print("✅ Adaptive difficulty system (9 levels)")
        print("✅ Universal visual learning aids")
        print("✅ Company-specific interview prep")
        print("✅ Spaced repetition system")
        print("✅ Progress tracking & analytics")
        print("✅ Multi-language solutions")
        print("✅ Multiple solution approaches")
        print("✅ Advanced optimization techniques")
        print()
        
    def display_learning_tracks(self):
        """Display available learning tracks"""
        print("🚀 AVAILABLE LEARNING TRACKS:")
        print()
        print("1. 📈 Algorithm Pattern Recognition Track")
        print("   - Master 10 core algorithm patterns")
        print("   - Pattern recognition strategies")
        print("   - Advanced pattern combinations")
        print()
        print("2. 🎯 Interview Preparation Track")
        print("   - 8-week structured program")
        print("   - Company-specific preparation")
        print("   - Mock interview system")
        print()
        print("3. 🏆 Data Structures Mastery Track")
        print("   - Advanced mastery program")
        print("   - Expert-level problem solving")
        print("   - Research-level challenges")
        print()
        print("4. ⚡ Performance Optimization Track")
        print("   - 4-week optimization intensive")
        print("   - Advanced optimization techniques")
        print("   - Real-world performance tuning")
        print()
        
    def display_foundations(self):
        """Display foundation modules"""
        print("📚 FOUNDATION MODULES:")
        print()
        foundations = [
            "Arrays - Complete array manipulation guide",
            "Strings - String processing and algorithms", 
            "Linked Lists - Dynamic data structures",
            "Stacks - LIFO data structure mastery",
            "Queues - FIFO data structure mastery",
            "Trees - Hierarchical data structures",
            "Graphs - Network and relationship modeling",
            "Hash Tables - Fast lookup and storage",
            "Sets - Unique element collections",
            "Tuples - Immutable data structures",
            "Lists - Dynamic array implementations",
            "Dictionaries - Key-value pair storage"
        ]
        
        for i, foundation in enumerate(foundations, 1):
            print(f"{i:2d}. {foundation}")
        print()
        
    def display_problem_categories(self):
        """Display problem organization categories"""
        print("🎯 PROBLEM ORGANIZATION:")
        print()
        print("📊 By Data Structure:")
        print("   - Array, String, Linked List, Tree, Graph, Hash Table")
        print()
        print("🔄 By Algorithm Pattern:")
        print("   - Two Pointers, Sliding Window, Fast & Slow Pointers")
        print("   - Merge Intervals, Cyclic Sort, In-place Reversal")
        print("   - Tree BFS/DFS, Subsets, Modified Binary Search")
        print()
        print("🏢 By Company Style:")
        print("   - Google, Facebook/Meta, Amazon, Microsoft, Apple")
        print()
        print("📈 By Difficulty:")
        print("   - Easy-, Easy, Easy+, Medium-, Medium, Medium+")
        print("   - Hard-, Hard, Hard+")
        print()
        
    def display_interview_prep(self):
        """Display interview preparation features"""
        print("🎤 INTERVIEW PREPARATION:")
        print()
        print("📝 Communication Skills:")
        print("   - Problem understanding & clarification")
        print("   - Thought process communication")
        print("   - Code explanation techniques")
        print("   - Testing & validation strategies")
        print()
        print("🚨 Common Mistakes Prevention:")
        print("   - Top 10 most common mistakes")
        print("   - Mistake prevention strategies")
        print("   - Recovery techniques")
        print()
        print("🔄 Follow-up Questions:")
        print("   - Optimization follow-ups")
        print("   - Variation follow-ups")
        print("   - Scale follow-ups")
        print("   - Edge case follow-ups")
        print()
        
    def display_assessment_tools(self):
        """Display assessment and tracking tools"""
        print("📊 ASSESSMENT & TRACKING:")
        print()
        print("📈 Progress Tracking:")
        print("   - Daily, weekly, monthly progress logs")
        print("   - Quantitative and qualitative metrics")
        print("   - Visual progress representations")
        print()
        print("🔄 Spaced Repetition:")
        print("   - SM-2 algorithm implementation")
        print("   - Optimized review scheduling")
        print("   - Long-term retention tracking")
        print()
        print("🏆 Competency Milestones:")
        print("   - 5-level competency framework")
        print("   - Foundation → Application → Optimization")
        print("   - Integration → Mastery")
        print()
        
    def display_solutions(self):
        """Display solution features"""
        print("💻 SOLUTION FEATURES:")
        print()
        print("🌐 Multi-Language Support:")
        print("   - Python, Java, C++, JavaScript, Go, Rust")
        print("   - Language-specific considerations")
        print("   - Performance comparisons")
        print()
        print("🔄 Multiple Approaches:")
        print("   - Brute force → Optimized solutions")
        print("   - Different algorithmic strategies")
        print("   - Trade-off analysis")
        print()
        print("⚡ Optimization Techniques:")
        print("   - Time complexity optimization")
        print("   - Space complexity optimization")
        print("   - Cache optimization")
        print("   - Real-world performance tuning")
        print()
        
    def display_usage_instructions(self):
        """Display usage instructions"""
        print("🚀 GETTING STARTED:")
        print()
        print("1. 📚 Start with Foundation Modules (01_foundations/)")
        print("   - Complete modules 1-12 for solid foundation")
        print()
        print("2. 🎯 Choose Your Learning Track (03_learning_tracks/)")
        print("   - Algorithm Pattern Recognition")
        print("   - Interview Preparation")
        print("   - Data Structures Mastery")
        print("   - Performance Optimization")
        print()
        print("3. 📊 Practice with Problem Sets (02_practice_problems/)")
        print("   - Use cross-referenced problem matrix")
        print("   - Follow adaptive difficulty system")
        print()
        print("4. 🎨 Use Visual Learning Aids (04_visual_aids/)")
        print("   - Step-by-step visual explanations")
        print("   - Algorithm animations")
        print("   - Complexity analysis charts")
        print()
        print("5. 🎤 Prepare for Interviews (05_interview_prep/)")
        print("   - Company-specific preparation")
        print("   - Communication skill development")
        print("   - Mock interview practice")
        print()
        print("6. 📈 Track Your Progress (06_assessments/)")
        print("   - Monitor competency milestones")
        print("   - Use spaced repetition system")
        print("   - Analyze performance trends")
        print()
        
    def display_file_structure(self):
        """Display the complete file structure"""
        print("📁 COMPLETE PROJECT STRUCTURE:")
        print()
        
        def print_tree(directory, prefix="", max_depth=3, current_depth=0):
            if current_depth >= max_depth:
                return
                
            try:
                items = sorted(os.listdir(directory))
                files = [item for item in items if os.path.isfile(os.path.join(directory, item))]
                dirs = [item for item in items if os.path.isdir(os.path.join(directory, item))]
                
                # Print directories first
                for i, dir_name in enumerate(dirs):
                    is_last_dir = i == len(dirs) - 1 and len(files) == 0
                    current_prefix = "└── " if is_last_dir else "├── "
                    print(f"{prefix}{current_prefix}{dir_name}/")
                    
                    next_prefix = prefix + ("    " if is_last_dir else "│   ")
                    print_tree(os.path.join(directory, dir_name), next_prefix, max_depth, current_depth + 1)
                
                # Print files
                for i, file_name in enumerate(files):
                    is_last_file = i == len(files) - 1
                    current_prefix = "└── " if is_last_file else "├── "
                    print(f"{prefix}{current_prefix}{file_name}")
                    
            except PermissionError:
                pass
        
        print_tree(self.project_root)
        print()
        
    def run_interactive_mode(self):
        """Run interactive mode for user exploration"""
        print("🎮 INTERACTIVE MODE:")
        print()
        print("Available commands:")
        print("  'foundations' - Explore foundation modules")
        print("  'tracks' - View learning tracks")
        print("  'problems' - Browse problem categories")
        print("  'interview' - Access interview preparation")
        print("  'assessments' - View assessment tools")
        print("  'solutions' - Explore solution features")
        print("  'structure' - View complete file structure")
        print("  'help' - Show this help message")
        print("  'quit' - Exit the platform")
        print()
        
        while True:
            try:
                command = input("🎯 Enter command (or 'help'): ").strip().lower()
                
                if command == 'quit' or command == 'exit':
                    print("👋 Thank you for using the LeetCode Mastery System!")
                    break
                elif command == 'foundations':
                    self.display_foundations()
                elif command == 'tracks':
                    self.display_learning_tracks()
                elif command == 'problems':
                    self.display_problem_categories()
                elif command == 'interview':
                    self.display_interview_prep()
                elif command == 'assessments':
                    self.display_assessment_tools()
                elif command == 'solutions':
                    self.display_solutions()
                elif command == 'structure':
                    self.display_file_structure()
                elif command == 'help':
                    self.run_interactive_mode()
                else:
                    print("❌ Unknown command. Type 'help' for available commands.")
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break
                
    def start(self):
        """Start the platform"""
        self.display_welcome()
        self.display_features()
        
        print("🎯 SYSTEM STATUS: ✅ FULLY OPERATIONAL")
        print(f"⏰ Started at: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        # Ask user if they want interactive mode
        try:
            response = input("🎮 Would you like to enter interactive mode? (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                self.run_interactive_mode()
            else:
                print("📚 You can explore the system by navigating the directories:")
                print(f"   {self.project_root}")
                print()
                print("🎯 Key files to start with:")
                print("   - README.md - System overview")
                print("   - SYSTEM_OVERVIEW.md - Complete system documentation")
                print("   - 01_foundations/ - Start your learning journey here")
                print()
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
        except EOFError:
            print("\n👋 Goodbye!")

if __name__ == "__main__":
    platform = LeetCodeMasteryPlatform()
    platform.start()
