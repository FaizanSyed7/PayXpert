from db_utils import get_connection

class SalaryDAO:
    def add_salary(self, salary):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Salary (payroll_id, employee_id, pay_period_start_date, pay_period_end_date, basic_salary, overtime_pay, deductions)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, salary)
        conn.commit()
        cursor.close()
        conn.close()

    def get_salary_by_employee(self, employee_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Salary WHERE employee_id = ?", (employee_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result