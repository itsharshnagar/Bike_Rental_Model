
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Bike Rental Prediction",
    page_icon="🚲",
    layout="centered"
)

# Application title
st.title("🚲 Bike Rental Prediction")
st.write("Predict the number of bike rentals based on weather and time conditions.")

# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/predict"

st.divider()

# Input section
st.subheader("Enter Prediction Details")

hour = st.slider("Hour of the day", 0, 23, 10)

temperature_c = st.number_input(
    "Temperature (°C)",
    min_value=-10.0,
    max_value=50.0,
    value=25.0
)

humidity_pct = st.slider(
    "Humidity (%)",
    min_value=0,
    max_value=100,
    value=60
)

windspeed_kmh = st.number_input(
    "Windspeed (km/h)",
    min_value=0.0,
    max_value=100.0,
    value=12.0
)

season = st.selectbox(
    "Season",
    options=[1, 2, 3, 4],
    format_func=lambda x: {
        1: "Spring",
        2: "Summer",
        3: "Autumn",
        4: "Winter"
    }[x]
)

weather = st.selectbox(
    "Weather",
    options=[1, 2, 3, 4],
    format_func=lambda x: {
        1: "Clear",
        2: "Mist",
        3: "Light Rain",
        4: "Heavy Rain"
    }[x]
)

weekday = st.selectbox(
    "Day of the week",
    options=[0, 1, 2, 3, 4, 5, 6],
    format_func=lambda x: [
        "Sunday", "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday"
    ][x]
)

holiday = st.selectbox(
    "Is it a holiday?",
    options=[0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No"
)

workingday = st.selectbox(
    "Is it a working day?",
    options=[0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No"
)

st.divider()

# Prediction button
if st.button("Predict Bike Rentals", key="bike_prediction_button"):

    # Prepare input data
    payload = {
        "hour": hour,
        "temperature_c": temperature_c,
        "humidity_pct": humidity_pct,
        "windspeed_kmh": windspeed_kmh,
        "season": season,
        "weather": weather,
        "weekday": weekday,
        "holiday": holiday,
        "workingday": workingday
    }

    try:
        # Send data to FastAPI backend
        response = requests.post(
            API_URL,
            json=payload,
            timeout=10
        )

        if response.ok:

            result = response.json()

            st.success("Prediction completed!")

            # Support either API response key
            prediction = result.get(
                "predicted_bike_rentals",
                result.get("Predicted Bike Rentals")
            )

            if prediction is not None:
                st.metric(
                    label="Estimated Bike Rentals",
                    value=prediction
                )
            else:
                st.error(f"Unexpected API response: {result}")

        else:
            st.error(f"API Error: {response.text}")

    except requests.exceptions.ConnectionError:
        st.error(
            "Cannot connect to FastAPI. "
            "Please start your backend server."
        )

    except requests.exceptions.RequestException as e:
        st.error(f"Request failed: {e}")

st.divider()

st.caption("Bike Rental Prediction System | Machine Learning Project")
