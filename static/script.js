function getLocation() {

    if (!navigator.geolocation) {
        document.getElementById("gpsResult").innerHTML =
            "<h3>Geolocation is not supported by your browser.</h3>";
        return;
    }

    navigator.geolocation.getCurrentPosition(

        function(position) {

            const lat = position.coords.latitude;
            const lon = position.coords.longitude;

            fetch("/gps", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    latitude: lat,
                    longitude: lon
                })

            })

            .then(response => response.json())

            .then(data => {

                // Change button
                const button = document.getElementById("gpsBtn");

                button.innerHTML = "✔ Location Retrieved";
                button.classList.remove("btn-success");
                button.classList.add("btn-primary");
                button.disabled = true;

                // Display GPS details
                document.getElementById("gpsResult").innerHTML = `

                <table class="table table-striped table-hover table-bordered">

                    <tr>
                        <th>Country</th>
                        <td>${data.country}</td>
                    </tr>

                    <tr>
                        <th>State</th>
                        <td>${data.state}</td>
                    </tr>

                    <tr>
                        <th>District</th>
                        <td>${data.district}</td>
                    </tr>

                    <tr>
                        <th>City</th>
                        <td>${data.city}</td>
                    </tr>

                    <tr>
                        <th>Latitude</th>
                        <td>${lat}</td>
                    </tr>

                    <tr>
                        <th>Longitude</th>
                        <td>${lon}</td>
                    </tr>

                    <tr>
                        <th>Address</th>
                        <td>${data.address}</td>
                    </tr>

                </table>

                `;

                // Refresh map
                const mapFrame = document.querySelector("iframe");

                if (mapFrame) {
                    mapFrame.src = "/map?" + new Date().getTime();
                }

            })

            .catch(error => {

                console.error(error);

                document.getElementById("gpsResult").innerHTML =
                    "<p style='color:red;'>Unable to fetch address information.</p>";

            });

        },

        function(error) {

            let message = "";

            switch(error.code) {

                case error.PERMISSION_DENIED:
                    message = "Location permission denied.";
                    break;

                case error.POSITION_UNAVAILABLE:
                    message = "Location information unavailable.";
                    break;

                case error.TIMEOUT:
                    message = "Request timed out.";
                    break;

                default:
                    message = "Unknown error occurred.";
            }

            document.getElementById("gpsResult").innerHTML =
                `<p style="color:red;">${message}</p>`;

        },

        {
            enableHighAccuracy: true,
            timeout: 10000,
            maximumAge: 0
        }

    );

}