from flask import Blueprint, request, jsonify
from Database.models import Employee, Base
from Database.database import SessionLocal, engine
import jwt
import datetime

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

SECRET_KEY = "your_secret_key_here"

Base.metadata.create_all(bind=engine)

@auth_bp.route('/register_emp', methods=['POST'])
def employee_register():
    data = request.json
    emp_id = data.get("emp_id")
    username = data.get("username")
    salary = data.get("salary")
    emp_PF = data.get("emp_PF")

    if not username or not emp_id or not salary or not emp_PF:
        return jsonify({"error": "All fields required"}), 400
    
    with SessionLocal() as session:
        existing_user = session.query(Employee).filter_by(username=username).first()
        if existing_user:
            return jsonify({"error": "User already exists"}), 400
        
        new_employee = Employee(
            emp_id=emp_id,
            username=username,
            salary=salary,
            emp_PF=emp_PF
        )
        session.add(new_employee)
        session.commit()

        return jsonify({
            "message": f"Employee {username} created successfully",
            "emp_id": new_employee.emp_id
        }), 201


@auth_bp.route('/login_emp', methods=['POST'])
def employee_login():
    data = request.json
    emp_id = data.get("emp_id")
    username = data.get("username")

    if not username or not emp_id:
        return jsonify({"error": "Username and employee ID required"}), 400
    
    with SessionLocal() as session:
        employee = session.query(Employee).filter_by(username=username).first()

        if not employee:
            return jsonify({"error": "No user found"}), 404
        
        if employee.emp_id != emp_id:
            return jsonify({"error": "Wrong employee ID"}), 401
        
        payload = {
            "emp_id": employee.emp_id,
            "username": employee.username,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
        }

        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

        return jsonify({
            "message": f"Welcome {username}!!",
            "emp_id": employee.emp_id,
            "token": token
        }), 200