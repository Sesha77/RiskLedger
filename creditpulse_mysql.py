
import mysql.connector
import getpass


def get_db_connection():

    print("Connecting to CreditPulse MySQL database...")

    password = getpass.getpass(
        "Enter CreditPulse database password: "
    )

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="creditpulse_user",
        password=password,
        database="creditpulse_db"
    )

    return connection


if __name__ == "__main__":

    connection = None
    cursor = None

    try:
        connection = get_db_connection()

        print("\nCreditPulse MySQL connection successful!")

        cursor = connection.cursor()

        cursor.execute("SELECT DATABASE()")
        database = cursor.fetchone()

        print("Connected Database:", database[0])

        cursor.execute("SHOW TABLES")

        print("\nAvailable CreditPulse tables:")

        for table in cursor.fetchall():
            print("-", table[0])

        print("\nConnection test completed successfully!")

    except mysql.connector.Error as error:
        print("\nDatabase connection failed:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None and connection.is_connected():
            connection.close()
            print("\nMySQL connection closed.")
