**Software Requirements Specification (SRS)**

**BankPulse**

**1\. Introduction**

BankPulse is an AI-powered Relationship Manager Copilot that helps bank Relationship Managers prioritize customers, identify opportunities, and make better business decisions using machine learning and business rules.

The system provides customer insights through a modern dashboard and does not require authentication in the MVP.

**2\. User**

**Relationship Manager**

The Relationship Manager can:

- View dashboard summary
- View AI Morning Brief
- Search customers
- Filter and sort customers
- View customer details
- View AI recommendations
- View opportunities
- Export reports

**3\. Functional Requirements**

**3.1 Dashboard**

The dashboard should display:

- Good Morning section
- AI Morning Brief
- KPI cards
- Priority Customers
- Portfolio Health
- Charts
- Recent AI Recommendations

**3.2 Customers**

The customer page should allow the user to:

- Search customers
- Filter customers
- Sort customers
- View customer table
- Open customer details drawer

**3.3 Customer Details**

When a customer is selected, the system should display:

- Customer Profile
- Priority Score
- Business Value
- Customer Health
- Dormancy Risk
- Churn Risk
- AI Explanation
- Confidence Score
- Next Best Action
- Potential Revenue
- Recent Activity Timeline
- Generate Call Script button

**3.4 Opportunities**

The system should provide filtered customer lists based on:

- High Priority
- High Value
- Dormant Customers
- Cross-Sell Opportunities
- Churn Risk

**3.5 Reports**

The reports page should provide:

- Portfolio Summary
- Customer Statistics
- Export CSV
- Export PDF

**4\. Machine Learning Requirements**

The ML module should:

- Predict Priority Score
- Predict Customer Health
- Generate Prediction Confidence

The model will use customer activity and profile data as input.

Business rules will generate recommendations based on the prediction results.

**5\. Non-Functional Requirements**

**Performance**

- Dashboard should load within 2 seconds.
- Customer search should return results quickly.
- API responses should be under 500 ms for the MVP.

**Usability**

- Clean enterprise interface
- Responsive layout
- Consistent navigation
- Easy-to-read charts

**Maintainability**

- Modular frontend
- Modular backend
- REST API architecture
- Reusable components
- Clean folder structure

**6\. Assumptions**

- Single Relationship Manager
- Local SQLite database
- Sample banking dataset
- No authentication
- No external banking APIs

**7\. Constraints**

- SQLite is used for MVP only.
- Predictions are generated using a pre-trained model.
- Recommendations are generated using business rules.
- Sample data is used instead of live banking data.