from db_utils import get_connection

class AttendanceDAO:
    def add_attendance(self, attendance):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Attendance (attendance_id, employee_id, attendance_date, status)
            VALUES (?, ?, ?, ?)
        """, attendance)
        conn.commit()
        cursor.close()
        conn.close()

    def get_attendance_by_employee(self, employee_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Attendance WHERE employee_id = ?", (employee_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result