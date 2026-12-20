# HealthBridge – Model Architecture

## 1. Project Objective

Develop a machine learning-based symptom checker that predicts possible diseases based on user-selected symptoms.

The system will use machine learning algorithms to analyse symptom data and identify possible disease categories.

## 2. Proposed Workflow

1. User enters or selects symptoms.
2. System converts symptoms into machine-readable features.
3. Machine learning model processes the symptom data.
4. Model predicts a possible disease category.
5. SHAP explains which symptoms influenced the prediction.
6. FastAPI provides the prediction through an API.
7. Streamlit displays the results to the user.

## 3. Proposed Technology Stack

- Python – Programming language
- Pandas and NumPy – Data processing
- Scikit-learn – Machine learning
- Decision Tree – Candidate classification model
- Random Forest – Candidate classification model
- SHAP – Model explainability
- FastAPI – Backend API
- Uvicorn – API server
- Streamlit – User interface
- Matplotlib and Seaborn – Data visualization

## 4. Model Evaluation Metrics

The following metrics will be used to evaluate the machine learning models:

- Accuracy
- Precision
- Recall
- Macro F1-score
- Confusion Matrix

## 5. Model Selection

We will initially evaluate Decision Tree and Random Forest classifiers.

The final model will be selected after examining the actual HealthBridge dataset and comparing the evaluation results.

## 6. Evaluation Strategy

- Split the dataset into training and testing sets.
- Use stratified splitting where appropriate to maintain disease class proportions.
- Train and evaluate Decision Tree and Random Forest models.
- Compare model performance using accuracy, precision, recall and macro F1-score.
- Use a confusion matrix to identify classification errors.
- Apply SHAP to understand the contribution of symptoms to model predictions.

The evaluation results will help determine the most suitable model for the project.

## 7. Explainable AI

SHAP (SHapley Additive exPlanations) will be used to understand how individual symptoms contribute to the model's predictions.

The explanation will help users understand which input symptoms influenced a prediction.

## 8. Backend and Frontend Architecture

### Backend – FastAPI

- Develop API endpoints for disease prediction.
- Accept symptom inputs from users.
- Process inputs and return prediction results.
- Provide API documentation.

### Frontend – Streamlit

- Create a simple and user-friendly interface.
- Allow users to select or enter symptoms.
- Display predicted disease categories.
- Display SHAP-based explanations.

## 9. Project Structure

```text
healthbridge-disease-prediction/
│
├── data/
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── src/
│   ├── data_preprocessing.py
│   ├── data_validation.py
│   └── pipeline_test.py
│
├── models/
├── api/
├── app/
│
├── README.md
├── requirements.txt
├── research_notes.md
└── architecture.md
```

## 10. Important Note

This architecture is a preliminary proposal. It may be updated after dataset inspection, experimentation and model evaluation.

The application is an educational prototype and is not a medical diagnostic system. It is not intended to replace professional medical advice, diagnosis or treatment.
