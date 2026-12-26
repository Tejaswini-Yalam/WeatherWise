# 🌦️ WeatherWise – Weather Prediction Using Machine Learning

## 📌 Project Overview

WeatherWise is a machine learning-based web application developed to predict weather conditions using historical weather data.

The application allows users to enter weather parameters such as precipitation, maximum temperature, minimum temperature, wind speed, and date. Based on these inputs, the machine learning model predicts the corresponding weather condition.

The project demonstrates the practical application of machine learning by combining a Python backend with an interactive web interface.

## 🎯 Objectives

- Develop a machine learning-based weather prediction system.
- Apply the Decision Tree algorithm to historical weather data.
- Integrate machine learning with a Flask web application.
- Create a user-friendly and interactive dashboard.
- Understand how historical weather patterns can be used for prediction.

## ✨ Features

- Interactive WeatherWise dashboard.
- Weather prediction using machine learning.
- Decision Tree classification algorithm.
- User input for weather parameters.
- Instant prediction results.
- Separate Python backend and frontend files.
- Historical weather dataset integration.
- Modern and responsive user interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend and machine learning |
| Flask | Web application framework |
| Pandas | Dataset handling |
| Decision Tree | Prediction algorithm |
| HTML | Frontend structure |
| CSS | Interface styling |
| JavaScript | Frontend functionality |
| CSV | Historical weather dataset |

## 🤖 Machine Learning Algorithm

WeatherWise uses the **Decision Tree algorithm**, a supervised machine learning algorithm.

The model learns decision rules from historical weather records and uses those rules to predict weather conditions based on user-provided inputs.

### Input Parameters

- Date
- Precipitation
- Maximum Temperature
- Minimum Temperature
- Wind Speed

### Prediction Output

The application displays the predicted weather condition based on the entered parameters.

## 📊 Dataset Description

The project uses a historical weather dataset stored in CSV format.

The dataset contains the following columns:

| Column | Description |
|---|---|
| date | Date of the weather record |
| precipitation | Amount of precipitation |
| temp_max | Maximum temperature |
| temp_min | Minimum temperature |
| wind | Wind speed |
| weather | Weather condition |

The dataset is required for building the machine learning model and generating predictions.

## 📁 Project Structure

- `weather.py` – Main Flask application.
- `calculation.py` – Machine learning model and prediction logic.
- `dataset.csv` – Historical weather dataset.
- `templates/` – HTML templates.
- `static/css/` – CSS stylesheets.
- `static/js/` – JavaScript files.
- `requirements.txt` – Python dependencies.

## ⚙️ Installation and Execution

Follow these steps to run the project locally.

### Prerequisites

- Python 3.9 or above
- Visual Studio Code
- Web browser

### Step 1: Clone the Repository

Clone the WeatherWise repository from GitHub and open the project folder in Visual Studio Code.

### Step 2: Create a Virtual Environment

Open the terminal in Visual Studio Code and create a virtual environment.

### Step 3: Install Dependencies

Install the required packages using the project's requirements file.

### Step 4: Run the Application

Start the Flask application using the Python interpreter.

### Step 5: Open in Browser

Open your browser and visit:

`http://127.0.0.1:5000`

The WeatherWise dashboard will appear, and you can start making weather predictions.

## 🔄 How the Application Works

1. The user opens the WeatherWise application.
2. The dashboard displays the weather prediction interface.
3. The user enters the required weather parameters.
4. The frontend sends the information to the Flask backend.
5. The machine learning model processes the input.
6. The application displays the predicted weather condition.

## ⚠️ Limitations

- Prediction results depend on the historical dataset.
- This project is designed for educational and demonstration purposes.
- It does not provide live weather forecasts.
- Prediction performance depends on the quality and quantity of available data.

## 🚀 Future Enhancements

- Improve prediction performance with larger datasets.
- Explore additional machine learning algorithms.
- Add more weather analytics and visualizations.
- Include model evaluation metrics.
- Enhance the dashboard with additional features.

## 🎓 Conclusion

WeatherWise demonstrates how machine learning can be integrated into a web application to predict weather conditions using historical data.

It combines data processing, machine learning, backend development, and frontend technologies to create an interactive weather prediction system.

---

**Project:** WeatherWise  
**Category:** Machine Learning / Web Application  
**Algorithm:** Decision Tree  
**Backend:** Python and Flask