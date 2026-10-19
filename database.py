import mysql.connector

class Database:

    def connect(self):
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Charitha@123",
            database="movieticketdb",
            port=3307
        )

        return connection
    
if __name__ == "__main__":
    db = Database()
    connection = db.connect()

    print("Database connected successfully!!")

    connection.close()