document.addEventListener("DOMContentLoaded", function () {

    // Get HTML elements using their actual IDs
    const form = document.getElementById("prediction-form");

    const dateInput = document.getElementById("date");
    const precipitationInput = document.getElementById("precipitation");
    const windInput = document.getElementById("wind");
    const maxTempInput = document.getElementById("temp_max");
    const minTempInput = document.getElementById("temp_min");

    const resultIcon = document.getElementById("resultIcon");
    const weatherResult = document.getElementById("weatherResult");
    const resultDescription = document.getElementById("resultDescription");
    const predictionStatus = document.getElementById("predictionStatus");

    const predictButton = document.getElementById("predictButton");

    // Check whether the form exists
    if (!form) {
        console.error("Form not found. Expected ID: prediction-form");
        return;
    }

    // Display today's date
    const currentDate = document.getElementById("currentDate");

    if (currentDate) {
        currentDate.textContent = new Date().toLocaleDateString(
            "en-IN",
            {
                day: "numeric",
                month: "long",
                year: "numeric"
            }
        );
    }

    // Set today's date as the default input date
    if (dateInput && !dateInput.value) {
        dateInput.value = new Date().toISOString().split("T")[0];
    }

    // Weather chart
    let weatherChart = null;

    const chartCanvas = document.getElementById("weatherChart");

    if (chartCanvas && typeof Chart !== "undefined") {

        weatherChart = new Chart(chartCanvas, {
            type: "bar",

            data: {
                labels: [
                    "Precipitation",
                    "Maximum Temperature",
                    "Minimum Temperature",
                    "Wind Speed"
                ],

                datasets: [{
                    label: "Weather Parameters",
                    data: [0, 0, 0, 0],
                    borderWidth: 1,
                    borderRadius: 8
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        display: false
                    }
                },

                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    // Update dashboard values
    function updateDashboard(data) {

        document.getElementById("precipDisplay").innerHTML =
            `${data.precipitation} <small>mm</small>`;

        document.getElementById("maxDisplay").innerHTML =
            `${data.temp_max} <small>°C</small>`;

        document.getElementById("minDisplay").innerHTML =
            `${data.temp_min} <small>°C</small>`;

        document.getElementById("windDisplay").innerHTML =
            `${data.wind} <small>km/h</small>`;

        // Update chart without affecting prediction
        if (weatherChart) {
            weatherChart.data.datasets[0].data = [
                data.precipitation,
                data.temp_max,
                data.temp_min,
                data.wind
            ];

            weatherChart.update();
        }
    }

    // Select weather icon
    function getWeatherIcon(weather) {

        const condition = weather.toLowerCase();

        if (condition.includes("rain")) {
            return "🌧️";
        }

        if (condition.includes("sun")) {
            return "☀️";
        }

        if (condition.includes("cloud")) {
            return "☁️";
        }

        if (condition.includes("snow")) {
            return "❄️";
        }

        if (condition.includes("fog")) {
            return "🌫️";
        }

        if (condition.includes("drizzle")) {
            return "🌦️";
        }

        return "🌤️";
    }

    // Prediction form submission
    form.addEventListener("submit", async function (event) {

        event.preventDefault();

        const data = {
            date: dateInput.value,
            precipitation: Number(precipitationInput.value),
            wind: Number(windInput.value),
            temp_max: Number(maxTempInput.value),
            temp_min: Number(minTempInput.value)
        };

        // Validate inputs
        if (
            !data.date ||
            precipitationInput.value === "" ||
            windInput.value === "" ||
            maxTempInput.value === "" ||
            minTempInput.value === ""
        ) {
            resultDescription.textContent =
                "Please fill in all weather details.";

            predictionStatus.textContent = "Invalid input";
            return;
        }

        if (
            !Number.isFinite(data.precipitation) ||
            !Number.isFinite(data.wind) ||
            !Number.isFinite(data.temp_max) ||
            !Number.isFinite(data.temp_min) ||
            data.precipitation < 0 ||
            data.wind < 0
        ) {
            resultDescription.textContent =
                "Please enter valid weather measurements.";

            predictionStatus.textContent = "Invalid input";
            return;
        }

        if (data.temp_min > data.temp_max) {
            resultDescription.textContent =
                "Minimum temperature cannot be greater than maximum temperature.";

            predictionStatus.textContent = "Invalid input";
            return;
        }

        // Show loading status
        predictButton.disabled = true;
        predictButton.innerHTML = "⏳ Predicting...";

        weatherResult.textContent = "Processing...";
        resultDescription.textContent =
            "Analyzing weather parameters using the prediction model.";

        predictionStatus.textContent = "Processing";

        try {

            // Send input data to Flask backend
            const response = await fetch("/predict", {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (!response.ok || result.success === false) {
                throw new Error(
                    result.error || result.message || "Prediction failed."
                );
            }

            // Get prediction returned by Python
            const prediction =
                result.prediction ||
                result.weather ||
                result.result;

            if (!prediction) {
                throw new Error("The server did not return a prediction.");
            }

            // Display prediction
            weatherResult.textContent = prediction;

            resultIcon.textContent = getWeatherIcon(prediction);

            resultDescription.textContent =
                `Weather prediction completed for ${data.date}.`;

            predictionStatus.textContent = "Successful";

            // Update dashboard and chart
            updateDashboard(data);

        } catch (error) {

            console.error("Prediction error:", error);

            weatherResult.textContent = "Error";

            resultIcon.textContent = "⚠️";

            resultDescription.textContent =
                error.message || "Unable to connect to the prediction server.";

            predictionStatus.textContent = "Failed";

        } finally {

            predictButton.disabled = false;

            predictButton.innerHTML =
                "<span>✦</span> Predict Weather";
        }

    });

    console.log("WeatherWise JavaScript loaded successfully.");

});