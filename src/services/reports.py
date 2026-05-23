"""
reports.py
This file provides search, filter, sorting, and reporting methods for the
student record management system. These functions operate on the
in-memory list of Student / GraduateStudent objects.
The function are used by the UI (the console menu)
to implement options like listing, searching, and filtering students.
"""

from typing import List, Dict
from models import Student


# --- Listing and Sorting ---
def list_students(
    students: List[Student],
    sort_by: str = "name",
    descending: bool = False,
):
    """ The method returns a list of students based on name, gpa or id """
    if not students:
        return []

    sort_by = sort_by.lower()

    if sort_by == "name":
        def key_func(s):
            return s.name.lower()
    elif sort_by == "gpa":
        def key_func(s):
            return s.calculate_gpa()
    elif sort_by == "id":
        def key_func(s):
            return s.person_id
    else:
        # "none" or unknown returns a copy unsorted
        return list(students)

    return sorted(students, key=key_func, reverse=descending)


# --- Searching ---
def search_by_id(students: List[Student], student_id: str):
    """
    Search for a student with an exact ID match.
    It returns the matching Student, or None if the student is not found.
    """
    student_id = student_id.strip()
    for s in students:
        if s.person_id == student_id:
            return s
    return None


def search_by_name(students: List[Student], name_query: str):
    """
    Search students by name or part of name in case-sensitive.
    It returns a list of all matching students.
    """
    name_query = name_query.strip().lower()
    if not name_query:
        return []

    results: List[Student] = []
    for s in students:
        if name_query in s.name.lower():
            results.append(s)
    return results


def search_students(students: List[Student], query: str):
    """
    The method searchs for students that match a given query string
    If query matches an ID exactly, return that student.
    Otherwise perform a name fragment search.
    It returns a list of 0 or more matches.
    """
    query = query.strip()
    if not query:
        return []

    # First try ID search
    by_id = search_by_id(students, query)
    if by_id is not None:
        return [by_id]

    # Fall back to name search
    return search_by_name(students, query)


# --- Filtering ---
def filter_by_gpa(students: List[Student], min_gpa: float):
    """ Return all students whose GPA is at or above min_gpa """
    results: List[Student] = []
    for s in students:
        if s.calculate_gpa() >= min_gpa:
            results.append(s)
    return results


def filter_by_major(students: List[Student], major: str):
    """ Return all students in the given major (case-sensitive match) """
    major = major.strip().lower()
    if not major:
        return []

    results: List[Student] = []
    for s in students:
        if s.major.lower() == major:
            results.append(s)
    return results


def filter_by_course(students: List[Student], course_code: str):
    """ Return all students who have a grade recorded for the given course code """
    course_code = course_code.strip()
    if not course_code:
        return []

    results: List[Student] = []
    for s in students:
        if course_code in s.grades:
            results.append(s)
    return results


# --- Aggregations and statistics ---
def group_students_by_major(students: List[Student]):
    """
    Group students by major and return a dictionary of type string (major) and List of students
    major -> list of students in that major.
    """
    grouped: Dict[str, List[Student]] = {}
    for s in students:
        major_key = s.major
        if major_key not in grouped:
            grouped[major_key] = []
        grouped[major_key].append(s)
    return grouped


def grade_stats_for_course(students: List[Student], course_code: str):
    """
    Compute grade statistics for a specific course between all students.

    Returns a tuple (min_grade, max_grade) if at least one grade exists,
    or None if no student has a grade for that course.

    This function uses a tuple to return multiple values.
    """
    course_code = course_code.strip()
    if not course_code:
        return None

    grades: List[float] = []
    for s in students:
        if course_code in s.grades:
            grades.append(s.grades[course_code])

    if not grades:
        return None

    min_grade = min(grades)
    max_grade = max(grades)
    return (min_grade, max_grade)
