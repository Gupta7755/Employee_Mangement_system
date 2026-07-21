# Flask Development 🚀

This project extends a Flask-based Employee Management System with advanced employee listing features such as pagination, search, sorting, filtering, and improved Bootstrap styling.

## ✨ Implemented Features

- Employee CRUD operations
- Pagination with previous/next navigation and page numbers
- Search by employee name, email, or department
- Sorting by name, email, department, or salary in ascending/descending order
- Department and salary-range filtering
- Responsive Bootstrap UI with flash messages and empty-state handling

---

## 📁 Project Structure

```text
Flask-Development/
├── app/
│   ├── models/
│   ├── routes/
│   ├── templates/
│   ├── static/
│   └── __init__.py
├── migrations/
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

---

## 🛠 Prerequisites

- Python 3.11+
- MySQL server running locally
- Git

---

## ⚙️ Setup

1. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Create the database in MySQL

```sql
CREATE DATABASE ems_db;
```

4. Update the database connection in config.py if needed.

5. Initialize the database

```bash
python app.py
```

The app will run at http://127.0.0.1:5000.

---

## 🔎 How to Use

- Visit /employee/list to view and manage employees.
- Use the search and filter form to narrow the employee list.
- Navigate through pages using the pagination controls.

---

## 🧪 Verification

A basic route test is included in the tests folder. Run:

```bash
python -m unittest tests.test_employee_routes
```

- Blueprints
- SQLAlchemy ORM
- CRUD Operations
- Authentication
- File Upload
- Configuration
- Error Handling
- Pagination
- Flask CLI
- REST API Basics

---

# 💻 Common Commands

Use these shortcuts while working on the project:

```bash
python -m venv venv
```

Windows:

```cmd
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
python app.py
```

To update dependencies later:

```bash
pip freeze > requirements.txt
```

Deactivate the environment:

```bash
deactivate
```

---

# 🔍 Verify Installation

```bash
python
```

```python
import flask
print(flask.__version__)
```

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push changes

```bash
git push origin feature-name
```

5. Create a Pull Request

---

# ⭐ Support

If this repository helped you learn Flask, consider giving it a ⭐ on GitHub.

---

# 👨‍💻 Author

**Rahul Kumar**

GitHub:
https://github.com/Gupta7755/Employee_Mangement_system.git

Happy Coding! 🚀