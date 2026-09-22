# Initializes and updates the table
import sqlite3

def initialize():

    # Connecting to the database
    connection = sqlite3.connect('./Python/Major Projects/Banking App/accounts.db')
    cursor = connection.cursor()

    # Resets the database
    # cursor.execute("DROP TABLE accounts")

    # Create the table
    cursor.execute("CREATE TABLE IF NOT EXISTS accounts (id integer primary key, Name text, Balance real)")

    # Commit the changes and end the connection
    connection.commit()
    connection.close()


initialize()
