# 🌍 Geolocation Tracker

A Flask-based web application that detects a user's geographical location using both their **Public IP Address** and **Browser GPS**, then displays the location on an interactive map.

This project was developed as part of my Python Development Internship (Task 3).

## 📌 Features

- 🌐 Fetch Public IP Address
- 📍 Detect IP-Based Location
- 📍 Detect Actual GPS Location
- 🗺 Display Location on an Interactive Folium Map
- 🏙 Reverse Geocoding (Latitude & Longitude → Address)
- 📊 Display:
  - Country
  - State
  - District
  - City
  - Latitude
  - Longitude
  - ZIP Code
  - ISP

## 🛠 Technologies Used

- Python
- Flask
- Requests
- Folium
- HTML5
- CSS3
- JavaScript
- OpenStreetMap (Nominatim API)
- IPify API
- IP-API

## 📂 Project Structure

Geolocation_Tracker/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   ├── index.html
│   └── location_map.html
│
├── app.py
├── requirements.txt
├── README.md
└── screenshots/

## ⚙ Installation

### 1. Clone the repository

bash
git clone https://github.com/Cherry0123456/Geolocation_Tracker.git

### 2. Install dependencies

```bash
pip install -r requirements.txt

### 3. Run the application

```bash
python app.py

## 🚀 How It Works

### Step 1
The application fetches the user's **Public IP Address** using the IPify API.

### Step 2
The IP address is sent to the IP-API service to retrieve:

- Country
- State
- City
- Latitude
- Longitude
- ZIP Code
- ISP

### Step 3
A Folium map is generated showing the detected IP location.

### Step 4
When the user clicks **Get My Actual Location**, the browser requests GPS permission.

### Step 5
The GPS coordinates are reverse geocoded using OpenStreetMap Nominatim to display the actual address.

### Step 6
The map is updated with both:

- 🔴 IP Location
- 🟢 GPS Location


## 🎯 Future Enhancements

- Distance calculation between IP and GPS locations
- Download location report as PDF
- Location history
- Weather information based on location
- Dark mode
- Live location updates
