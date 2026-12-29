# Movie Ticket Booking System

## Project Overview
The Movie Ticket Booking System is a console-based application developed using Python, Object-Oriented Programming (OOP), and MySQL.

This application allows users to manage movies and bookings. Users can add, view, and search movies, book tickets, check available seats, cancel bookings, and view booking details.

## Technologies Used
- Python
- MySQL
- mysql-connector-python
- Object-Oriented Programming (OOP)
- SQL

## Features
- Add new movies
- View all available movies
- Search movies
- Book movie tickets
- Check available seats
- Cancel ticket bookings
- View booking details
- Store movie and booking information in MySQL database

## Project Structure

```text
MovieTicketBooking/
│
├── main.py
├── movie.py
├── movie_manager.py
├── booking.py
├── booking_manager.py
├── database.py
└── .gitignore
```

## Database Details

**Database Name:** `movieticketdb`

**Database:** MySQL

**Port:** 3307

The database stores movie and booking information.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/charitha-reddy24/MovieTicketBooking.git
```

### 2. Navigate to the Project Folder

```bash
cd MovieTicketBooking
```

### 3. Install Required Package

```bash
pip install mysql-connector-python
```

### 4. Configure Database Connection

Open `database.py` and configure your local MySQL connection details.

Make sure your MySQL database and required tables are created before running the application.

**Important:** Do not upload actual database passwords or credentials to GitHub.

### 5. Run the Application

```bash
py main.py
```

## OOP Concepts Used

- **Classes and Objects:** Used to organize movies, customers, bookings, and database operations.
- **Encapsulation:** Organizes data and related methods within classes.
- **Methods:** Used to perform movie management and booking operations.

## Main Python Files

| File | Description |
|---|---|
| `main.py` | Main entry point of the application |
| `movie.py` | Movie class |
| `movie_manager.py` | Handles movie management operations |
| `booking.py` | Booking-related class |
| `booking_manager.py` | Handles booking operations |
| `database.py` | Manages MySQL database connectivity |

## Author

**Charitha Reddy**

GitHub: https://github.com/charitha-reddy24