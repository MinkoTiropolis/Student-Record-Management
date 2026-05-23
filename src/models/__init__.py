"""
__init__.py
It turns 'models' into a package.
That package contains the classes used in the
student record management system.

Class Person: Base class with id, name, amd email.
Class Student: Inherits from Person and adds major, grades, and GPA.
Class GraduateStudent: Inherits from Student and adds thesis and research.
"""

from .person import Person
from .student import Student
from .graduate_student import GraduateStudent

__all__ = ["Person", "Student", "GraduateStudent"]