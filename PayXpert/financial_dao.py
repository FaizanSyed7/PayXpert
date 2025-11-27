from db_utils import get_connection

class FinancialDAO:
    def add_record(self, record):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Financial_Record (record_id, employee_id, record_date, description, amount, record_type)
            VALUES (?, ?, ?, ?, ?, ?)
        """, record)
        conn.commit()
        cursor.close()
        conn.close()

    def get_records_by_employee(self, employee_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Financial_Record WHERE employee_id = ?", (employee_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result