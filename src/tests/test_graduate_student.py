"""
test_graduate_student.py
This file contains unit tests for the GraduateStudent class.
The tests use Python's built-in unittest framework.

The file Tests:
- creating a GraduateStudent with valid data
- inheritance from Student and Person
- validation of thesis_title and research_area
- advisor being optional but still a string
- that grades / GPA come from Student
- display_info() and to_dictionary() methods

It has 11 total tests
"""

import unittest
from models import GraduateStudent, Student, Person


class TestGraduateStudent(unittest.TestCase):
    # Tests that an object has valid data and it is created correcly
    # Tests that the object is an istance of Student and Person
    def test_create_graduate_student_valid_data(self):
        g = GraduateStudent(
            person_id="MN5908",
            name="Minko Tiropolis",
            email="mn2211@aubg.edu",
            major="Computer Science",
            thesis_title="Deep Learning for Finance",
            research_area="Machine Learning",
            advisor="Dr. Rao",
            grades={"COS3040": 90, "MAT2001": 80},
        )

        self.assertIsInstance(g, GraduateStudent)
        self.assertIsInstance(g, Student)
        self.assertIsInstance(g, Person)

        self.assertEqual(g.person_id, "MN5908")
        self.assertEqual(g.name, "Minko Tiropolis")
        self.assertEqual(g.email, "mn2211@aubg.edu")
        self.assertEqual(g.major, "Computer Science")
        self.assertEqual(g.thesis_title, "Deep Learning for Finance")
        self.assertEqual(g.research_area, "Machine Learning")
        self.assertEqual(g.advisor, "Dr. Rao")

        self.assertIn("COS3040", g.grades)
        self.assertIn("MAT2001", g.grades)
        self.assertAlmostEqual(g.calculate_gpa(), 3.4, places=2)



    # --- thesis_title and research_area Methods Validation ---

    # Tests that empty thesis_title raises a ValueError
    def test_thesis_title_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            GraduateStudent(
                "MN5908",
                "Minko Tiropolis",
                "mn2211@aubg.edu",
                "CS",
                thesis_title="   ",
                research_area="AI",
            )

    # Tests that a non-string thesis_title raises a TypeError.
    def test_thesis_title_must_be_string(self):
        with self.assertRaises(TypeError):
            GraduateStudent(
                "MN5908",
                "Minko Tiropolis",
                "mn2211@aubg.edu",
                "CS",
                thesis_title=123,
                research_area="AI",
            )

    # Tests that an empty research_area raises a ValueError.
    def test_research_area_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            GraduateStudent(
                "MN5908",
                "Minko Tiropolis",
                "mn2211@aubg.edu",
                "CS",
                thesis_title="Deep Learning",
                research_area="   ",
            )

    # Tests that a non-string research_area raises a TypeError.
    def test_research_area_must_be_string(self):
        with self.assertRaises(TypeError):
            GraduateStudent(
                "MN5908",
                "Minko Tiropolis",
                "mn2211@aubg.edu",
                "CS",
                thesis_title="Deep Learning",
                research_area=123,
            )
            
            
    # --- Advisor Tests ---
    
    # Tests that advisor can be an empty string and is stored.
    def test_advisor_can_be_empty(self):
        g = GraduateStudent(
            "MN5908",
            "Minko Tiropolis",
            "mn2211@aubg.edu",
            "CS",
            thesis_title="Deep Learning",
            research_area="AI",
            advisor="",
        )
        self.assertEqual(g.advisor, "")

    # Tests that a non-string advisor value raises a TypeError.
    def test_advisor_must_be_string(self):
        with self.assertRaises(TypeError):
            GraduateStudent(
                "MN5908",
                "Minko Tiropolis",
                "mn2211@aubg.edu",
                "CS",
                thesis_title="Deep Learning",
                research_area="AI",
                advisor=123,
            )



    # --- Inherited Grade and GPA Behavior ---

    # Tests that GraduateStudent inherits grade and GPA calculations from Student.
    def test_graduate_student_grade_handling_and_gpa(self):
        g = GraduateStudent(
            "MN5908",
            "Minko Tiropolis",
            "mn2211@aubg.edu",
            "CS",
            thesis_title="Deep Learning",
            research_area="AI",
        )

        g.add_grade("COS3040", 100)
        g.add_grade("MAT2001", 80)

        self.assertEqual(g.grades["COS3040"], 100.0)
        self.assertEqual(g.grades["MAT2001"], 80.0)
        self.assertAlmostEqual(g.calculate_gpa(), 3.6, places=2)



    # --- Method Tests ---

    # Tests that display_info output includes all fields.
    def test_display_info_includes_grad_fields(self):
        g = GraduateStudent(
            "MN5908",
            "Minko Tiropolis",
            "mn2211@aubg.edu",
            "CS",
            thesis_title="Deep Learning",
            research_area="AI",
            advisor="Dr. Rao",
            grades={"COS3040": 100},
        )

        info = g.display_info()
        self.assertIn("MN5908", info)
        self.assertIn("Minko Tiropolis", info)
        self.assertIn("CS", info)
        self.assertIn("GPA: 4.00", info)
        self.assertIn("Deep Learning", info)
        self.assertIn("AI", info)
        self.assertIn("Dr. Rao", info)

    # Tests that display_info shows "Advisor: N/A" when advisor is empty.
    def test_display_info_shows_na_if_no_advisor(self):
        g = GraduateStudent(
            "MN5908",
            "Minko Tiropolis",
            "mn2211@aubg.edu",
            "CS",
            thesis_title="Deep Learning",
            research_area="AI",
            advisor="",
        )

        info = g.display_info()
        self.assertIn("Advisor: N/A", info)

    # Tests that to_dictionary includes thesis_title, research_area, and advisor
    def test_to_dictionary_has_thesis_research_advisor(self):
        g = GraduateStudent(
            "MN5908",
            "Minko Tiropolis",
            "mn2211@aubg.edu",
            "CS",
            thesis_title="Deep Learning",
            research_area="AI",
            advisor="Dr. Rao",
            grades={"COS3040": 100},
        )

        data = g.to_dictionary()

        self.assertIsInstance(data, dict)
        self.assertEqual(data["id"], "MN5908")
        self.assertEqual(data["name"], "Minko Tiropolis")
        self.assertEqual(data["email"], "mn2211@aubg.edu")
        self.assertEqual(data["major"], "CS")
        self.assertIn("gpa", data)
        self.assertEqual(data["thesis_title"], "Deep Learning")
        self.assertEqual(data["research_area"], "AI")
        self.assertEqual(data["advisor"], "Dr. Rao")


if __name__ == "__main__":
    unittest.main()