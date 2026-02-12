from app import mysql

# Helper function to get a cursor (Optional utility)
def get_cursor():
    return mysql.connection.cursor()