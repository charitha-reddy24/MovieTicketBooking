from database import Database
from booking import Booking
from movie_manager import MovieManager

class BookingManager:

    def __init__(self):
        self.db = Database()

    def book_tickets(self):
        customer_name = input("Enter your name: ").strip()

        if not customer_name:
            print("Customer name cannot be empty.")
            return

        try:
            movie_id = int(input("Enter Movie ID: "))
        except ValueError:
            print("Please enter a valid Movie ID.")
            return

        connection = self.db.connect()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "SELECT id FROM movies WHERE id = %s",
                (movie_id,)
            )

            movie = cursor.fetchone()

            if movie is None:
                print("Invalid Movie ID.")
                return

        finally:
            cursor.close()
            connection.close()

        try:
            number_of_tickets = int(input("Enter number of tickets: "))
        except ValueError:
            print("Please enter a valid number of tickets.")
            return

        if number_of_tickets <= 0:
            print("Number of tickets must be greater than zero.")
            return

        connection = self.db.connect()
        cursor = connection.cursor()

        try:
            connection.start_transaction()
            cursor.execute(
                "SELECT title, price, available_seats FROM movies WHERE id = %s FOR UPDATE",
                (movie_id,))
            movie = cursor.fetchone()

            if movie is None:
                print("Movie ID not found.")
                connection.rollback()
                return

            title, price, available_seats = movie

            if number_of_tickets > available_seats:
                print("Not enough seats available.")
                print("Available seats:", available_seats)
                connection.rollback()
                return

            total_price = price * number_of_tickets

            cursor.execute(
                """INSERT INTO bookings
                (customer_name, movie_id, number_of_tickets)
                VALUES (%s, %s, %s)""",
                (customer_name, movie_id, number_of_tickets)
            )
            booking_id = cursor.lastrowid

            cursor.execute(
                """UPDATE movies
                SET available_seats = available_seats - %s
                WHERE id = %s""",
                (number_of_tickets, movie_id)
            )

            connection.commit()

            booking = Booking(
                booking_id,
                customer_name,
                movie_id,
                number_of_tickets,
                total_price
            )

            print("\nBooking successful!")
            print("Movie:", title)
            booking.display_booking()

        except Exception as error:
                connection.rollback()
                print("Booking failed:", error)
        finally:
            cursor.close()
            connection.close()

    def view_bookings(self):
        connection = self.db.connect()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                b.id,
                b.customer_name,
                m.title,
                b.number_of_tickets,
                m.price * b.number_of_tickets AS total_price
            FROM bookings b
            JOIN movies m ON b.movie_id = m.id
        """)

        bookings = cursor.fetchall()

        if not bookings:
            print("No bookings found.")
        else:
            for booking in bookings:
                print("-------------------------")
                print("Booking ID:", booking[0])
                print("Customer Name:", booking[1])
                print("Movie:", booking[2])
                print("Number of Tickets:", booking[3])
                print("Total Price: ₹", booking[4])

        cursor.close()
        connection.close()

    def cancel_booking(self):
        try:
            booking_id = int(input("Enter Booking ID to cancel: "))
        except ValueError:
            print("Please enter a valid Booking ID.")
            return

        connection = self.db.connect()
        cursor = connection.cursor()

        try:
            connection.start_transaction()

            cursor.execute(
                "SELECT movie_id, number_of_tickets FROM bookings WHERE id = %s FOR UPDATE",
                (booking_id,)
            )

            booking = cursor.fetchone()

            if booking is None:
                print("Invalid Booking ID.")
                connection.rollback()
                return

            movie_id, number_of_tickets = booking

            cursor.execute(
                "UPDATE movies SET available_seats = available_seats + %s WHERE id = %s",
                (number_of_tickets, movie_id)
            )

            cursor.execute(
                "DELETE FROM bookings WHERE id = %s",
                (booking_id,)
            )

            connection.commit()
            print("Booking cancelled successfully!")

        except Exception as error:
            connection.rollback()
            print("Cancellation failed:", error)

        finally:
            cursor.close()
            connection.close()

if __name__ == "__main__":
    manager = BookingManager()
    movie_manager = MovieManager()
    movie_manager.view_movies()
    
    manager.book_tickets()
    #manager.view_bookings()
    #manager.cancel_booking()
