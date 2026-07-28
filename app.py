from flask import Flask, render_template, send_file, request, jsonify
import requests
import folium
import os

app = Flask(__name__)

MAP_FOLDER = "templates"
MAP_FILE = "location_map.html"


def get_public_ip():
    try:
        response = requests.get("https://api.ipify.org?format=json", timeout=5)
        response.raise_for_status()
        return response.json()["ip"]
    except:
        return None


def get_location(ip):
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
        response.raise_for_status()
        return response.json()
    except:
        return None


def generate_map(ip_lat, ip_lon, city, gps_lat=None, gps_lon=None):

    # Create map
    location_map = folium.Map(
        location=[ip_lat, ip_lon],
        zoom_start=7
    )

    # IP Marker
    folium.Marker(
        [ip_lat, ip_lon],
        popup=f"IP Location\n{city}",
        tooltip="IP Location",
        icon=folium.Icon(color="red", icon="info-sign")
    ).add_to(location_map)

    # GPS Marker
    if gps_lat is not None and gps_lon is not None:

        folium.Marker(
            [gps_lat, gps_lon],
            popup="Actual GPS Location",
            tooltip="GPS Location",
            icon=folium.Icon(color="green", icon="home")
        ).add_to(location_map)

        # Draw line between markers
        folium.PolyLine(
            locations=[
                [ip_lat, ip_lon],
                [gps_lat, gps_lon]
            ],
            color="blue",
            weight=4,
            opacity=0.8
        ).add_to(location_map)

        # Automatically zoom to include both markers
        location_map.fit_bounds([
            [ip_lat, ip_lon],
            [gps_lat, gps_lon]
        ])

    location_map.save(os.path.join(MAP_FOLDER, MAP_FILE))


@app.route("/")
def home():

    ip = get_public_ip()

    location = None

    if ip:
        location = get_location(ip)

        if location and location["status"] == "success":

            generate_map(
                location["lat"],
                location["lon"],
                location["city"]
            )

    return render_template(
        "index.html",
        ip=ip,
        location=location
    )
@app.route("/map")
def show_map():
    return send_file(os.path.join(MAP_FOLDER, MAP_FILE))

@app.route("/gps", methods=["POST"])
def gps():

    data = request.get_json()

    gps_lat = float(data["latitude"])
    gps_lon = float(data["longitude"])

    # Current IP Location
    ip = get_public_ip()
    location = get_location(ip)

    # Update map with both markers
    generate_map(
        location["lat"],
        location["lon"],
        location["city"],
        gps_lat,
        gps_lon
    )

    # Reverse Geocoding
    url = f"https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat={gps_lat}&lon={gps_lon}"

    headers = {
        "User-Agent": "GeolocationTracker/1.0"
    }

    response = requests.get(url, headers=headers)

    result = response.json()

    address = result.get("address", {})

    return jsonify({

        "country": address.get("country", "N/A"),

        "state": address.get("state", "N/A"),

        "district": address.get("state_district", "N/A"),

        "city":
            address.get("city")
            or address.get("town")
            or address.get("village")
            or "N/A",

        "address": result.get("display_name", "N/A")

    })

if __name__ == "__main__":
    app.run(debug=True)