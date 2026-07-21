from flask import Blueprint, flash, redirect, render_template, request, url_for
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError

from app.models import db
from app.models.employee import Employee

employee_bp = Blueprint("employee", __name__)


@employee_bp.route("/employee/register", methods=["GET"])
def register_employee():
    return render_template("add_employee.html")


@employee_bp.route("/employee/list")
def employee_list():
    search = request.args.get("search", "", type=str).strip()
    department = request.args.get("department", "", type=str).strip()
    min_salary = request.args.get("min_salary", type=float)
    max_salary = request.args.get("max_salary", type=float)
    sort_by = request.args.get("sort_by", "name", type=str).lower()
    sort_order = request.args.get("sort_order", "asc", type=str).lower()
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)

    if page < 1:
        page = 1
    if per_page not in {5, 10}:
        per_page = 5

    query = Employee.query

    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                Employee.name.ilike(search_term),
                Employee.email.ilike(search_term),
                Employee.department.ilike(search_term),
            )
        )

    if department:
        query = query.filter(Employee.department.ilike(department))

    if min_salary is not None:
        query = query.filter(Employee.salary >= min_salary)

    if max_salary is not None:
        query = query.filter(Employee.salary <= max_salary)

    sort_columns = {
        "name": Employee.name,
        "email": Employee.email,
        "department": Employee.department,
        "salary": Employee.salary,
    }
    sort_column = sort_columns.get(sort_by, Employee.name)
    if sort_order == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    employees_list = pagination.items
    departments = [row[0] for row in db.session.query(Employee.department).distinct().order_by(Employee.department).all()]

    query_params = {
        "search": search or None,
        "department": department or None,
        "min_salary": min_salary,
        "max_salary": max_salary,
        "sort_by": sort_by if sort_by != "name" else None,
        "sort_order": sort_order if sort_order != "asc" else None,
        "per_page": per_page if per_page != 5 else None,
    }
    query_params = {key: value for key, value in query_params.items() if value not in (None, "")}

    if not employees_list:
        flash("No employees matched the applied search and filters.", "info")

    return render_template(
        "employee.html",
        employees_list=employees_list,
        pagination=pagination,
        search=search,
        department=department,
        min_salary=min_salary,
        max_salary=max_salary,
        sort_by=sort_by,
        sort_order=sort_order,
        per_page=per_page,
        departments=departments,
        query_params=query_params,
    )


@employee_bp.route("/employee/add", methods=["POST"])
def employeeAdd():
    from flask import jsonify
    try:
        employee = Employee(
            name=request.form["name"],
            email=request.form["email"],
            department=request.form["department"],
            salary=float(request.form["salary"]),
            password=request.form["password"],
        )
        db.session.add(employee)
        db.session.commit()
        return jsonify({"success": True, "message": "Employee created successfully!"}), 200
    except IntegrityError:
        db.session.rollback()
        return jsonify({"success": False, "message": "This email already exists. Please use a different email."}), 400
    except ValueError:
        return jsonify({"success": False, "message": "Please enter a valid salary amount."}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500


@employee_bp.route("/employee/view/<int:id>")
def employeedetail(id):
    employee = Employee.query.get_or_404(id)
    return render_template("employee_details.html", employee=employee)


@employee_bp.route("/employee/delete/<int:id>")
def employeesDelete(id):
    employee = Employee.query.get_or_404(id)
    db.session.delete(employee)
    db.session.commit()
    flash("Employee deleted successfully.", "success")
    return redirect(url_for("employee.employee_list"))


@employee_bp.route("/employee/edit/<int:id>", methods=["GET", "POST"])
def employeeEdit(id):
    from flask import jsonify
    employee = Employee.query.get_or_404(id)
    if request.method == "POST":
        try:
            employee.name = request.form["name"]
            employee.email = request.form["email"]
            employee.department = request.form["department"]
            employee.salary = float(request.form["salary"])
            employee.password = request.form["password"]
            db.session.commit()
            return jsonify({"success": True, "message": "Employee updated successfully!"}), 200
        except IntegrityError:
            db.session.rollback()
            return jsonify({"success": False, "message": "This email already exists. Please use a different email."}), 400
        except ValueError:
            return jsonify({"success": False, "message": "Please enter a valid salary amount."}), 400
        except Exception as e:
            db.session.rollback()
            return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500
    return render_template("edit_employee.html", employee=employee)
