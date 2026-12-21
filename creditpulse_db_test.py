
import mysql.connector
from getpass import getpass

print("Starting CreditPulse MySQL connection test...")

# Enter the password created for creditpulse_user
db_password = getpass("Enter CreditPulse database password: ")

try:
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="creditpulse_user",
        password=db_password,
        database="creditpulse_db"
    )

    if connection.is_connected():
        print("\nCreditPulse connected to MySQL successfully!")

        cursor = connection.cursor()

        # Verify database
        cursor.execute("SELECT DATABASE()")
        print("Connected Database:", cursor.fetchone()[0])

        # Display available tables
        cursor.execute("SHOW TABLES")

        print("\nCreditPulse Database Tables:")
        for table in cursor.fetchall():
            print("-", table[0])

        cursor.close()
        connection.close()

        print("\nMySQL connection closed successfully.")

except mysql.connector.Error as error:
    print("\nMySQL connection failed:", error)
