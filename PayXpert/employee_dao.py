from db_utils import get_connection

class EmployeeDAO:
    def add_employee(self, employee):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Employees (employee_id, first_name, last_name, date_of_birth, gender, email, phone_number, address, position, joining_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, employee)
        conn.commit()
        cursor.close()
        conn.close()

    def get_employee(self, employee_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Employees WHERE employee_id = ?", (employee_id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    def update_employee_email(self, employee_id, new_email):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Employees SET email = ? WHERE employee_id = ?", (new_email, employee_id))
        conn.commit()
        cursor.close()
        conn.close()

    def delete_employee(self, employee_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Employees WHERE employee_id = ?", (employee_id,))
        conn.commit()
        cursor.close()
        conn.close()
