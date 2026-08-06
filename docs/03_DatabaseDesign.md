**Database Design**

**BankPulse**

**1\. Overview**

The MVP uses SQLite as the primary database.

The database stores customer information, customer activity, and AI prediction results. The schema is kept simple to focus on the core functionality of the application.

**2\. Entity Relationship Diagram**

customers

│

├───────────────────┐

│                   │

▼                   ▼

customer_activity predictions

- One customer can have multiple activity records.
- Each customer has one latest prediction.

**3\. Tables**

**customers**

Stores customer profile and banking information.

| **Column**            | **Type**     | **Description**                |
| --------------------- | ------------ | ------------------------------ |
| c_id                  | Integer (PK) | Customer ID                    |
| full_name             | String       | Customer Name                  |
| age                   | Integer      | Customer Age                   |
| gender                | String       | Male / Female                  |
| email                 | String       | Email Address                  |
| phone                 | String       | Phone Number                   |
| branch                | String       | Branch Name                    |
| relationship_manager  | String       | RM Name                        |
| account_type          | String       | Savings / Current              |
| relationship_duration | Integer      | Years with Bank                |
| business_value        | Float        | Estimated customer value       |
| salary_credits        | Float        | Average monthly salary credits |
| fd_maturity_days      | Integer      | Days until FD maturity         |
| complaint_count       | Integer      | Total complaints               |
| last_transaction_days | Integer      | Days since last transaction    |
| last_login_days       | Integer      | Days since last login          |
| created_at            | DateTime     | Record creation time           |

**customer_activity**

Stores customer activity history.

| **Column**    | **Type**     | **Description**                     |
| ------------- | ------------ | ----------------------------------- |
| ca_id         | Integer (PK) | Activity ID                         |
| c_id          | Integer (FK) | Customer ID                         |
| activity_type | String       | Transaction, Login, Complaint, Call |
| description   | String       | Activity description                |
| activity_date | DateTime     | Activity timestamp                  |

**predictions**

Stores AI-generated predictions and insights.

| **Column**        | **Type**     | **Description**                  |
| ----------------- | ------------ | -------------------------------- |
| pred_id           | Integer (PK) | Prediction ID                    |
| c_id              | Integer (FK) | Customer ID                      |
| priority_score    | Float        | Predicted priority score (0-100) |
| customer_health   | String       | Healthy, Watch, Critical         |
| churn_risk        | Float        | Churn probability (%)            |
| dormancy_risk     | Float        | Dormancy probability (%)         |
| confidence        | Float        | Model confidence (%)             |
| next_best_action  | String       | Suggested action for RM          |
| ai_explanation    | Text         | Reason behind the prediction     |
| potential_revenue | Float        | Estimated revenue opportunity    |
| predicted_at      | DateTime     | Prediction timestamp             |

**4\. Relationships**

**customers → customer_activity**

- One customer can have multiple activity records.
- Each activity record belongs to one customer.

**customers → predictions**

- One customer has one latest prediction.
- Each prediction belongs to one customer.

**5\. Database Design Decisions**

- SQLite is used for quick local development.
- Customer information, activity, and AI predictions are stored separately to keep the database organized.
- Foreign keys maintain relationships between tables.
- The schema is intentionally lightweight for the MVP while remaining easy to extend later.

**6\. Future Scope**

The database can be extended with additional tables such as:

- products
- customer_notes
- appointments
- interactions
- notifications
- branches
- reports

These are excluded from the MVP to keep the project focused on customer prioritization and AI recommendations.