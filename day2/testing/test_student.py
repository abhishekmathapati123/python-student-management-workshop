import os
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from day2.application.storage import load_students, save_students
from day2.application.student import Student
from day2.application.student_api import get_user_details
from day2.application.student_manager import StudentManager


class TestStudent(unittest.TestCase):
    """Test the Student class."""

    def test_calculate_percentage(self):
        student = Student("Anil", 21, 80, 70, 90)
        self.assertEqual(student.calculate_percentage(), 80)

    def test_calculate_percentage_decimals(self):
        student = Student("Priya", 20, 85, 90, 80)
        self.assertAlmostEqual(student.calculate_percentage(), 85.0)


class TestStudentManager(unittest.TestCase):
    """Test CRUD operations in StudentManager."""

    def setUp(self):
        self.manager = StudentManager()
        self.student = Student("Anil", 21, 80, 70, 90)
        self.manager.add_student(self.student)

    def test_add_and_find_student_case_insensitive(self):
        found = self.manager.find_student("anil")
        self.assertIsNotNone(found)
        self.assertEqual(found.name, "Anil")

    def test_find_missing_student_returns_none(self):
        self.assertIsNone(self.manager.find_student("Unknown"))

    def test_update_student(self):
        updated = self.manager.update_student("Anil", 95, 90, 85)
        self.assertTrue(updated)
        self.assertEqual(self.student.python, 95)
        self.assertEqual(self.student.calculate_percentage(), 90)

    def test_update_missing_student_returns_false(self):
        self.assertFalse(self.manager.update_student("Unknown", 50, 50, 50))

    def test_delete_student(self):
        deleted = self.manager.delete_student("Anil")
        self.assertTrue(deleted)
        self.assertEqual(len(self.manager.students), 0)

    def test_delete_missing_student_returns_false(self):
        self.assertFalse(self.manager.delete_student("Unknown"))


class TestStorage(unittest.TestCase):
    """Test JSON persistence helpers."""

    def test_save_and_load_students(self):
        students = [Student("Anil", 21, 80, 70, 90)]

        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "students.json")
            save_students(students, filepath)
            loaded = load_students(filepath, Student)

        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0].name, "Anil")
        self.assertEqual(loaded[0].calculate_percentage(), 80)

    def test_load_missing_file_returns_empty_list(self):
        self.assertEqual(load_students("nonexistent_file.json", Student), [])

    def test_load_corrupt_json_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "bad.json")
            with open(filepath, "w") as f:
                f.write("{not valid json")
            self.assertEqual(load_students(filepath, Student), [])


class TestStudentAPI(unittest.TestCase):
    """Test external API integration with mocked HTTP responses."""

    @patch("day2.application.student_api.requests.get")
    def test_get_user_details_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"id": 1, "name": "Leanne Graham"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        data = get_user_details(1)
        self.assertEqual(data["name"], "Leanne Graham")
        mock_get.assert_called_once()


if __name__ == "__main__":
    unittest.main()
