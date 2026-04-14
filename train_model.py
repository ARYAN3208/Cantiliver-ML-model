import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Load dataset
df = pd.read_csv("data/cantilever_dataset.csv")

X = df[["Length", "Load", "Young_Modulus", "Moment_of_Inertia"]]
y = df["Deflection"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
mse = mean_squared_error(y_test, predictions)

print("Model trained successfully!")
print("MSE:", mse)

# Save model
joblib.dump(model, "models/model.pkl")

print("Model saved in models/model.pkl")