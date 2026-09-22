import sqlite3

# Initializes and updates the table
import sqlite3

def initialize():

    # Connecting to the database
    connection = sqlite3.connect('./Python/Major Projects/Pokedex/pokedex.db')
    cursor = connection.cursor()

    # Resets the database
    # cursor.execute("DROP TABLE accounts")

    # Create the table
    cursor.execute("CREATE TABLE IF NOT EXISTS Pokemon (ID integer primary key, Name text, Type1 text, Type 2, Height real, Weight real)")

    # Commit the changes and end the connection
    connection.commit()
    connection.close()


initialize()
