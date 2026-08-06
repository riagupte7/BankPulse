**API Specification**

**BankPulse**

**1\. Overview**

The frontend communicates with the backend using REST APIs.

All responses are returned in JSON format.

For the MVP, authentication is not required.

**Base URL**

<http://localhost:8000/api/v1>

**2\. Dashboard APIs**

**Get Dashboard Data**

**GET**

/dashboard

**Response**

Returns:

- AI Morning Brief
- KPI Cards
- Portfolio Health
- Charts
- Priority Customers
- Recent Recommendations

**3\. Customer APIs**

**Get All Customers**

**GET**

/customers

**Query Parameters**

| **Parameter** | **Description**         |
| ------------- | ----------------------- |
| search        | Search by customer name |
| sort          | Sort customers          |
| page          | Page number             |
| limit         | Number of records       |

**Get Customer Details**

**GET**

/customers/{c_id}

**Response**

Returns:

- Customer Profile
- Customer Activity
- Prediction
- Recommendation

**4\. Opportunity APIs**

**Get Opportunity Lists**

**GET**

/opportunities

**Query Parameters**

| **Parameter** | **Description**                        |
| ------------- | -------------------------------------- |
| type          | high-value, dormant, churn, cross-sell |

**5\. Recommendation API**

**Generate Recommendation**

**POST**

/recommendations/{c_id}

**Purpose**

Runs the business rule engine and returns the latest recommendation for the selected customer.

**6\. Report APIs**

**Portfolio Summary**

**GET**

/reports/summary

Returns portfolio statistics.

**Export CSV**

**GET**

/reports/export/csv

Downloads customer report in CSV format.

**Export PDF**

**GET**

/reports/export/pdf

Downloads customer report in PDF format.

**7\. Health Check**

**Server Health**

**GET**

/health

**Response**

{

"status": "healthy"

}

**8\. HTTP Status Codes**

| **Code** | **Meaning**           |
| -------- | --------------------- |
| 200      | Success               |
| 201      | Created               |
| 400      | Bad Request           |
| 404      | Not Found             |
| 500      | Internal Server Error |

**9\. API Summary**

| **Method** | **Endpoint**            | **Description**         |
| ---------- | ----------------------- | ----------------------- |
| GET        | /dashboard              | Dashboard data          |
| GET        | /customers              | List customers          |
| GET        | /customers/{c_id}       | Customer details        |
| GET        | /opportunities          | Opportunity lists       |
| POST       | /recommendations/{c_id} | Generate recommendation |
| GET        | /reports/summary        | Portfolio summary       |
| GET        | /reports/export/csv     | Export CSV              |
| GET        | /reports/export/pdf     | Export PDF              |
| GET        | /health                 | Server health           |