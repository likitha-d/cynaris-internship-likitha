# Week 1 – Research Notes

## Project: HealthBridge Disease Prediction & Symptom Checker

### Research 1: Disease Prediction from Symptoms

**GitHub:** https://github.com/anujdutt9/disease-prediction-from-symptoms

- Explores Naive Bayes, Decision Tree, Random Forest and Gradient Boosting.
- Uses symptoms as input features.
- Predicts a disease as the output.
- Useful for understanding different classification algorithms.
- Explores four algorithms: Naive Bayes, Decision Tree, Random Forest and Gradient Boosting.
- Uses two different symptom-disease dataset sources.

### Research 2: Symptom-Based Disease Prediction

**GitHub:** https://github.com/Valentinetemi/disease-prediction-ml

- Uses Decision Tree and Random Forest.
- Converts symptoms into binary features (0 or 1).
- Demonstrates multi-class disease prediction.
- Useful for understanding symptom preprocessing.
- Uses 4,920 records and predicts 41 disease categories.
- Converts symptoms into 132 binary features.

### Research 3: Explainable AI for Healthcare

**Research paper:** Model-agnostic explainable artificial intelligence tools for severity prediction and symptom analysis on Indian COVID-19 data (2023).

**Link:** https://pmc.ncbi.nlm.nih.gov/articles/PMC10726049/

- Explores SHAP and LIME for explaining model predictions.
- Compares machine learning approaches.
- Shows why explainability matters in healthcare.
- Useful for planning SHAP explanations in our project.
- Authors: Athira Nambiar, Harikrishnaa S and Sharanprasath S.
- Published on 4 December 2023.
- Studies SHAP and LIME for explaining COVID-19 severity predictions using Indian patient data.

## Initial Research Conclusion

The research suggests that symptom-based disease prediction can be approached as a multi-class classification problem.

Based on the initial research, we can investigate Decision Tree and Random Forest as baseline machine learning models. SHAP can be used to explain which symptoms influence the model's predictions.

The final model selection will depend on the actual HealthBridge dataset, preprocessing results and evaluation metrics.

**Note:** This project is an educational prototype, not a medical diagnostic system. It is not intended to replace professional medical advice or diagnosis.
