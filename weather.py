from flask import Flask, render_template, request, jsonify
from datetime import datetime
import calculation

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "success": False,
                "error": "No input received. Please enter weather details."
            }), 400

        date = str(data.get("date", "")).strip()

        if not date:
            return jsonify({
                "success": False,
                "error": "Please select a date."
            }), 400

        datetime.strptime(date, "%Y-%m-%d")

        precipitation = float(data["precipitation"])
        temp_max = float(data["temp_max"])
        temp_min = float(data["temp_min"])
        wind = float(data["wind"])

        if precipitation < 0 or wind < 0:
            raise ValueError("Precipitation and wind cannot be negative.")

        if temp_min > temp_max:
            raise ValueError(
                "Minimum temperature cannot exceed maximum temperature."
            )

        inputs = [
            date,
            precipitation,
            temp_max,
            temp_min,
            wind
        ]

        prediction = calculation.process_inputs(inputs)

        return jsonify({
            "success": True,
            "prediction": str(prediction),
            "inputs": {
                "date": date,
                "precipitation": precipitation,
                "temp_max": temp_max,
                "temp_min": temp_min,
                "wind": wind
            }
        })

    except FileNotFoundError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500

    except Exception as error:
        app.logger.exception("Weather prediction error")

        return jsonify({
            "success": False,
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)