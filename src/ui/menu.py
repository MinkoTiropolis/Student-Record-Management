"""
menu.py
The file implements the console menu (the UI) for the student record management system.
It does the following operations:
- Load student records from a CSV file.
- List students with different sorting options.
- Search for students by ID or name.
- Filter students by GPA, major, or course.
- Add or update a student including graduate students.
- Save records to a JSON file.
- Exit the application.
"""

from typing import List, Set
from models import Student, GraduateStudent
from services.data_io import load_students_from_csv, save_students_to_json
from services.reports import (
    list_students,
    search_students,
    search_by_id,
    filter_by_gpa,
    filter_by_major,
    filter_by_course,
    group_students_by_major,
    grade_stats_for_course
)
from services.validators import (
    validate_person_id,
    validate_email,
    validate_grade,
    validate_course_code
)

 
def run_menu(students: List[Student], existing_ids: Set[str]):
    """
    This method calls the print_main_menu 
    Main menu loop. Operates on a list of students and a set of used IDs.

    `students` and `existing_ids` are passed in from main.py so that the
    data can persist after the menu returns (if ever needed).
    """
    unsaved_changes = False

    while True:
        print_main_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            changed = handle_load_from_csv(students, existing_ids)
            unsaved_changes = unsaved_changes or changed

        elif choice == "2":
            handle_list_students(students)

        elif choice == "3":
            handle_search_students(students)

        elif choice == "4":
            handle_filter_students(students)

        elif choice == "5":
            changed = handle_add_or_update_student(students, existing_ids)
            unsaved_changes = unsaved_changes or changed

        elif choice == "6":
            if handle_save_to_json(students):
                unsaved_changes = False

        elif choice == "7":
            handle_reports(students)

        elif choice == "0":
            if unsaved_changes:
                confirm = (
                    input("You have unsaved changes. Exit anyway? (y/n): ")
                    .strip()
                    .lower()
                )
                if confirm != "y":
                    continue
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to return to the main menu...")

# --- Menu Printing ---
def print_main_menu():
    """ Display the main menu options """
    print("\n" + "=" * 50)
    print(" Student Record Management System - Main Menu")
    print("=" * 50)
    print("1. Load students from CSV")
    print("2. List all students")
    print("3. Search for students")
    print("4. Filter students")
    print("5. Add or update a student")
    print("6. Save students to JSON")
    print("7. Extra reports / statistics")
    print("0. Exit")
    print("-" * 50)


# --- Opton 1: Load From CSV ---
def handle_load_from_csv(students: List[Student], existing_ids: Set[str]):
    """
    Ask the user for a CSV filename and load students.
    Returns True if the list of students changed, False otherwise.
    """
    filename = input("Enter CSV filename (e.g. students.csv): ").strip()
    if not filename:
        print("No filename entered.")
        return False

    loaded = load_students_from_csv(filename, existing_ids)
    if not loaded:
        print("No students were loaded.")
        return False

    students.extend(loaded)
    print(f"Loaded {len(loaded)} students from {filename!r}.")
    return True


# --- Option 2: List Students ---
def handle_list_students(students: List[Student]):
    """List students with sorting options."""
    if not students:
        print("No students to list.")
        return

    print("\nList students sorted by:")
    print("1. Name")
    print("2. GPA")
    print("3. ID")
    print("4. No sorting")
    sort_choice = input("Choose an option (1-4): ").strip()

    sort_map = {
        "1": "name",
        "2": "gpa",
        "3": "id",
        "4": "none",
    }
    sort_by = sort_map.get(sort_choice, "name")

    descending_choice = "n"
    if sort_by != "none":
        descending_choice = input("Sort in descending order? (y/n): ").strip().lower()

    descending = descending_choice == "y"

    sorted_students = list_students(students, sort_by=sort_by, descending=descending)

    print("\n--- Student List ---")
    for s in sorted_students:
        print(s.display_info())


# --- Option 3: Search ---
def handle_search_students(students: List[Student]):
    """Search students by ID or name fragment."""
    if not students:
        print("No students available to search.")
        return

    query = input("Enter student ID or part of a name to search: ").strip()
    if not query:
        print("Empty search query.")
        return

    results = search_students(students, query)

    if not results:
        print("No students found.")
        return

    print(f"\nFound {len(results)} student(s):")
    for s in results:
        print(s.display_info())


# --- Option 4: Filter ---
def handle_filter_students(students: List[Student]):
    """Sub-menu for filtering students by GPA, major, or course."""
    if not students:
        print("No students available to filter.")
        return

    print("\nFilter students by:")
    print("1. Minimum GPA")
    print("2. Major")
    print("3. Course")
    choice = input("Choose an option (1-3): ").strip()

    if choice == "1":
        min_gpa_str = input("Enter minimum GPA (0.0 - 4.0): ").strip()
        try:
            min_gpa = float(min_gpa_str)
        except ValueError:
            print("Invalid GPA.")
            return

        results = filter_by_gpa(students, min_gpa)
        print_filtered_results(results)

    elif choice == "2":
        major = input("Enter major: ").strip()
        results = filter_by_major(students, major)
        print_filtered_results(results)

    elif choice == "3":
        course = input("Enter course code (e.g. COS3040): ").strip()
        try:
            course = validate_course_code(course)
        except (TypeError, ValueError) as e:
            print(f"Invalid course code: {e}")
            return

        results = filter_by_course(students, course)
        print_filtered_results(results)

    else:
        print("Invalid filter option.")


def print_filtered_results(results: List[Student]):
    """Helper to print the result of a filter operation."""
    if not results:
        print("No students matched the filter.")
        return

    print(f"\nFound {len(results)} student(s):")
    for s in results:
        print(s.display_info())


