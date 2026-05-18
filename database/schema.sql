-- Database banana aur use select karna
CREATE DATABASE IF NOT EXISTS FlightBookingSystem;
USE FlightBookingSystem;

-- 1. Airport Table
CREATE TABLE IF NOT EXISTS Airport (
    Airport_Code VARCHAR(10) PRIMARY KEY,
    Airport_Name VARCHAR(100) NOT NULL,
    City VARCHAR(50) NOT NULL,
    Country VARCHAR(50) NOT NULL
);

-- 2. Route Table
CREATE TABLE IF NOT EXISTS Route (
    Route_ID INT PRIMARY KEY AUTO_INCREMENT,
    Origin_Airport VARCHAR(10),
    Destination_Airport VARCHAR(10),
    Distance_KM INT,
    FOREIGN KEY (Origin_Airport) REFERENCES Airport(Airport_Code),
    FOREIGN KEY (Destination_Airport) REFERENCES Airport(Airport_Code)
);

-- 3. Flight Table
CREATE TABLE IF NOT EXISTS Flight (
    Flight_ID INT PRIMARY KEY AUTO_INCREMENT,
    Flight_Number VARCHAR(20) NOT NULL,
    Airline_Name VARCHAR(50) NOT NULL,
    Route_ID INT,
    Departure_Time DATETIME NOT NULL,
    Arrival_Time DATETIME NOT NULL,
    Price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (Route_ID) REFERENCES Route(Route_ID)
);

-- --- DUMMY DATA INSERT KARNA (Testing ke liye) ---
-- Airports insert karna
INSERT IGNORE INTO Airport VALUES ('DEL', 'Indira Gandhi International Airport', 'Delhi', 'India');
INSERT IGNORE INTO Airport VALUES ('BOM', 'Chhatrapati Shivaji Maharaj Airport', 'Mumbai', 'India');

-- Route insert karna (Delhi to Mumbai)
INSERT IGNORE INTO Route (Route_ID, Origin_Airport, Destination_Airport, Distance_KM) VALUES (1, 'DEL', 'BOM', 1150);

-- Flights insert karna
INSERT IGNORE INTO Flight (Flight_ID, Flight_Number, Airline_Name, Route_ID, Departure_Time, Arrival_Time, Price) 
VALUES (101, 'AI-805', 'Air India', 1, '2026-06-01 06:00:00', '2026-06-01 08:15:00', 5500.00);

INSERT IGNORE INTO Flight (Flight_ID, Flight_Number, Airline_Name, Route_ID, Departure_Time, Arrival_Time, Price) 
VALUES (102, '6E-2034', 'IndiGo', 1, '2026-06-01 14:30:00', '2026-06-01 16:45:00', 4800.00);