import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error
import joblib

# Load train and test data
train_df = pd.read_csv("train.csv")
test_df = pd.read_csv("test.csv")

X_train = train_df.iloc[:, :-1]
y_train = train_df.iloc[:, -1]

X_test = test_df.iloc[:, :-1]
y_test = test_df.iloc[:, -1]

# Train Multiple Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate on test data
y_pred = model.predict(X_test)
print(f"R2 Score: {r2_score(y_test, y_pred):.4f}")
print(f"MAE: INR {mean_absolute_error(y_test, y_pred):,.2f}")

# Save the trained model
joblib.dump(model, "mumbai_house_price_model.pkl")
print("Saved model to mumbai_house_price_model.pkl")