# --- Option 5: Add or Update Student ---
def handle_add_or_update_student(
    students: List[Student],
    existing_ids: Set[str],
):
    """ Add a new student or update an existing one """
    print("\nAdd / Update student")
    raw_id = input("Enter student ID (e.g. MT5908): ").strip()
    try:
        person_id = validate_person_id(raw_id)
    except (TypeError, ValueError) as e:
        print(f"Invalid ID: {e}")
        return False

    existing_student = search_by_id(students, person_id)

    if existing_student:
        print("Student with this ID already exists:")
        print(existing_student.display_info())
        choice = input("Do you want to update this student? (y/n): ").strip().lower()
        if choice != "y":
            print("Update cancelled.")
            return False

        return update_student(existing_student)

    # If we reach here, we are adding a NEW student
    print("No existing student with this ID. Adding a new student.")

    name = input("Enter full name: ").strip()
    email_input = input("Enter email: ").strip()
    major = input("Enter major: ").strip()

    try:
        name = name.strip()
        if not name:
            raise ValueError("Name cannot be empty")

        email = validate_email(email_input)
        major = major.strip()
        if not major:
            raise ValueError("Major cannot be empty")
    except (TypeError, ValueError) as e:
        print(f"Invalid data: {e}")
        return False

    student_type = input("Is this a graduate student? (y/n): ").strip().lower()

    if student_type == "y":
        thesis_title = input("Enter thesis title: ").strip()
        research_area = input("Enter research area: ").strip()
        advisor = input("Enter advisor name (optional): ").strip()

        try:
            new_student = GraduateStudent(
                person_id=person_id,
                name=name,
                email=email,
                major=major,
                thesis_title=thesis_title,
                research_area=research_area,
                advisor=advisor,
                grades={},
            )
        except Exception as e:
            print(f"Error creating GraduateStudent: {e}")
            return False
    else:
        try:
            new_student = Student(
                person_id=person_id,
                name=name,
                email=email,
                major=major,
                grades={},
            )
        except Exception as e:
            print(f"Error creating Student: {e}")
            return False

    # Add initial grades interactively
    add_grades_interactively(new_student)

    students.append(new_student)
    existing_ids.add(person_id)
    print("Student added successfully.")
    return True


def update_student(student: Student):
    """ Update basic info and grades for an existing student """
    changed = False

    print("\nUpdating student. Leave a field blank to keep current value.")
    print("Current:", student.display_info())

    new_name = input(f"New name (current: {student.name}): ").strip()
    if new_name:
        student.name = new_name
        changed = True

    new_email = input(f"New email (current: {student.email}): ").strip()
    if new_email:
        try:
            student.email = validate_email(new_email)
            changed = True
        except (TypeError, ValueError) as e:
            print(f"Invalid email, keeping old one: {e}")

    new_major = input(f"New major (current: {student.major}): ").strip()
    if new_major:
        student.major = new_major
        changed = True

    print("\nNow you can modify grades.")
    add_grades_interactively(student)
    # For simplicity we treat any grade addition/change as a change:
    # but you could track it more precisely if you want.
    return changed


def add_grades_interactively(student: Student):
    """
    Ask the user to enter course/grade pairs until they press Enter
    on an empty course code.
    """
    print("\nEnter course codes and grades (0-100). Leave course empty to stop.")
    while True:
        course = input("Course code (e.g. COS3040, or Enter to stop): ").strip()
        if not course:
            break
        try:
            course = validate_course_code(course)
        except (TypeError, ValueError) as e:
            print(f"Invalid course code: {e}")
            continue

        grade_str = input("Grade (0-100): ").strip()
        try:
            grade_val = float(grade_str)
            grade = validate_grade(grade_val)
        except ValueError:
            print("Grade must be a number")
            continue
        except (TypeError, ValueError) as e:
            print(f"Invalid grade: {e}")
            continue

        try:
            student.add_grade(course, grade)
            print("Grade recorded.")
        except Exception as e:
            print(f"Could not add grade: {e}")


# --- Option 6: Save to JSON ---
def handle_save_to_json(students: List[Student]):
    """
    Ask the user for a filename and then, it saves the students to a JSON file.
    Returns True if save succeeded, False otherwise.
    """
    if not students:
        print("No students to save.")
        return False

    filename = input("Enter JSON filename (default: students_out.json): ").strip()
    if not filename:
        filename = "students_out.json"

    try:
        save_students_to_json(students, filename)
        return True
    except Exception as e:
        print(f"Error saving to JSON: {e}")
        return False


# --- Option 7: Additional statistics
def handle_reports(students: List[Student]):
    """Sub-menu for extra reports and statistics (group by major, grade stats)."""
    if not students:
        print("No students available for reports.")
        return

    print("\nReports:")
    print("1. Group students by major")
    print("2. Grade statistics for a course (min and max)")
    choice = input("Choose an option (1-2): ").strip()

    if choice == "1":
        grouped = group_students_by_major(students)
        if not grouped:
            print("No data to group.")
            return

        print("\nStudents grouped by major:")
        for major, group in grouped.items():
            print(f"\nMajor: {major} ({len(group)} student(s))")
            # Uses Student.__lt__ method for operator overloading
            for s in sorted(group):
                print("  -", s.display_info())

    elif choice == "2":
        course = input("Enter course code: ").strip()
        try:
            course = validate_course_code(course)
        except (TypeError, ValueError) as e:
            print(f"Invalid course code: {e}")
            return

        stats = grade_stats_for_course(students, course)
        if stats is None:
            print("No grades found for that course.")
        else:
            min_grade, max_grade = stats
            print(
                f"For course {course}, min grade = {min_grade}, "
                f"max grade = {max_grade}"
            )

    else:
        print("Invalid report option.")


__all__ = ["run_menu"]
