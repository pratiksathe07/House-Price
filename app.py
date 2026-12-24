from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load your trained model
model = joblib.load("mumbai_house_price_model.pkl")

FEATURE_COLUMNS = [
    "square_feet",
    "no_of_rooms",
    "no_of_floors",
    "age",
    "distance_from_airport",
    "distance_from_railwaystation",
    "distance_from_nearest_NH",
    "parking_slots_area",
]


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    prediction_cr = None
    error = None

    if request.method == "POST":
        try:
            values = [int(request.form[col]) for col in FEATURE_COLUMNS]
            input_df = pd.DataFrame([values], columns=FEATURE_COLUMNS)
            pred = float(model.predict(input_df)[0])
            prediction = f"₹{pred:,.2f}"
            prediction_cr = f"₹{pred / 1e7:.2f} Cr"
        except Exception as e:
            error = f"Please enter valid whole numbers. ({e})"

    return render_template(
        "index.html",
        prediction=prediction,
        prediction_cr=prediction_cr,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)