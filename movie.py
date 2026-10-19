class Movie:

    def __init__(self, movie_id, title, language, genre, duration, price, available_seats):
        self.movie_id = movie_id
        self.title = title
        self.language = language
        self.genre = genre
        self.duration = duration
        self.price = price
        self.available_seats = available_seats

    def display_details(self):
        print("Movie ID:", self.movie_id)
        print("Title:", self.title)
        print("Language:", self.language)
        print("Genre:", self.genre)
        print("Duration:", self.duration, "minutes")
        print("Ticket Price: ₹", self.price)
        print("Available Seats:", self.available_seats)


if __name__ == "__main__":
    movie1 = Movie(1, "Pushpa", "Telugu", "Action", 180, 200, 50)
    movie1.display_details()