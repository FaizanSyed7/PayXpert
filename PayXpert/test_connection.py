from db_utils import get_connection

def test_connection():
    try:
        conn = get_connection()
        print("✅ Connected to SQL Server successfully!")
        conn.close()
    except Exception as e:
        print("❌ Connection failed:", e)
test_connection()
