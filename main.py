from movie_manager import MovieManager
from booking_manager import BookingManager

def main():
    movie_manager = MovieManager()
    booking_manager = BookingManager()
    while True:
        print("\n================================")
        print("   MOVIE TICKET BOOKING SYSTEM")
        print("================================")
        print("1. View Movies")
        print("2. Book Tickets")
        print("3. View Bookings")
        print("4. Cancel Booking")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            movie_manager.view_movies()

        elif choice == "2":
            booking_manager.book_tickets()

        elif choice == "3":
            booking_manager.view_bookings()

        elif choice == "4":
            booking_manager.cancel_booking()

        elif choice == "5":
            print("Thank you for using Movie Ticket Booking System!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
