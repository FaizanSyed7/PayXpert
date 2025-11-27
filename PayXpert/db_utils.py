import pyodbc
def get_connection():
    return pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=9790db559c4d551;'
        'DATABASE=PayXpertDB;'
        'Trusted_Connection=yes;'

    )