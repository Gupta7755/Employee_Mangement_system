import unittest

from app import create_app
from app.models import db
from app.models.employee import Employee


class EmployeeListRouteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config.update(
            TESTING=True,
            SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
            SQLALCHEMY_TRACK_MODIFICATIONS=False,
        )
        self.client = self.app.test_client()

        with self.app.app_context():
            db.drop_all()
            db.create_all()
            employees = [
                Employee(name="Alice Johnson", email="alice@example.com", department="IT", salary=70000, password="pass"),
                Employee(name="Bob Smith", email="bob@example.com", department="HR", salary=50000, password="pass"),
                Employee(name="Carol Davis", email="carol@example.com", department="IT", salary=65000, password="pass"),
                Employee(name="David Brown", email="david@example.com", department="Finance", salary=80000, password="pass"),
                Employee(name="Emma White", email="emma@example.com", department="IT", salary=60000, password="pass"),
                Employee(name="Frank Green", email="frank@example.com", department="Sales", salary=45000, password="pass"),
            ]
            db.session.add_all(employees)
            db.session.commit()

    def test_employee_listing_supports_search_filter_sort_and_pagination(self):
        response = self.client.get(
            "/employee/list?search=ali&department=IT&min_salary=40000&max_salary=80000&sort_by=salary&sort_order=desc&page=1&per_page=2"
        )

        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Search & Filter", html)
        self.assertIn("Page 1", html)
        self.assertIn("Showing", html)


if __name__ == "__main__":
    unittest.main()
