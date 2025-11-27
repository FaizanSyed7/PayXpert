from db_utils import get_connection

class TaxDAO:
    def add_tax(self, tax):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Tax (tax_id, employee_id, tax_year, taxable_income, tax_amount)
            VALUES (?, ?, ?, ?, ?)
        """, tax)
        conn.commit()
        cursor.close()
        conn.close()

    def get_tax_by_employee(self, employee_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Tax WHERE employee_id = ?", (employee_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result