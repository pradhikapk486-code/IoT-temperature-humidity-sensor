let temperatureChart;


async function loadSensorData() {

    try {

        const response = await fetch("/data");

        const data = await response.json();

        if (data.length === 0) {
            console.log("No sensor data available.");
            return;
        }


        // ---------- LATEST READING ----------

        const latest = data[data.length - 1];

        document.getElementById("temperature-value").textContent =
            latest.temperature + "°C";

        document.getElementById("temperature-latest").textContent =
            latest.temperature + "°C";

        document.getElementById("humidity-value").textContent =
            latest.humidity + "%";

        document.getElementById("humidity-latest").textContent =
            latest.humidity + "%";

        document.getElementById("last-updated").textContent =
            latest.timestamp;


        // ---------- AVERAGE ----------

        let tempSum = 0;
        let humiditySum = 0;

        for (let reading of data) {

            tempSum += reading.temperature;
            humiditySum += reading.humidity;

        }

        const avgTemp = tempSum / data.length;
        const avgHumidity = humiditySum / data.length;

        document.getElementById("temperature-average").textContent =
            avgTemp.toFixed(1) + "°C";

        document.getElementById("humidity-average").textContent =
            avgHumidity.toFixed(1) + "%";


        // ---------- RECENT READINGS TABLE ----------

        const table = document.getElementById("sensor-table");

        table.innerHTML = "";

        for (
            let i = data.length - 1;
            i >= 0 && i >= data.length - 10;
            i--
        ) {

            table.innerHTML += `
                <tr>
                    <td>${data[i].temperature}°C</td>
                    <td>${data[i].humidity}%</td>
                    <td>${data[i].timestamp}</td>
                </tr>
            `;

        }


        // ---------- TEMPERATURE GRAPH ----------

        const labels = data.map(reading => reading.timestamp);

        const temperatures = data.map(reading => reading.temperature);

        const canvas = document.getElementById("temperature-chart");

        if (temperatureChart) {
            temperatureChart.destroy();
        }

        temperatureChart = new Chart(canvas, {

            type: "line",

            data: {
                labels: labels,

                datasets: [{
                    label: "Temperature (°C)",
                    data: temperatures,
                    borderWidth: 2,
                    tension: 0.3
                }]
            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                scales: {
                    y: {
                        title: {
                            display: true,
                            text: "Temperature (°C)"
                        }
                    },

                    x: {
                        title: {
                            display: true,
                            text: "Time"
                        }
                    }
                }

            }

        });


        console.log("Sensor data loaded successfully.");

    }

    catch (error) {

        console.log("Error loading sensor data:", error);

    }

}


loadSensorData();

setInterval(loadSensorData, 15000);