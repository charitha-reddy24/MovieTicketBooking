class Booking:


    def __init__(self, booking_id, customer_name, movie_id, number_of_tickets, total_price):
        self.booking_id = booking_id
        self.customer_name = customer_name
        self.movie_id = movie_id
        self.number_of_tickets = number_of_tickets
        self.total_price = total_price

    def display_booking(self):
        print("Booking ID:", self.booking_id)
        print("Customer Name:", self.customer_name)
        print("Movie ID:", self.movie_id)
        print("Number of Tickets:", self.number_of_tickets)
        print("Total Price: ₹", self.total_price)

