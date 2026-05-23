"""
graduate_student.py
Defines the GraduateStudent class for the student record management system
"""

from typing import Dict, Optional
from .student import Student
from services.validators import validate_non_empty_string


class GraduateStudent(Student):
    def __init__(
        self,
        person_id: str,
        name: str,
        email: str,
        major: str,
        thesis_title: str,
        research_area: str,
        advisor: str = "",
        grades: Optional[Dict[str, float]] = None,
    ):

        # Initialize base Student properties (id, name, email, major, grades)
        super().__init__(person_id, name, email, major, grades)

        # Encapsulated attributes for GraduateStudent
        self._thesis_title: str = ""
        self._research_area: str = ""
        self._advisor: str = ""

        # Use properties for validation
        self.thesis_title = thesis_title
        self.research_area = research_area
        self.advisor = advisor


    # --- Thesis Title ---
    @property
    def thesis_title(self):
        """Getter that returns the thesis title"""
        return self._thesis_title

    @thesis_title.setter
    def thesis_title(self, value: str):
        """Setter that validates thesis title for emptiness, then set it"""
        self._thesis_title = validate_non_empty_string(value, "Thesis title")


    # --- Research Area ---
    @property
    def research_area(self):
        """Getter that returns the research area"""
        return self._research_area

    @research_area.setter
    def research_area(self, value: str):
        """Setetr that validates research area for emptiness, then set it"""
        self._research_area = validate_non_empty_string(value, "Research area")


    # --- Advisor (optional, can be empty) ---
    @property
    def advisor(self):
        """Getter that returns the advisor"""
        return self._advisor

    @advisor.setter
    def advisor(self, value: str):
        """
        Advisor is optinal, empty string is allowed.
        If not empty, it must still be a string
        """
        if not isinstance(value, str):
            raise TypeError("Advisor must be a string")
        self._advisor = value.strip()
        
        
    # --- Utility Methods ---
    def display_info(self):
       """
       Method Overriding.
       Extend Student.display_info with thesis and research info
       """
       base_info = super().display_info()
       advisor_str = self.advisor if self.advisor else "N/A"
       return (
           f"{base_info}, Thesis: {self.thesis_title}, "
           f"Research area: {self.research_area}, Advisor: {advisor_str}"
    )

    def to_dictionary(self):
        """
        Method overriding.
        Extend Student.to_dictionary with thesis_title, research_area, and advisor
        """
        data = super().to_dictionary()
        data.update(
            {
                "thesis_title": self.thesis_title,
                "research_area": self.research_area,
                "advisor": self.advisor,
            }
        )
        return data
