
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Create sample house price data
data = {
    "Area": [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3200],
    "Bedrooms": [2, 2, 3, 3, 3, 4, 4, 4, 5, 5],
    "Price": [25, 30, 38, 45, 50, 55, 62, 70, 75, 80]
}

df = pd.DataFrame(data)

# Input and output
X = df[["Area", "Bedrooms"]]
y = df["Price"]

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict prices
predictions = model.predict(X_test)

print("House Price Prediction")
print("----------------------")
print("Actual Prices:", list(y_test))
print("Predicted Prices:", predictions)

print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Predict price for a new house
new_house = pd.DataFrame({"Area": [2000], "Bedrooms": [3]})
predicted_price = model.predict(new_house)

print("Predicted price for new house:", predicted_price[0], "Lakhs")

# Plot graph
plt.scatter(df["Area"], df["Price"])
plt.xlabel("House Area (sq. ft.)")
plt.ylabel("Price (Lakhs)")
plt.title("House Area vs Price")
plt.savefig("house_price_graph.png")
plt.show()
