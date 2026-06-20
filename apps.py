from flask import Flask, render_template, request, redirect, url_for, flash, session
from models import *
import sys

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-please-change-in-production'

# Create default admin
default_admin = Admin("100A", "Santosh", "Santosh@12345", "976236780")
 
# Create sample employees (for testing)


emp1 = FullTimeEmployee("1001", "Kritish Maharjan", "9761797662", "22", "IT", "Developer", "kritish@email.com", 100000, 50000, "pass123")
emp2 = PartTimeEmployee("1002", "Shruti", "9876543210", "21", "Consultancy", "Consultant", "shruti@email.com", 1000, 15, 400, "pass456")
emp3 = ContractEmployee("1003", "K", "1234567890", "21", "Science", "Scientist", "k@email.com", 1000000, "pass789")

# Home Route
@app.route('/')
def home():
    return render_template('index.html')

# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user_type = request.form.get('user_type')
        username = request.form.get('username')
        password = request.form.get('password')
        
        if user_type == 'admin':
            if username == default_admin.admin_id and password == default_admin.password:
                session['user_type'] = 'admin'
                session['username'] = username
                flash('Admin login successful!', 'success')
                return redirect(url_for('admin_dashboard'))
            else:
                flash('Invalid admin credentials!', 'danger')
        
        elif user_type == 'employee':
            if username in employees and employees[username].password == password:
                session['user_type'] = 'employee'
                session['username'] = username
                flash('Employee login successful!', 'success')
                return redirect(url_for('employee_dashboard'))
            else:
                flash('Invalid employee credentials!', 'danger')
        
    return render_template('login.html')

# Admin Dashboard
@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user_type' not in session or session['user_type'] != 'admin':
        flash('Please login as admin first!', 'warning')
        return redirect(url_for('login'))
    return render_template('admin_dashboard.html')

# View All Employees
@app.route('/admin/employees')
def view_employees():
    if 'user_type' not in session or session['user_type'] != 'admin':
        flash('Please login as admin first!', 'warning')
        return redirect(url_for('login'))
    
    employee_list = []
    for emp_id in employees:
        emp = employees[emp_id]
        employee_list.append({
            'id': emp.employee_id,
            'name': emp.name,
            'department': emp.department,
            'role': emp.role,
            'type': emp.employee_type,
            'salary': emp.calculate_salary()
        })
    return render_template('view_employees.html', employees=employee_list)

# Add Employee
@app.route('/admin/add_employee', methods=['GET', 'POST'])
def add_employee():
    if 'user_type' not in session or session['user_type'] != 'admin':
        flash('Please login as admin first!', 'warning')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        emp_id = request.form.get('employee_id')
        name = request.form.get('name')
        phone = request.form.get('phone_number')
        age = request.form.get('age')
        department = request.form.get('department')
        role = request.form.get('role')
        email = request.form.get('email')
        salary = request.form.get('salary')
        password = request.form.get('password')
        emp_type = request.form.get('employee_type')
        
        try:
            if emp_type == 'full_time':
                bonus = request.form.get('bonus')
                employee = FullTimeEmployee(emp_id, name, phone, age, department, role, email, salary, bonus, password)
            elif emp_type == 'part_time':
                hourly_rate = request.form.get('hourly_rate')
                hours = request.form.get('hours')
                employee = PartTimeEmployee(emp_id, name, phone, age, department, role, email, salary, hourly_rate, hours, password)
            elif emp_type == 'contract':
                employee = ContractEmployee(emp_id, name, phone, age, department, role, email, salary, password)
            
            flash(f'Employee {name} added successfully!', 'success')
            return redirect(url_for('view_employees'))
        except Exception as e:
            flash(f'Error adding employee: {str(e)}', 'danger')
    
    return render_template('add_employee.html')

# Delete Employee
@app.route('/admin/delete_employee/<employee_id>')
def delete_employee(employee_id):
    if 'user_type' not in session or session['user_type'] != 'admin':
        flash('Please login as admin first!', 'warning')
        return redirect(url_for('login'))
    
    result = default_admin.delete_employee(employee_id)
    flash(result, 'success' if 'successfully' in result else 'danger')
    return redirect(url_for('view_employees'))

# Update Employee Settings
@app.route('/admin/update_settings', methods=['GET', 'POST'])
def update_settings():
    if 'user_type' not in session or session['user_type'] != 'admin':
        flash('Please login as admin first!', 'warning')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        action = request.form.get('action')
        emp_id = request.form.get('employee_id')
        
        if emp_id not in employees:
            flash('Employee not found!', 'danger')
            return redirect(url_for('update_settings'))
        
        if action == 'salary':
            salary = request.form.get('salary')
            result = default_admin.set_salary(emp_id, salary)
        elif action == 'hourly_rate':
            rate = request.form.get('hourly_rate')
            result = default_admin.set_hourly_rate(emp_id, rate)
        elif action == 'bonus':
            bonus = request.form.get('bonus')
            result = default_admin.set_bonus(emp_id, bonus)
        elif action == 'project_pay':
            pay = request.form.get('project_pay')
            result = default_admin.set_project_pay(emp_id, pay)
        
        flash(result, 'success' if 'updated' in result else 'danger')
    
    return render_template('update_settings.html', employees=employees)

# Payroll Report
@app.route('/payroll_report')
def payroll_report():
    payroll = Payroll()
    report_data = payroll.generate_report()
    return render_template('payroll_report.html', report=report_data)

# Employee Dashboard
@app.route('/employee/dashboard')
def employee_dashboard():
    if 'user_type' not in session or session['user_type'] != 'employee':
        flash('Please login as employee first!', 'warning')
        return redirect(url_for('login'))
    
    emp_id = session['username']
    if emp_id in employees:
        emp = employees[emp_id]
        info = emp.display_info()
        salary = emp.calculate_salary()
        return render_template('employee_dashboard.html', employee=info, salary=salary)
    else:
        flash('Employee not found!', 'danger')
        return redirect(url_for('login'))

# Logout
@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'info')
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)