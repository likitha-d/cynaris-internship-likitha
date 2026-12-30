import matplotlib.pyplot as plt
import pandas as pd
import shap

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("healthbridge-disease-prediction/data/p105_symptom_disease.csv")

# Separate features and target
X = df.drop(columns=["disease", "patient_id"])
y = df["disease"]

# Encode categorical features
X = pd.get_dummies(X, drop_first=True)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# Train Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)

model.fit(X_train, y_train)

# Select one test record
sample = X_test.iloc[[0]]

# Predict disease category
prediction = model.predict(sample)[0]
class_index = list(model.classes_).index(prediction)

# Create SHAP explainer
explainer = shap.TreeExplainer(model)

# Calculate SHAP values
shap_values = explainer.shap_values(sample)

# Extract explanation for predicted class
if isinstance(shap_values, list):
    feature_values = shap_values[class_index][0]
else:
    values = shap_values.values if hasattr(shap_values, "values") else shap_values
    if values.ndim == 3:
        feature_values = values[0, :, class_index]
    else:
        feature_values = values[0]

# Display important features
importance = (
    pd.Series(feature_values, index=X.columns).abs().sort_values(ascending=False)
)

print("\n===== HealthBridge SHAP Explanation =====")
print("Predicted disease:", prediction)
print("\nTop contributing features:")
print(importance.head(10))

print("\nSHAP explanation generated successfully!")
# Create SHAP feature importance chart
top_features = importance.head(10).sort_values()

plt.figure(figsize=(10, 6))
plt.barh(top_features.index, top_features.values)

plt.xlabel("Absolute SHAP Value")
plt.ylabel("Features")
plt.title("HealthBridge - SHAP Feature Importance")

plt.tight_layout()
plt.savefig(
    "healthbridge-disease-prediction/models/shap_feature_importance.png", dpi=300
)

plt.show()

print("\nSHAP visualization saved successfully!")
