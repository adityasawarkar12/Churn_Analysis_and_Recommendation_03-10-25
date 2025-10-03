# Customer Churn Analysis & Simple Recommendation Prototype

## Problem Understanding
The objective of this project is to analyze customer churn in a telecom dataset and provide actionable recommendations to reduce churn. The dataset contains customer demographics, service usage, and account details. Key goals include:
- Identify patterns leading to customer churn.
- Predict which customers are likely to churn using machine learning models.
- Suggest personalized offers based on customer usage patterns.

---

## Approach Taken
1. **Data Preprocessing & Feature Engineering**
   - Encoded categorical variables to numeric.
   - Created new features like `AvgMonthlyCharge` and `ContractBucket`.
   - Selected important numeric features based on correlation with `Churn`.

2. **Modeling**
   - Split data into training and testing sets.
   - Trained multiple models:
     - Logistic Regression
     - Random Forest
     - Gradient Boosting
     - XGBoost
   - Evaluated using Accuracy and Classification Report (Precision, Recall, F1-score).

3. **Recommendation Prototype**
   - Implemented a **rule-based recommendation function**:
     - Heavy data usage → "Upgrade to Unlimited Data Plan"
     - Long tenure + high churn probability → "Offer 10% loyalty discount"
     - Low usage → "Switch to Basic Plan to save cost"
   - Tested the function with 3 sample customer cases.


## Key Insights
- `TotalCharges`, `OnlineBackup`, `DeviceProtection`, `Dependents`, and `Contract` have moderate correlation with churn.
- Dataset is imbalanced (more non-churners than churners), leading to low recall for churners across all models.
- Tree-based models (Random Forest, Gradient Boosting, XGBoost) slightly outperform Logistic Regression for detecting churners, but still require oversampling/SMOTE to improve recall.

---

## Model Results & Recommendation Logic
**Best Model:** Random Forest  
- Accuracy: ~70%  
- Detects churners slightly better than other models, but recall remains low due to imbalance.

**Recommendation Prototype:**  
- Simple Python function based on usage patterns and churn probability.
- Offers:
  - High data → Upgrade to Unlimited Data Plan
  - Long tenure & likely churn → 10% loyalty discount
  - Low usage → Switch to Basic Plan to save cost
- Tested successfully with 3 example customers.

---

## How to Run
1. Save the script as `recommendation_prototype.py`.
2. Open terminal and navigate to the folder containing the file.
3. Run:
```bash
python recommendation_prototype.py
