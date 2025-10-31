import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository

# Sample mock employee data
SAMPLE_EMPLOYEES = [
    {"id": 3, "name": "Alice", "position": "Developer"},
    {"id": 1, "name": "Bob", "position": "Manager"},
    {"id": 2, "name": "Charlie", "position": "Designer"},
]

class TestEmployeeRepository(unittest.TestCase):

   
    @patch('employee_repository.requests.get')
    def test_get_employees_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = SAMPLE_EMPLOYEES
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()

        # Check that API was called
        mock_get.assert_called_once()
        # Verify correct sorting
        self.assertEqual([e["id"] for e in employees], [1, 2, 3])
        self.assertEqual(employees[0]["name"], "Bob")
        self.assertEqual(employees[-1]["name"], "Alice")

    # ✅ Test 2: Sorting check
    @patch('employee_repository.requests.get')
    def test_sorting_by_id(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 2, "name": "Charlie", "position": "Designer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
        ]
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()

        self.assertEqual([e["id"] for e in employees], [1, 2])
        self.assertEqual(employees[0]["name"], "Bob")

    # ✅ Test 3: Error handling for failed API response
    @patch('employee_repository.requests.get')
    def test_get_employees_error(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()

        self.assertEqual(employees, [])


if __name__ == '__main__':
    unittest.main()