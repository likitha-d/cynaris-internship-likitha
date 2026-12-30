import streamlit as st
import pandas as pd
import shap
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

st.set_page_config(
    page_title="HealthBridge Symptom Checker", page_icon="🏥", layout="wide"
)

st.title("HealthBridge AI Disease Prediction")
st.write("Educational prototype for symptom-based disease prediction.")

st.warning(
    "This is an educational prototype only. "
    "It is not a medical diagnostic system. "
    "Do not use its predictions for medical decisions."
)


@st.cache_resource
def load_model():
    data_path = "healthbridge-disease-prediction/data/p105_symptom_disease.csv"
    df = pd.read_csv(data_path)

    X = df.drop(columns=["disease", "patient_id"])
    X = pd.get_dummies(X, columns=["sex"], dtype=int)
    y = df["disease"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    return model, X.columns.tolist(), df


model, feature_columns, dataset = load_model()

st.subheader("Enter your details")

age = st.number_input("Age", min_value=1, max_value=100, value=25)

sex = st.selectbox("Sex", ["Male", "Female"])

st.subheader("Select symptoms")

symptom_columns = [
    col for col in feature_columns if col not in ["age", "sex_Female", "sex_Male"]
]

selected_symptoms = st.multiselect("Choose the symptoms", symptom_columns)

if st.button("Predict Disease"):
    input_data = {col: 0 for col in feature_columns}

    input_data["age"] = age

    if "sex_" + sex in input_data:
        input_data["sex_" + sex] = 1

    for symptom in selected_symptoms:
        input_data[symptom] = 1

    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)[0]

    st.subheader("Prediction Result")
    st.success(f"Predicted disease category: {prediction}")

    st.subheader("Model Explanation")

    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(input_df)

    class_index = list(model.classes_).index(prediction)

    if isinstance(shap_values, list):
        values = shap_values[class_index][0]
    else:
        values = shap_values[0, :, class_index]

    explanation = pd.DataFrame(
        {"Symptom / Feature": feature_columns, "SHAP Contribution": values}
    )

    explanation["Absolute Contribution"] = explanation["SHAP Contribution"].abs()

    explanation = explanation.sort_values(
        "Absolute Contribution", ascending=False
    ).head(10)

    st.bar_chart(explanation.set_index("Symptom / Feature")["SHAP Contribution"])

    st.caption(
        "SHAP values show how features influence this model's prediction. "
        "They do not establish a medical cause."
    )
