# HealthBridge Week 3 – Baseline Model Report

## 1. Project Overview

HealthBridge is an educational prototype for symptom-based disease prediction. It is not a medical diagnostic system.

## 2. Dataset Overview

- Total records: 3,600
- Total columns: 44
- Disease categories: 30
- Missing values: 0
- Duplicate rows: 0

## 3. Data Validation

The dataset was successfully loaded and validated using Python and Pandas.

## 4. Baseline Model

- Algorithm: Decision Tree Classifier
- Training records: 2,880
- Testing records: 720
- Train-test split: 80:20
- Random state: 42

## 5. Evaluation Results

- Accuracy: 80.14%
- Macro Precision: 0.81
- Macro Recall: 0.80
- Macro F1-score: 0.80

## 6. Conclusion

The initial Decision Tree baseline achieved 80.14% accuracy across 30 disease categories. Further validation and model improvements will be performed before considering the model ready for the project acceptance criteria.

## 7. Patient ID Validation

- Total patient records: 3,600
- Unique patient IDs: 3,600
- Duplicate patient IDs: 0

Each record has a unique patient ID. Patient ID was excluded from model training to avoid using it as a prediction feature.

## 8. Feature Information

- Patient ID: Excluded from model training.
- Age: Included as an input feature.
- Sex: Converted into numerical format using one-hot encoding.
- Symptoms: Used as input features for prediction.
- Target column: disease.

The dataset contains patient information and symptom-based features for predicting 30 disease categories.

## 9. Random Forest Model Results

- Algorithm: Random Forest Classifier
- Number of trees: 100
- Training records: 2,880
- Testing records: 720
- Disease categories: 30
- Accuracy: 96.94%
- Macro Precision: 0.97
- Macro Recall: 0.97
- Macro F1-score: 0.97

The Random Forest model achieved higher initial test accuracy than the Decision Tree baseline.

Further validation is required before drawing conclusions about real-world performance.

## 6. SHAP Model Explainability

SHAP (SHapley Additive exPlanations) was used to understand
the feature contributions behind the Random Forest prediction.

- Predicted disease for the selected test sample: Anaemia
- Top 10 contributing features were identified.
- SHAP feature importance values were calculated.
- A bar chart was generated to visualize feature importance.

### SHAP Visualization

![SHAP Feature Importance](../healthbridge-disease-prediction/models/shap_feature_importance.png)

Note: This explanation describes the model's prediction
and is not medical evidence or a clinical diagnosis.

## 7. Pass/Fail Checklist – Covers 25+ Diseases

| No. | Validation Check                 | Expected Result                                   | Status             |
| --- | -------------------------------- | ------------------------------------------------- | ------------------ |
| 1   | Load the reference dataset       | Dataset loads successfully                        | PASS               |
| 2   | Count disease categories         | At least 25 diseases                              | PASS – 30 diseases |
| 3   | Check missing values             | No missing values                                 | PASS               |
| 4   | Check duplicate records          | No duplicate rows                                 | PASS               |
| 5   | Verify symptom features          | Symptom columns are available                     | PASS               |
| 6   | Train baseline model             | Model trains successfully                         | PASS               |
| 7   | Evaluate model                   | Accuracy, precision, recall and F1-score recorded | PASS               |
| 8   | Predict disease categories       | Model generates predictions                       | PASS               |
| 9   | Generate SHAP explanation        | Feature contributions generated                   | PASS               |
| 10  | Display predictions in Streamlit | Predictions displayed in the UI                   | PENDING            |

### Data and Inputs Required

- Reference dataset: p105_symptom_disease.csv
- Patient symptom inputs
- Disease labels
- Preprocessed feature data
- Trained machine learning model
- SHAP explanation output
- Streamlit user interface

### Conclusion

The current dataset contains 30 disease categories, meeting the requirement of covering at least 25 diseases. Dataset validation, preprocessing, baseline model evaluation and SHAP explainability have been implemented. Streamlit integration remains pending.

## 8. Streamlit Application Integration

A Streamlit-based user interface was developed for the HealthBridge disease prediction prototype.

The application allows users to:

- Enter age and sex.
- Select symptoms.
- Generate a predicted disease category.
- View SHAP-based feature contribution explanations.

### Testing Result

- Streamlit application launched successfully.
- User input was accepted successfully.
- Disease prediction was generated.
- SHAP explanation and feature contribution chart were displayed.

Status: PASSED

Note: This application is an educational prototype and not a medical diagnostic system.
