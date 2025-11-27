from employee_dao import EmployeeDAO
from salary_dao import SalaryDAO
from tax_dao import TaxDAO
from attendance_dao import AttendanceDAO
from financial_dao import FinancialDAO
import re

# DAO instances
emp_dao = EmployeeDAO()
sal_dao = SalaryDAO()
tax_dao = TaxDAO()
att_dao = AttendanceDAO()
fin_dao = FinancialDAO()

# Validation helpers
def validate_email(email):
    return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email)

def validate_phone(phone):
    return re.match(r'^\d{10}$', phone)

# Menus
def main_menu():
    while True:
        print("\nPayXpert - Main Menu")
        print("1. Employee Management")
        print("2. Salary/Payroll Management")
        print("3. Tax Records")
        print("4. Attendance Tracking")
        print("5. Financial Records")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            employee_menu()
        elif choice == '2':
            salary_menu()
        elif choice == '3':
            tax_menu()
        elif choice == '4':
            attendance_menu()
        elif choice == '5':
            financial_menu()
        elif choice == '6':
            print("Exiting PayXpert...")
            break
        else:
            print("Invalid choice. Try again.")

def employee_menu():
    print("\nEmployee Management")
    print("1. Add Employee")
    print("2. View Employee")
    print("3. Delete Employee")
    choice = input("Enter your choice: ")

    if choice == '1':
        emp_id = input("Employee ID: ")
        first = input("First Name: ")
        last = input("Last Name: ")
        dob = input("Date of Birth (YYYY-MM-DD): ")
        gender = input("Gender: ")
        email = input("Email: ")
        phone = input("Phone Number: ")
        address = input("Address: ")
        position = input("Position: ")
        join_date = input("Joining Date (YYYY-MM-DD): ")

        if not validate_email(email):
            print("Invalid email format.")
            return
        if not validate_phone(phone):
            print("Phone number must be 10 digits.")
            return

        emp_dao.add_employee((emp_id, first, last, dob, gender, email, phone, address, position, join_date))
        print("Employee added successfully.")

    elif choice == '2':
        emp_id = input("Enter Employee ID to view: ")
        emp = emp_dao.get_employee(emp_id)
        if emp:
            print("\n--- Employee Record ---")
            print(f"Employee ID     : {emp[0]}")
            print(f"Name            : {emp[1]} {emp[2]}")
            print(f"Date of Birth   : {emp[3]}")
            print(f"Gender          : {emp[4]}")
            print(f"Email           : {emp[5]}")
            print(f"Phone Number    : {emp[6]}")
            print(f"Address         : {emp[7]}")
            print(f"Position        : {emp[8]}")
            print(f"Joining Date    : {emp[9]}")
        else:
            print("Employee not found.")

    elif choice == '3':
        emp_id = input("Enter Employee ID to delete: ")
        emp_dao.delete_employee(emp_id)
        print("Employee deleted.")

def salary_menu():
    print("\nSalary Management")
    print("1. Add Salary Record")
    print("2. View Salary by Employee")
    choice = input("Enter your choice: ")

    if choice == '1':
        payroll_id = input("Payroll ID: ")
        emp_id = input("Employee ID: ")
        start_date = input("Pay Period Start Date (YYYY-MM-DD): ")
        end_date = input("Pay Period End Date (YYYY-MM-DD): ")
        basic = float(input("Basic Salary: "))
        overtime = float(input("Overtime Pay: "))
        deductions = float(input("Deductions: "))

        sal_dao.add_salary((payroll_id, emp_id, start_date, end_date, basic, overtime, deductions))
        print("Salary record added.")

    elif choice == '2':
        emp_id = input("Enter Employee ID: ")
        records = sal_dao.get_salary_by_employee(emp_id)
        if not records:
            print("No salary records found.")
        else:
            for r in records:
                print("\n--- Salary Record ---")
                print(f"Payroll ID           : {r[0]}")
                print(f"Employee ID          : {r[1]}")
                print(f"Pay Period Start     : {r[2]}")
                print(f"Pay Period End       : {r[3]}")
                print(f"Basic Salary         : ₹{float(r[4]):,.2f}")
                print(f"Overtime Pay         : ₹{float(r[5]):,.2f}")
                print(f"Deductions           : ₹{float(r[6]):,.2f}")
                print(f"Net Pay              : ₹{float(r[7]):,.2f}")

def tax_menu():
    print("\nTax Records")
    print("1. Add Tax Record")
    print("2. View Tax by Employee")
    choice = input("Enter your choice: ")

    if choice == '1':
        tax_id = input("Tax ID: ")
        emp_id = input("Employee ID: ")
        year = int(input("Tax Year: "))
        income = float(input("Taxable Income: "))
        amount = float(input("Tax Amount: "))

        tax_dao.add_tax((tax_id, emp_id, year, income, amount))
        print("Tax record added.")

    elif choice == '2':
        emp_id = input("Enter Employee ID: ")
        records = tax_dao.get_tax_by_employee(emp_id)
        if not records:
            print("No tax records found.")
        else:
            for r in records:
                print("\n--- Tax Record ---")
                print(f"Tax ID              : {r[0]}")
                print(f"Employee ID         : {r[1]}")
                print(f"Tax Year            : {r[2]}")
                print(f"Taxable Income      : ₹{float(r[3]):,.2f}")
                print(f"Tax Amount          : ₹{float(r[4]):,.2f}")

def attendance_menu():
    print("\nAttendance Tracking")
    print("1. Record Attendance")
    print("2. View Attendance by Employee")
    choice = input("Enter your choice: ")

    if choice == '1':
        att_id = input("Attendance ID: ")
        emp_id = input("Employee ID: ")
        date = input("Attendance Date (YYYY-MM-DD): ")
        status = input("Status (Present/Absent/Leave): ")

        att_dao.add_attendance((att_id, emp_id, date, status))
        print("Attendance recorded.")

    elif choice == '2':
        emp_id = input("Enter Employee ID: ")
        records = att_dao.get_attendance_by_employee(emp_id)
        if not records:
            print("No attendance records found.")
        else:
            for r in records:
                print("\n--- Attendance Record ---")
                print(f"Attendance ID       : {r[0]}")
                print(f"Employee ID         : {r[1]}")
                print(f"Date                : {r[2]}")
                print(f"Status              : {r[3]}")

def financial_menu():
    print("\nFinancial Records")
    print("1. Add Financial Record")
    print("2. View Records by Employee")
    choice = input("Enter your choice: ")

    if choice == '1':
        record_id = input("Record ID: ")
        emp_id = input("Employee ID: ")
        date = input("Record Date (YYYY-MM-DD): ")
        desc = input("Description: ")
        amount = float(input("Amount: "))
        rtype = input("Record Type (Income/Expense/Tax): ")

        fin_dao.add_record((record_id, emp_id, date, desc, amount, rtype))
        print("Financial record added.")

    elif choice == '2':
        emp_id = input("Enter Employee ID: ")
        records = fin_dao.get_records_by_employee(emp_id)
        if not records:
            print("No financial records found.")
        else:
            for r in records:
                print("\n--- Financial Record ---")
                print(f"Record ID           : {r[0]}")
                print(f"Employee ID         : {r[1]}")
                print(f"Date                : {r[2]}")
                print(f"Description         : {r[3]}")
                print(f"Amount              : ₹{float(r[4]):,.2f}")
                print(f"Record Type         : {r[5]}")

main_menu()