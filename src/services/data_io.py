"""
data_io.py
This file handles loading records of students from CSV files
and saves them to JSON files for the student record management system
"""

import csv
import json
from pathlib import Path
from typing import List, Set
from models import Student, GraduateStudent


def load_students_from_csv(filename: str, existing_ids: Set[str]):
    """
    This method loads student records from a CSV file.
    Each record is a Student or GraduateStudent object.
    
    It expects the following CSV columns:
    type, id, name, email, major, thesis_title, research_area, advisor, courses

    The type must be "Student" or "GraduateStudent"
    Courses should have semicolon-separated list like "COS3040:95;MAT2001:88"
    """
    students: List[Student] = []
    
    # Build the file path based on the src directory
    # data_io.py is in 'Project/src/services/data_io.py' directory
    # Its parents[0] directory is 'Project/src/services'
    # Its parents[1] directory is 'Project/src' 
    src_dir = Path(__file__).resolve().parents[1]
    file_path = src_dir / filename
    
    try:
        # Open the CSV file and read each row as a dictionary
        with file_path.open(newline="", encoding="utf-8") as f:
            # Use csv.DictReader to iterate over the rows
            reader = csv.DictReader(f)

            for row in reader:
                student_type = (row.get("type") or "student").strip().lower()
                person_id = (row.get("id") or "").strip()

                # Skip rows with empty ID
                if not person_id:
                    continue

                # Skip rows with duplicate IDs
                if person_id in existing_ids:
                    print(f"Skipping duplicate ID: {person_id}")
                    continue

                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip()
                major = (row.get("major") or "").strip()

                # Parse courses into a dictionary
                courses_str = (row.get("courses") or "").strip()
                grades = {}
                if courses_str:
                    for pair in courses_str.split(";"):
                        pair = pair.strip()
                        if not pair:
                            continue
                        # Expect "COURSE:grade"
                        if ":" not in pair:
                            continue
                        code, grade_str = pair.split(":", 1)
                        code = code.strip()
                        try:
                            grade_val = float(grade_str)
                        except ValueError:
                            continue
                        grades[code] = grade_val

                # Create either a GraduateStudent or a regular Student
                if student_type == "grad":
                    thesis_title = (row.get("thesis_title") or "").strip()
                    research_area = (row.get("research_area") or "").strip()
                    advisor = (row.get("advisor") or "").strip()

                    student = GraduateStudent(
                        person_id=person_id,
                        name=name,
                        email=email,
                        major=major,
                        thesis_title=thesis_title,
                        research_area=research_area,
                        advisor=advisor,
                        grades=grades,
                    )
                else:
                    student = Student(
                        person_id=person_id,
                        name=name,
                        email=email,
                        major=major,
                        grades=grades,
                    )

                students.append(student)
                existing_ids.add(person_id)

    except FileNotFoundError:
        print(f"Error: file {file_path!r} not found.")
    except OSError as e:
        print(f"Error opening file {file_path!r}: {e}")

    return students


def save_students_to_json(students: List[Student], filename: str):
    """
    This method saves the list of students to a JSON file.
    Uses each student's to_dictionary() method to make them serializable.
    """
    data = [s.to_dictionary() for s in students]

    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print(f"Data saved to {filename}")
    except OSError as e:
        print(f"Error saving to file {filename!r}: {e}")
