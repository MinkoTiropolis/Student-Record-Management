"""
main.py
The main point for the student record management system.
The file:
- Creates the in-memory collection of students and the set of used IDs.
- Calls the UI menu for the student record management system
"""

from typing import List, Set
from models import Student
from ui import run_menu


def main():
    """ Initialize data structures and start the menu """
    # Main in-memory data store for the application
    students: List[Student] = []

    # Set of all used IDs to help ensure uniqueness
    existing_ids: Set[str] = set()

    print("-" * 60)
    print("Welcome to the Student Record Management System")
    print("-" * 60)

    # Hand control over to the console menu
    run_menu(students, existing_ids)

    # When the menu returns, the program is about to exit
    print("\nExiting Student Record Management System.")
    print(f"Final number of students in memory: {len(students)}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Goodbye!")
