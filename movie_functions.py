from db import get_connection

def add_movie(name, time, price, total_seats):
    conn = get_connection()
    cur = conn.cursor()

    sql = """
    INSERT INTO movies (name, time, price, total_seats, available_seats)
    VALUES (%s, %s, %s, %s, %s)
    """
    values = (name, time, price, total_seats, total_seats)

    cur.execute(sql, values)
    conn.commit()
    conn.close()

    print("Movie added successfully!")

def book_ticket(movie_id, customer_name, seats_booked):
    conn = get_connection()
    cur = conn.cursor()

    # 1. Check available seats
    cur.execute("SELECT price, available_seats FROM movies WHERE movie_id = %s", (movie_id,))
    movie = cur.fetchone()

    if not movie:
        print("❌ Movie not found!")
        return

    price, available = movie

    if seats_booked > available:
        print("❌ Not enough seats!")
        return

    total_price = price * seats_booked
    new_available = available - seats_booked

    # 2. Insert into bookings table
    sql = """
    INSERT INTO bookings (movie_id, customer_name, seats_booked, total_price)
    VALUES (%s, %s, %s, %s)
    """
    values = (movie_id, customer_name, seats_booked, total_price)
    cur.execute(sql, values)

    # 3. Update available seats in movies
    cur.execute("""
        UPDATE movies SET available_seats = %s WHERE movie_id = %s
    """, (new_available, movie_id))

    conn.commit()
    conn.close()

    print("🎉 Ticket booked successfully!")
    print("Total Price:", total_price)
