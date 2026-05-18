# ✈️ CloudJet Flight Booking System

A full-stack flight booking and management system built using Flask and MySQL.  
CloudJet is designed to manage flight schedules, airport data, and route mapping through a clean relational database structure with a modern glassmorphism UI.

---

## 🚀 Features

- 🔍 **Flight Search Matrix:** Advanced query sorting system for checking live flight availability.
- 🛫 **Terminal Node Control:** Dynamic management for airports and operational routes.
- 💺 **Dynamic Seat Allocation:** Interactive UI modal overlay framework for real-time seat assignment transactions.
- 🎨 **Glassmorphism UI:** Modern high-contrast color tones and responsive enterprise layouts.
- 🗄️ **Relational Database Integrity:** Robust foreign key constraints mapping ensuring structured telemetry.

---

## 🧠 Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript (Glassmorphism Core UI)  
- **Backend:** Flask (Python Server Framework)  
- **Database:** MySQL (Relational Schema Layer on Network Port `3307`)  
- **Server Environment:** Apache (XAMPP Control Panel)

---

## 🗄️ Relational Database Structure

The underlying backend infrastructure maps transactional dependencies across highly normalized relational layers:

### 📍 airport (Operational Terminals)
- **Primary Key:** `Airport_Code` (e.g., 'DEL', 'BOM')  
- **Fields:** `Airport_Name`, `City`, `Country`

### 📍 route (Geographical Paths)
- **Primary Key:** `Route_ID` (Auto-Increment Integer Framework)  
- **Foreign Keys:** - `Origin_Airport` ➔ Maps to `airport.Airport_Code`
  - `Destination_Airport` ➔ Maps to `airport.Airport_Code`
- **Fields:** `Distance_KM`

### 📍 flight (Schedule & Inventory Data)
- **Primary Key:** `Flight_ID` (Auto-Increment)  
- **Foreign Key:** `Route_ID` ➔ Maps to `route.Route_ID`  
- **Fields:** `Flight_Number` (e.g., 'AI-805'), `Airline_Name`, `Departure_Time`, `Arrival_Time`, `Price`

---

## ⚙️ Installation Guide

### 1️⃣ Clone the repository
```bash
git clone [https://github.com/ramajagtap-dev/CloudJet-Flight-Booking-System.git](https://github.com/ramajagtap-dev/CloudJet-Flight-Booking-System.git)
cd CloudJet-Flight-Booking-System
