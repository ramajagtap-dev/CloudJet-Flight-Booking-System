# ✈️ CloudJet Flight Booking System

A full-stack flight booking and management system built using **Flask and MySQL**.  
CloudJet is designed to manage flight schedules, airport data, and route mapping through a clean relational database structure with a modern glassmorphism UI.

---

## 🚀 Features

- 🔍 Flight search and booking system  
- 🛫 Airport and route management  
- 💺 Dynamic flight scheduling  
- 💰 Basic pricing structure support  
- 🎨 Modern glassmorphism UI design  
- 🗄️ MySQL relational database integration  
- ⚡ Lightweight Flask backend API  

---

## 🧠 Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript (Glassmorphism UI)  
- **Backend:** Flask (Python)  
- **Database:** MySQL (phpMyAdmin / XAMPP)  
- **Server:** Apache (XAMPP)

---

## 🗄️ Database Structure

### 📍 airport
Stores airport information  
- Primary Key: `airport_code`  
- Fields: name, city, country  

---

### 📍 route
Manages flight paths  
- Source → Destination mapping  
- Distance tracking  

---

### 📍 flight
Handles flight details  
- Flight number  
- Schedule  
- Pricing  
- Airline info  

---

## ⚙️ Installation Guide

### 1️⃣ Clone the repository
```bash id="r8qk1a"
git clone <your-repo-url>
cd cloudjet-flight-booking-system
