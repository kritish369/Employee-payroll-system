from abc import ABC, abstractmethod

# Global employees dictionary
employees = {}

class Admin:
    def __init__(self, admin_id, ad_name, ad_password, ad_phone_number):
        self.admin_id = admin_id
        self.name = ad_name
        self.password = ad_password
        self.phone_number = ad_phone_number
    
    def add_employee(self, employee):
        employees[employee.employee_id] = employee
        return f"Employee {employee.name} added successfully!"
    
    def delete_employee(self, employee_id):
        if employee_id in employees:
            employees.pop(employee_id)
            return f"Employee {employee_id} deleted successfully!"
        return "Employee not found"
    
    def set_salary(self, employee_id, salary):
        if employee_id in employees:
            employees[employee_id].salary = float(salary)
            return f"Salary updated to ${salary}"
        return "Employee not found"
    
    def set_hourly_rate(self, employee_id, hourly_rate):
        if employee_id in employees:
            employees[employee_id].hourly_rate = float(hourly_rate)
            return f"Hourly rate updated to ${hourly_rate}"
        return "Employee not found"
    
    def set_bonus(self, employee_id, bonus):
        if employee_id in employees:
            employees[employee_id].bonus = float(bonus)
            return f"Bonus updated to ${bonus}"
        return "Employee not found"
    
    def set_project_pay(self, employee_id, pay):
        if employee_id in employees:
            employees[employee_id].pay = float(pay)
            return f"Project pay updated to ${pay}"
        return "Employee not found"

class Employee(ABC):
    def __init__(self, employee_id, name, phone_number, age, department, role, email, salary, password):
        self.employee_id = employee_id
        self.name = name
        self.phone_number = phone_number
        self.age = age
        self.department = department
        self.role = role
        self.email = email
        self.salary = float(salary)
        self.password = password
        employees[employee_id] = self
    
    def display_info(self):
        return {
            'employee_id': self.employee_id,
            'name': self.name,
            'phone_number': self.phone_number,
            'age': self.age,
            'department': self.department,
            'role': self.role,
            'email': self.email
        }
    
    @abstractmethod
    def calculate_salary(self):
        return self.salary

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, phone_number, age, department, role, email, salary, bonus, password):
        super().__init__(employee_id, name, phone_number, age, department, role, email, salary, password)
        self.bonus = float(bonus)
        self.employee_type = "Full Time"
    
    def calculate_salary(self):
        return self.salary + self.bonus
    
    def display_info(self):
        info = super().display_info()
        info['employee_type'] = 'Full Time'
        info['bonus'] = self.bonus
        return info

class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, phone_number, age, department, role, email, salary, hourly_rate, hour, password):
        super().__init__(employee_id, name, phone_number, age, department, role, email, salary, password)
        self.hourly_rate = float(hourly_rate)
        self.hour = float(hour)
        self.employee_type = "Part Time"
    
    def calculate_salary(self):
        return self.hourly_rate * self.hour
    
    def display_info(self):
        info = super().display_info()
        info['employee_type'] = 'Part Time'
        info['hourly_rate'] = self.hourly_rate
        info['hours_worked'] = self.hour
        return info

class ContractEmployee(Employee):
    def __init__(self, employee_id, name, phone_number, age, department, role, email, salary, password):
        super().__init__(employee_id, name, phone_number, age, department, role, email, salary, password)
        self.employee_type = "Contract"
    
    def calculate_salary(self):
        return self.salary
    
    def display_info(self):
        info = super().display_info()
        info['employee_type'] = 'Contract'
        return info

class Payroll:
    def generate_report(self):
        report = []
        for emp_id in employees:
            emp = employees[emp_id]
            report.append({
                'employee_id': emp.employee_id,
                'name': emp.name,
                'department': emp.department,
                'role': emp.role,
                'employee_type': emp.employee_type,
                'salary': emp.calculate_salary(),
                'info': emp.display_info()
            })
        return report
