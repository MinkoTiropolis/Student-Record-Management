"""
validators.py
This file provides validation functions for IDs, emails, grades, 
and other text inputs used in the student record management system.
"""

import re

# --- Regex Patterns ---
ID_PATTERN = re.compile(r"^[A-Za-z]{2}\d{4}$") 
EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
COURSE_CODE_PATTERN = re.compile(r"^[A-Za-z]{3}\d{4}$")

# --- String Validation Helpers ---
def validate_non_empty_string(value: str, field_name: str):
    """
    This method ensures that a value is non-empty stirng.
    If the value is empty, it rises TypeError or ValueError.
    Otherwise, returns the string
    """
    if not isinstance(value, str):
        raise TypeError(f"{field_name} must be a string")
    value = value.strip()
    if not value:
        raise ValueError(f"{field_name} cannot be empty")
    return value


# --- ID Validation ---
def validate_person_id(person_id: str):
    """
    Validates the ID of a person using the pattern "2 letters + 4 digits. Example: MT5908
    If the format is invalid, it returns ValueError.
    Othehrwise, returns the Id
    """
    person_id = validate_non_empty_string(person_id, "Id")
    if not ID_PATTERN.match(person_id):
        raise ValueError(
            f"Invalid Id format: {person_id!r}. Expected 2 letters followed by 4 digits."
        )
    return person_id


# --- Email Validation ---
def validate_email(email: str):
    """
    Validate an email address using a regex.
    If the email is invalid, it returns ValueError.
    Otherwise returns the email
    """
    email = validate_non_empty_string(email, "Email")
    if not EMAIL_PATTERN.match(email):
        raise ValueError(f"Invalid email address: {email!r}")
    return email


# --- Grade Validation ---
def validate_grade(grade: float):
    """
    Validates a grade from 0 to 100.
    If the grade is invalid, it returns TypeError or ValueError.
    Otherwise, returns a float grade.
    """
    if not isinstance(grade, (int, float)):
        raise TypeError("Grade must be a number")
    grade = float(grade)
    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100")
    return grade


# --- Course Code ---
def validate_course_code(course_code: str):
    """
    Validate a course code like 'COS3040'.
    """
    course_code = validate_non_empty_string(course_code, "Course code")
    if not COURSE_CODE_PATTERN.match(course_code):
        raise ValueError(
            f"Invalid course code: {course_code!r}. Expected format like 'COS3040'."
        )
    return course_code
