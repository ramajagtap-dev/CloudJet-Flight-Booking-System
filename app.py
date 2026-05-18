from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# Core Micro-Connector configurations to direct queries toward MySQL Engine safely
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="flightbookingsystem",
        port=3307  # Custom configuration port matching XAMPP update
    )

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_flights():
    # Enforce atomic data constraints on raw user strings
    source = request.form.get('from', '').strip().upper()
    destination = request.form.get('to', '').strip().upper()
    cabin_class = request.form.get('class', 'Economy')
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Optimized sub-millisecond execution query string
    query = """
        SELECT f.Flight_Number, f.Airline_Name, f.Departure_Time, f.Price 
        FROM Flight f
        JOIN Route r ON f.Route_ID = r.Route_ID
        WHERE r.Origin_Airport = %s AND r.Destination_Airport = %s
    """
    cursor.execute(query, (source, destination))
    available_flights = cursor.fetchall()
    
    # Algorithmic Pricing Engine adjustment based on selected schema constraints
    if cabin_class == "Business":
        for flight in available_flights:
            flight['Price'] = round(float(flight['Price']) * 1.85, 2)
            
    cursor.close()
    conn.close()
    
    return render_template('results.html', flights=available_flights)

if __name__ == '__main__':
    app.run(debug=True)