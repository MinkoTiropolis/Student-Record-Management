# Student Record Management System 🎓
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

A robust, command-line Python application designed to manage a university database of students and graduate students. 

This project was built to demonstrate clean software architecture, Object-Oriented Programming (OOP) principles, data persistence, and comprehensive automated testing. It serves as a practical example of writing maintainable, production-ready Python code.

## 🚀 Features

* **Interactive CLI Menu:** A user-friendly console interface for seamless database navigation and record management.
* **Data Persistence:** Load initial records from a `.csv` file and save database states to a `.json` file.
* **Advanced Search & Filtering:** * Search for students by exact ID or partial name matches.
  * Filter the database by minimum GPA, declared major, or specific course enrollment.
* **Analytics & Reporting:** Generate summary statistics, including minimum/maximum grade distributions for specific courses and grouping the student body by major.
* **Robust Data Validation:** Utilizes Python `@property` decorators and Regular Expressions (Regex) to ensure data integrity (e.g., validating ID formats, email addresses, and grade ranges).

## 💻 Tech Stack & Architecture

* **Language:** Python 3
* **Testing:** Built-in `unittest` framework
* **Standard Libraries:** `json`, `csv`, `re`, `typing`, `pathlib`

**Architectural Highlights:**
* **Separation of Concerns:** The codebase is strictly divided into `models` (data structures), `services` (business logic, I/O, validation), and `ui` (user interaction).
* **Inheritance & Polymorphism:** Employs a clean class hierarchy where `Student` inherits from a base `Person` class, and `GraduateStudent` further extends `Student` with specific attributes (thesis, research area, advisor).
* **Operator Overloading:** Custom implemented `__lt__` (less than) methods to easily sort student objects by GPA and ID.

## 📁 Project Structure

```text
├── src/
│   ├── main.py                   # Application entry point
│   ├── models/                   # OOP Class definitions
│   │   ├── person.py
│   │   ├── student.py
│   │   └── graduate_student.py
│   ├── services/                 # Core business logic
│   │   ├── data_io.py            # CSV/JSON file handling
│   │   ├── reports.py            # Search, filter, and analytics logic
│   │   └── validators.py         # Regex and type validation
│   ├── ui/
│   │   └── menu.py               # Interactive CLI loop
│   └── tests/                    # Unit testing suite
│       ├── test_person.py
│       ├── test_student.py
│       └── test_graduate_student.py
