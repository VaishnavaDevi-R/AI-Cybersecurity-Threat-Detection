import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_parquet(r"C:\Users\11vai\Downloads\archive\DDoS-Friday-no-metadata.parquet")

# Data Cleaning
data = data.dropna()
data['Label'] = data['Label'].apply(lambda x: 0 if x == 'Benign' else 1)

# Features & Target
X = data.drop("Label", axis=1)
y = data["Label"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Model
model = RandomForestClassifier(n_estimators=50)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "models/cyber_model.pkl")
print("✅ Model saved successfully!")

# Sample Prediction
sample = X_test.iloc[0].values.reshape(1, -1)
prediction = model.predict(sample)

if prediction[0] == 1:
    print("⚠️ Threat Detected!")
else:
    print("✅ Normal Traffic")