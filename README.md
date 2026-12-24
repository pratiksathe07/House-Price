# Mumbai House Price Prediction

A machine learning project that estimates property prices in Mumbai using a Multiple Linear Regression model. The project includes:

- A Flask web application for entering property details and viewing predictions
- A FastAPI REST API with automatic interactive documentation
- A training script for rebuilding the model from CSV data

## Live Demo

The deployed application is available at:

**<https://house-price-prediction-iesg.onrender.com/>**

> **Note:** The training and test data are synthetic. Predictions are for demonstration purposes and should not be treated as real-world property valuations.

## Features

The model uses eight property and location features:

| Feature | Description | Example |
|---|---|---:|
| `square_feet` | Built-up area in square feet | 2000 |
| `no_of_rooms` | Number of rooms | 3 |
| `no_of_floors` | Number of floors | 2 |
| `age` | Property age in years | 5 |
| `distance_from_airport` | Distance from the airport in km | 12 |
| `distance_from_railwaystation` | Distance from the nearest railway station in km | 4 |
| `distance_from_nearest_NH` | Distance from the nearest national highway in km | 2 |
| `parking_slots_area` | Parking area in square feet | 300 |

## Project Structure

```text
house_price/
|-- app.py                              # Flask web application
|-- main.py                             # FastAPI REST API
|-- train_model.py                      # Model training and evaluation
|-- mumbai_house_price_model.pkl        # Saved Linear Regression model
|-- train.csv                           # Training dataset
|-- test.csv                            # Test dataset
|-- requirements.txt                    # Python dependencies
|-- templates/
|   `-- index.html                      # Flask web interface
|-- .gitignore
`-- README.md
```

## Requirements

- Python 3.9 or newer
- `pip`

## Installation

Clone or download the project, open a terminal in the project directory, and create a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell prevents activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Run the Flask Web Application

```powershell
python app.py
```

Open <http://127.0.0.1:5000> in a browser.

## Run the FastAPI REST API

```powershell
uvicorn main:app --reload
```

- API root: <http://127.0.0.1:8000>
- Interactive Swagger UI: <http://127.0.0.1:8000/docs>
- Alternative ReDoc documentation: <http://127.0.0.1:8000/redoc>

### Example Prediction Request

Send a `POST` request to `/predict`:

```powershell
$body = @{
    square_feet = 2000
    no_of_rooms = 3
    no_of_floors = 2
    age = 5
    distance_from_airport = 12
    distance_from_railwaystation = 4
    distance_from_nearest_NH = 2
    parking_slots_area = 300
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/predict" -ContentType "application/json" -Body $body
```

Example response:

```json
{
  "predicted_price_inr": 75800000.0,
  "predicted_price_crores": 7.58
}
```

The exact prediction depends on the current saved model.

## Train the Model

The training script loads `train.csv` and `test.csv`, trains a scikit-learn `LinearRegression` model, evaluates it, and saves the model to `mumbai_house_price_model.pkl`.

```powershell
python train_model.py
```

On the included datasets:

- Training rows: 8,000
- Test rows: 2,000
- R2 score: `0.9455`
- Mean Absolute Error: approximately `₹52.72 lakh`

The model and prediction applications expect the CSV features in the order listed above.

## Run with Gunicorn

For a production-style Flask process on Linux or macOS:

```bash
gunicorn app:app --bind 0.0.0.0:5000
```

Use an appropriate production FastAPI process manager or ASGI server configuration when deploying the API.

## Important

This project demonstrates a regression workflow and web/API deployment. It does not include live market data, neighborhood-specific valuation rules, property condition, amenities, legal status, or other factors that affect real estate prices.
