from database import Database
from movie import Movie

class MovieManager:

    def __init__(self):
        self.db = Database()

    def view_movies(self):
        connection = self.db.connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM movies")
        movies = cursor.fetchall()

        for row in movies:
            movie = Movie(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6]
            )

            print("-------------------------")
            movie.display_details()

        cursor.close()
        connection.close()

if __name__ == "__main__":
    manager = MovieManager()
    manager.view_movies()
