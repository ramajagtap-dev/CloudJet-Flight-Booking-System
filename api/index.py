import os
from flask import Flask, render_template, request, jsonify
import mysql.connector

# 1. Vercel ke liye HTML Templates folder ka sahi rasta set karna
base_dir = os.path.dirname(os.path.dirname(__file__))
template_dir = os.path.join(base_dir, 'templates')

app = Flask(__name__, template_folder=template_dir)

# Database Connection Helper (Vercel Fallback ke saath)
def get_db_connection():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="flightbookingsystem",
            port=3307  # Custom port for XAMPP
        )
    except Exception as e:
        # Agar Vercel cloud par localhost nahi mila, toh None return karega
        print(f"Database connection failed: {e}")
        return None

# Sample Flight Data (FallBack) jab Vercel par Cloud DB na ho
MOCK_FLIGHTS = [
    {"Flight_Number": "CJ-101", "Airline_Name": "CloudJet Eco", "Departure_Time": "06:00 AM", "Price": 5500.00, "Origin": "DEL", "Destination": "BOM"},
    {"Flight_Number": "CJ-102", "Airline_Name": "CloudJet Prime", "Departure_Time": "14:30 PM", "Price": 4800.00, "Origin": "DEL", "Destination": "BOM"},
    {"Flight_Number": "CJ-201", "Airline_Name": "CloudJet Express", "Departure_Time": "09:15 AM", "Price": 6200.00, "Origin": "BOM", "Destination": "DEL"},
    {"Flight_Number": "CJ-305", "Airline_Name": "CloudJet Connect", "Departure_Time": "18:45 PM", "Price": 3900.00, "Origin": "CCU", "Destination": "DEL"}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_flights():
    # User inputs ko extract aur clean karna
    source = request.form.get('from', '').strip().upper()
    destination = request.form.get('to', '').strip().upper()
    cabin_class = request.form.get('class', 'Economy')
    
    available_flights = []
    conn = get_db_connection()
    
    # CASE 1: Agar Local MySQL Connected hai (XAMPP)
    if conn is not None and conn.is_connected():
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT f.Flight_Number, f.Airline_Name, f.Departure_Time, f.Price 
                FROM Flight f
                JOIN Route r ON f.Route_ID = r.Route_ID
                WHERE r.Origin_Airport = %s AND r.Destination_Airport = %s
            """
            cursor.execute(query, (source, destination))
            available_flights = cursor.fetchall()
            cursor.close()
            conn.close()
        except Exception as err:
            print(f"Query error: {err}")
            conn.close()
            
    # CASE 2: Vercel Cloud Runtime (Agar Local DB connect nahi ho paaya)
    if not available_flights:
        # Mock data se search filter lagana taaki live demo crash na ho
        available_flights = [
            {
                "Flight_Number": f["Flight_Number"],
                "Airline_Name": f["Airline_Name"],
                "Departure_Time": f["Departure_Time"],
                "Price": f["Price"]
            }
            for f in MOCK_FLIGHTS 
            if f["Origin"] == source and f["Destination"] == destination
        ]
    
    # Business Class Pricing Engine Adjustment
    if cabin_class == "Business":
        for flight in available_flights:
            flight['Price'] = round(float(flight['Price']) * 1.85, 2)
            
    return render_template('results.html', flights=available_flights)

# Vercel Serverless Gateway handler
if __name__ == '__main__':
    app.run(debug=True)