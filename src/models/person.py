"""
person.py
Defines the Person base class for the student record management system.
"""

from services.validators import (validate_person_id, validate_non_empty_string, validate_email)


class Person:
    def __init__(self, person_id: str, name: str, email: str):
        # Encapsulation (keep the properties private)
        self._id: str = ""
        self._name: str = ""
        self._email: str = ""

        # Properties so validation is applied
        self.person_id = person_id
        self.name = name
        self.email = email


    # --- Id Section ---
    @property
    def person_id(self):
        """Getter that returns the unique identifier of the person"""
        return self._id

    @person_id.setter
    def person_id(self, value: str):
        """Setter that validates the ID for type, emptiness and regex format"""
        self._id = validate_person_id(value)


    # --- Name Section ---
    @property
    def name(self):
        """Getter that returns the full name of the person"""
        return self._name

    @name.setter
    def name(self, value: str):
        """Setter that validates the name for type and emptiness"""
        self._name = validate_non_empty_string(value, "Name")


    # --- Email Section ---
    @property
    def email(self):
        """Getter that returns the email of the person"""
        return self._email

    @email.setter
    def email(self, value: str):
        """
        Setter that validates for type, emptiness, and format, using regular expressions.
        Then set the email.
        """
        self._email = validate_email(value)


    # --- Class Methods ---
    def display_info(self):
        """
        Return the main info of the person.
        The method can be overriden by subclasses
        """
        return f"ID: {self.person_id}, Name: {self.name}, Email: {self.email}"

    def to_dictionary(self):
        """
        Convert the data to a dictionary.
        The method can be overriden by subclasses
        """
        return {"id": self.person_id, "name": self.name, "email": self.email}
