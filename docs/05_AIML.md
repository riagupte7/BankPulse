**AI & ML Pipeline**

**BankPulse**

**1\. Overview**

BankPulse uses a combination of Machine Learning and Business Rules to help Relationship Managers identify customers who need immediate attention.

The Machine Learning model predicts the customer's priority score, while the Business Rule Engine converts those predictions into meaningful recommendations.

**2\. Workflow**

Customer Data

│

▼

Data Preprocessing

│

▼

Feature Engineering

│

▼

Random Forest Model

│

▼

Priority Score

│

▼

Business Rule Engine

│

▼

Customer Insights & Recommendations

**3\. Dataset**

The project uses the Kaggle Banking Customer Churn Dataset.

Additional fields are generated to simulate a real banking environment.

Additional fields include:

- Last Transaction Days
- Last Login Days
- Salary Credits
- FD Maturity Days
- Complaint Count
- Relationship Duration
- Business Value
- Relationship Manager
- Branch

**4\. Features Used**

The model uses the following features:

- Age
- Account Type
- Relationship Duration
- Salary Credits
- Business Value
- Complaint Count
- Last Transaction Days
- Last Login Days
- FD Maturity Days

These features are used to calculate the customer's Priority Score.

**5\. Machine Learning Model**

Algorithm:

- Random Forest Regressor

Why Random Forest?

- Handles structured data well.
- Works with both numerical and categorical features.
- Requires minimal preprocessing.
- Reduces overfitting by combining multiple decision trees.
- Provides feature importance for explainability.

**6\. Prediction Output**

The model generates:

- Priority Score (0-100)
- Prediction Confidence

Example:

| **Output**     | **Value** |
| -------------- | --------- |
| Priority Score | 91        |
| Confidence     | 96%       |

**7\. Business Rule Engine**

The prediction result is passed to a Business Rule Engine.

The engine evaluates customer conditions and generates recommendations.

Example Rules:

| **Condition**                      | **Recommendation**           |
| ---------------------------------- | ---------------------------- |
| Last transaction > 30 days         | Contact customer today       |
| FD maturity within 7 days          | Offer FD renewal             |
| Complaint count > 2                | Resolve pending issues       |
| High business value + low activity | Schedule relationship review |
| High churn risk                    | Immediate follow-up required |

**8\. AI Explanation**

Each recommendation includes a short explanation so the Relationship Manager understands why the customer was prioritized.

Example:

Priority Score: 91

Reason:

- No transactions in the last 45 days
- High business value
- Fixed Deposit matures in 5 days

Recommendation:

Contact the customer today and discuss FD renewal.

**9\. Future Improvements**

Future versions may include:

- XGBoost
- Real-time model retraining
- SHAP Explainability
- LLM-generated personalized call scripts
- Live banking data integration
- Personalized product recommendations