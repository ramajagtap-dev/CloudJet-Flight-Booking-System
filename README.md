# ✈️ CloudJet Flight Booking System

A full-stack flight booking and management system built using **Flask and MySQL**.

CloudJet manages flight schedules, airport data, and route mapping using a structured relational database with a modern and responsive UI.

---

## 🚀 Features

- 🔍 Flight Search System: Search and filter available flights  
- 🛫 Airport & Route Management: Manage airports and flight routes  
- 💺 Seat Allocation System: Basic seat booking workflow  
- 🎨 Modern UI: Glassmorphism-based responsive design  
- 🗄️ Relational Database: Structured MySQL schema with proper relationships  

---

## 🧠 Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript  
- **Backend:** Flask (Python)  
- **Database:** MySQL (XAMPP / phpMyAdmin)  
- **Server:** Apache (XAMPP)

---

## 🗄️ Database Structure

### 📍 airport
Stores airport details  
- Primary Key: `airport_code` (e.g., DEL, BOM)  
- Fields: name, city, country  

---

### 📍 route
Defines travel paths between airports  
- Primary Key: `route_id`  
- Foreign Keys:  
  - origin_airport → airport.airport_code  
  - destination_airport → airport.airport_code  
- Fields: distance_km  

---

### 📍 flight
Stores flight schedule and pricing  
- Primary Key: `flight_id`  
- Foreign Key: route_id  
- Fields: flight_number, airline_name, departure_time, arrival_time, price  

---

## ⚙️ Installation Guide

### 1️⃣ Clone Repository
```bash id="clone2"
git clone https://github.com/ramajagtap-dev/CloudJet-Flight-Booking-System.git
cd CloudJet-Flight-Booking-System

2️⃣ Start XAMPP Server
- Open XAMPP Control Panel  
- Start Apache  
- Start MySQL  

---

3️⃣ Database Setup
- Open phpMyAdmin  
- Create database: cloudjet  
- Import schema.sql file  

---

4️⃣ Install Dependencies
pip install flask mysql-connector-python

---

5️⃣ Run Project
python app.py

---

6️⃣ Open in Browser
http://localhost:5000
