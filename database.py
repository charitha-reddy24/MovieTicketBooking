import mysql.connector

class Database:
    def connect(self):
        connection = mysql.connector.connect(
            host="YOUR_HOST",
            user="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            database="YOUR_DATABASE",
            port=YOUR_PORT
        )
        return connection

if __name__ == "__main__":
    db = Database()
    connection = db.connect()

    print("Database connected successfully!!")

    connection.close()