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
