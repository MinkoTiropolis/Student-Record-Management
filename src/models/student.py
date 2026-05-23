"""
student.py
Defines the Student class for the student record management system.
Student class inherits from Person.
"""

from typing import Dict, Optional
from .person import Person
from services.validators import (validate_non_empty_string, validate_grade, validate_course_code)

class Student(Person):
    def __init__(
        self,
        person_id: str,
        name: str,
        email: str,
        major: str,
        grades: Optional[Dict[str, float]] = None,
    ):
        """
        The constructor uses the properties of Student class and have additional properties
        """
        # Base class properties (id, name, email)
        super().__init__(person_id, name, email)

        # Encapsulated properties for Student
        self._major: str = ""
        self._grades: Dict[str, float] = {}

        # Use properties or methods to validate
        self.major = major

        if grades:
            for course_code, grade in grades.items():
                self.add_grade(course_code, grade)


    # --- Major section ---
    @property
    def major(self):
        """Getter that returns the major"""
        return self._major

    @major.setter
    def major(self, value: str):
        """Setter that validates for emptiness"""
        self._major = validate_non_empty_string(value, "Major")


    # --- Grades section ---
    @property
    def grades(self):
        """Getter that return a copy of the grades dictionary"""
        return dict(self._grades)

    def add_grade(self, course_code: str, grade: float):
        """
        Validates the course code for emptiness and correct pattern.
        Validates the grade from 0 to 100.
        Add or update the grade of the course"""
        course_code = validate_course_code(course_code)
        grade = validate_grade(grade)
        self._grades[course_code] = float(grade)

    def remove_grade(self, course_code: str):
        """Remove a grade for a course, if it exists"""
        self._grades.pop(course_code, None)

    def calculate_gpa(self):
        """
        Calculate GPA from grades.
        Grades are mapped to a 0-4 scale by dividing the average by 25
        """
        if not self._grades:
            return 0.0

        average = sum(self._grades.values()) / len(self._grades)
        gpa = average / 25.0
        return round(gpa, 2)


    # --- Class Methods ---
    def display_info(self):
        """
        Method Overriding.
        Extend Person.display_info method including major and GPA
        """
        base_info = super().display_info()
        gpa = self.calculate_gpa()
        gpa_str = f"{gpa:.2f}" if self._grades else "N/A"
        return f"{base_info}, Major: {self.major}, GPA: {gpa_str}"

    def to_dictionary(self):
        """Extend Person.to_dictionary including major, grades, and GPA"""
        data = super().to_dictionary()
        data.update(
            {
                "major": self.major,
                "grades": self._grades,
                "gpa": self.calculate_gpa(),
            }
        )
        return data


    # --- Operator overloading less than (<). It allow sorting students ---
    def __lt__(self, other: "Student"):
        """
        This method compares students by GPA, then by ID if GPA is equal.
        This method is used in "Additional Statistics" option,
        for grouping students by major.
        """
        if not isinstance(other, Student):
            return NotImplemented

        # First compare by GPA
        self_gpa = self.calculate_gpa()
        other_gpa = other.calculate_gpa()

        if self_gpa != other_gpa:
            return self_gpa < other_gpa

        # Tie-breaker: by ID (string comparison)
        return self.person_id < other.person_id
