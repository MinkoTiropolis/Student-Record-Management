"""
test_student.py
This file contains unit tests for the Student class.
The tests use Python's built-in unittest framework.

The file Tests:
- Crate a Student and Check its fields
- Tests that Student also counts as a Person (inheritance)
- Validation for major
- adding/removing grades and GPA calculation
- Tests the methods of Student class
- Tests the __lt__ operator overloading so students can be sorted

It has 10 total tests
"""

import unittest
from models import Student, Person


class TestStudent(unittest.TestCase):

    # Tests that a Student is Person, and that has valid data and fields
    def test_create_student_with_valid_data(self):
        s = Student(
            person_id="MN5908",
            name="Minko Tiropolis",
            email="mn2211@aubg.edu",
            major="Computer Science",
            grades=None,
        )

        self.assertIsInstance(s, Student)
        self.assertIsInstance(s, Person)

        self.assertEqual(s.person_id, "MN5908")
        self.assertEqual(s.name, "Minko Tiropolis")
        self.assertEqual(s.email, "mn2211@aubg.edu")
        self.assertEqual(s.major, "Computer Science")
        self.assertEqual(s.grades, {})
        self.assertEqual(s.calculate_gpa(), 0.0)

    # Tests that major is validated and invalid values show errors
    def test_major_validation(self):
        with self.assertRaises(ValueError):
            Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", major="   ")

        with self.assertRaises(TypeError):
            Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", major=123)



    # --- Grades and GPA ---

    # Tests adding grades and GPA
    def test_add_grades_and_gpa(self):
        s = Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", "CS")

        s.add_grade("COS3040", 90)
        s.add_grade("MAT2001", 80)

        self.assertIn("COS3040", s.grades)
        self.assertIn("MAT2001", s.grades)
        self.assertEqual(s.grades["COS3040"], 90.0)
        self.assertEqual(s.grades["MAT2001"], 80.0)

        self.assertAlmostEqual(s.calculate_gpa(), 3.4, places=2)

    # Tests that add_grade the validators for course code and grade values
    def test_add_grade_uses_validators(self):
        s = Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", "CS")

        with self.assertRaises(ValueError):
            s.add_grade("BAD_CODE", 90)

        with self.assertRaises(TypeError):
            s.add_grade("COS3040", "not-a-number")

        with self.assertRaises(ValueError):
            s.add_grade("COS3040", 150)

    # Tests that remove_grade deletes existing grades and ignores missing gades
    def test_remove_grade(self):
        s = Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", "CS")
        s.add_grade("COS3040", 90)
        self.assertIn("COS3040", s.grades)

        s.remove_grade("COS3040")
        self.assertNotIn("COS3040", s.grades)

        s.remove_grade("NO_SUCH_COURSE")

    # Tests that grade property returns a copy
    def test_grades_property_returns_copy(self):
        s = Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", "CS")
        s.add_grade("COS3040", 90)

        grades_copy = s.grades
        grades_copy["COS3040"] = 50

        self.assertEqual(s.grades["COS3040"], 90.0)

    # Tests that a student without grades has 0.0 GPA
    def test_gpa_no_grades_is_zero(self):
        s = Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", "CS")
        self.assertEqual(s.calculate_gpa(), 0.0)


    # --- Class Methods Tests ---

    # Test that display_info includes ID, name, major, and GPA
    def test_display_info_includes_major_and_gpa(self):
        s = Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", "CS")
        s.add_grade("COS3040", 100)

        info = s.display_info()
        self.assertIn("MN5908", info)
        self.assertIn("Minko Tiropolis", info)
        self.assertIn("CS", info)
        self.assertIn("GPA: 4.00", info)

    # Test that to_dictionary returns all  fields
    def test_to_dictionary_has_all_fields(self):
        s = Student("MN5908", "Minko Tiropolis", "mn2211@aubg.edu", "CS")
        s.add_grade("COS3040", 90)
        s.add_grade("MAT2001", 80)

        data = s.to_dictionary()

        self.assertIsInstance(data, dict)
        self.assertEqual(data["id"], "MN5908")
        self.assertEqual(data["name"], "Minko Tiropolis")
        self.assertEqual(data["email"], "mn2211@aubg.edu")
        self.assertEqual(data["major"], "CS")
        self.assertEqual(data["grades"]["COS3040"], 90.0)
        self.assertEqual(data["grades"]["MAT2001"], 80.0)
        self.assertAlmostEqual(data["gpa"], 3.4, places=2)



    # --- __lt__ Operation Overloading Test ---
    
    # Test that __lt__ compares students by GPA first and then by ID, and that sorting works correctly.
    def test_less_than_uses_gpa_then_id(self):
        s1 = Student("AA1111", "Alice", "alice@aubg.edu", "CS", grades={"COS3040": 90})
        s2 = Student("BB2222", "Bob", "bob@aubg.edu", "CS", grades={"COS3040": 80})
        s3 = Student("CC3333", "Carol", "carol@aubg.edu", "CS", grades={"COS3040": 90})

        self.assertTrue(s2 < s1)
        self.assertTrue(s2 < s3)

        self.assertTrue(s1 < s3)
        self.assertFalse(s3 < s1)

        students = [s3, s2, s1]
        sorted_students = sorted(students)

        self.assertEqual(
            [s.person_id for s in sorted_students],
            ["BB2222", "AA1111", "CC3333"],
        )


if __name__ == "__main__":
    unittest.main()
