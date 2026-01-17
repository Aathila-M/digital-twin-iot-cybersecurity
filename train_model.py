import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
import os

# Load dataset
data = pd.read_csv("dataset/iot_traffic.csv")

X = data.drop("label", axis=1)
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# 🔴 IMPORTANT: ensure model folder exists
os.makedirs("model", exist_ok=True)

pickle.dump(model, open("model/ids_model.pkl", "wb"))

print("✅ Model saved at model/ids_model.pkl")
