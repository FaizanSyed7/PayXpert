from employee_dao import EmployeeDAO
from salary_dao import SalaryDAO
from tax_dao import TaxDAO
from attendance_dao import AttendanceDAO
from financial_dao import FinancialDAO

# Initialize DAO instances
emp_dao = EmployeeDAO()
sal_dao = SalaryDAO()
tax_dao = TaxDAO()
att_dao = AttendanceDAO()
fin_dao = FinancialDAO()

# Insert into Employee table
emp_dao.add_employee((
    'E001',                # employee_id
    'Faizan',              # first_name
    'Bahmani',             # last_name
    '1995-06-20',          # date_of_birth
    'Male',                # gender
    'faizan@example.com',  # email
    '9876543210',          # phone_number
    'Chennai',             # address
    'Software Engineer',   # position
    '2023-01-15'           # joining_date
))

# Insert into Salary table
sal_dao.add_salary((
    'P001',                # payroll_id
    'E001',                # employee_id
    '2025-11-01',          # pay_period_start_date
    '2025-11-30',          # pay_period_end_date
    60000.00,              # basic_salary
    5000.00,               # overtime_pay
    2000.00               # deductions
))

# Insert into Tax table
tax_dao.add_tax((
    'T001',                # tax_id
    'E001',                # employee_id
    2025,                  # tax_year
    720000.00,             # taxable_income
    72000.00               # tax_amount
))

# Insert into Attendance table
att_dao.add_attendance((
    'A001',                # attendance_id
    'E001',                # employee_id
    '2025-11-11',          # attendance_date
    'Present'              # status
))

# Insert into Financial_Record table
fin_dao.add_record((
    'F001',                # record_id
    'E001',                # employee_id
    '2025-11-11',          # record_date
    'Monthly salary credited',  # description
    63000.00,              # amount
    'Income'               # record_type
))

print("All records inserted successfully.")