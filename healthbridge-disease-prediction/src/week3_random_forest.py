import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("healthbridge-disease-prediction/data/p105_symptom_disease.csv")

# Separate features and target
X = df.drop(columns=["disease", "patient_id"])
y = df["disease"]

# Convert categorical columns into numerical format
X = pd.get_dummies(X, drop_first=True)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# Train Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)

model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("\n===== HealthBridge Random Forest Model =====")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Disease categories:", y.nunique())
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
