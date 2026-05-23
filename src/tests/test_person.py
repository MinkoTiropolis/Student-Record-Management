"""
test_person.py
This file contains unit tests for the Person class.
The tests use Python's built-in unittest framework.

The test file:
- Verify correct creation of a Person object with valid data.
- Check that the encapsulated attributes are exposed via properties.
- Ensure validation logic is applied through the setters (ID, name, email).
- Confirm that invalid data raises appropriate exceptions (TypeError or ValueError).
- Test the utility methods display_info() and to_dictionary().

It has 12 total tests
"""

import unittest
from models import Person

class TestPerson(unittest.TestCase):
    """Unit tests for the Person class."""

    # Tests that a person initializes all properties correctly
    def test_person_initialization_valid_data(self):
        p = Person(person_id="MT5908", name="Maria Todorova", email="mt5908@aubg.edu")

        self.assertEqual(p.person_id, "MT5908")
        self.assertEqual(p.name, "Maria Todorova")
        self.assertEqual(p.email, "mt5908@aubg.edu")

    # Tests that the setters for person_id, name and email update the stored values
    def test_person_setters_update_values(self):
        p = Person("MT5908", "Minko Tiropolis", "mn2211@aubg.edu")

        p.person_id = "CD5678"
        p.name = "Jane Doe"
        p.email = "jane.doe@aubg.edu"

        self.assertEqual(p.person_id, "CD5678")
        self.assertEqual(p.name, "Jane Doe")
        self.assertEqual(p.email, "jane.doe@aubg.edu")
        
        
    # --- ID validation tests ---
    
    # Tests the validator for TypeError by providing a non-string ID
    def test_invalid_id_type_raises_type_error(self):
        with self.assertRaises(TypeError):
            Person(person_id=123456, name="Minko Tiropolis", email="mn2211@aubg.edu")

    # Tests that empty ID raises error
    def test_empty_id_raises_value_error(self):
        with self.assertRaises(ValueError):
            Person(person_id="   ", name="Minko Tiropolis", email="mn2211@aubg.edu")

    # Tests IDs with wrong format
    def test_wrong_format_id_raises_value_error(self):
        with self.assertRaises(ValueError):
            Person(person_id="123ABC", name="Minko Tiropolis", email="mn2211@aubg.edu")

        with self.assertRaises(ValueError):
            Person(person_id="ABC1234", name="Minko Tiropolis", email="mn2211@aubg.edu")



    # --- Name validation tests ---
    
    # Tests that empty name raises ValueError
    def test_empty_name_raises_value_error(self):
        with self.assertRaises(ValueError):
            Person(person_id="MT5908", name="   ", email="mn2211@aubg.edu")

    # Tests that non-string value for name raises TypeError
    def test_non_string_name_raises_type_error(self):
        with self.assertRaises(TypeError):
            Person(person_id="MT5908", name=123, email="mn2211@aubg.edu")



    # --- Email validation tests ---
    
    # Tests that an email with wrong format raises ValueError
    def test_invalid_email_format_raises_value_error(self):
        with self.assertRaises(ValueError):
            Person(person_id="MT5908", name="Minko Tiropolis", email="not-an-email")

    #Tests that empty email raises ValueError
    def test_empty_email_raises_value_error(self):
        with self.assertRaises(ValueError):
            Person(person_id="MT5908", name="Minko Tiropolis", email="   ")

    # Tests that non-string value for email raises TypeError
    def test_non_string_email_raises_type_error(self):
        with self.assertRaises(TypeError):
            Person(person_id="MT5908", name="Minko Tiropolis", email=12345)



    # --- Class Method Tests ---
    
    # Tests that display_info returns a string with ID, name and email
    def test_display_info_format(self):
        p = Person("MT5908", "Minko Tiropolis", "mn2211@aubg.edu")
        info = p.display_info()

        self.assertIn("MT5908", info)
        self.assertIn("Minko Tiropolis", info)
        self.assertIn("mn2211@aubg.edu", info)

    # Tests that to_dictionary returns a correct dict with id, name and email
    def test_to_dictionary_structure(self):
        p = Person("MT5908", "Minko Tiropolis", "mn2211@aubg.edu")
        data = p.to_dictionary()

        self.assertIsInstance(data, dict)
        self.assertEqual(data["id"], "MT5908")
        self.assertEqual(data["name"], "Minko Tiropolis")
        self.assertEqual(data["email"], "mn2211@aubg.edu")


if __name__ == "__main__":
    unittest.main()