**System Architecture**

**BankPulse**

**1\. Overview**

BankPulse follows a client-server architecture.

The frontend is responsible for displaying data and interacting with the user.

The backend handles business logic, machine learning predictions, recommendations, and database operations.

Communication between the frontend and backend happens through REST APIs.

**2\. High-Level Architecture**

Frontend (Next.js)

│

REST API Requests

│

Backend (FastAPI)

│

┌──────────────────┼──────────────────┐

│ │ │

Business Rules ML Prediction Database Layer

│ │ │

└──────────────────┼──────────────────┘

│

SQLite Database

**3\. Frontend**

**Responsibilities**

- Display dashboard
- Display customer table
- Display customer drawer
- Display charts
- Search and filter customers
- Call backend APIs
- Handle loading and error states

**Technologies**

- Next.js
- TypeScript
- Tailwind CSS
- shadcn/ui
- Recharts
- Framer Motion

**4\. Backend**

**Responsibilities**

- Expose REST APIs
- Fetch customer data
- Run ML predictions
- Generate recommendations
- Return dashboard statistics
- Handle database operations

**Technologies**

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

**5\. Machine Learning Layer**

The ML layer predicts a customer's priority score.

**Input**

- Last Transaction Days
- Last Login Days
- Salary Credits
- Complaint Count
- FD Maturity
- Relationship Duration
- Business Value
- Customer Activity

**Output**

- Priority Score
- Prediction Confidence

The prediction result is passed to the Business Rule Engine.

**6\. Business Rule Engine**

The Business Rule Engine converts ML predictions into actionable recommendations.

**Example Rules**

If:

- High priority
- No transaction for 30+ days

Recommendation:

Contact customer today.

If:

- FD matures within 7 days

Recommendation:

Offer FD renewal.

If:

- High business value
- Salary credits stopped

Recommendation:

Schedule a relationship review.

**7\. Database Layer**

The database stores:

- Customer information
- Customer activity
- ML predictions

SQLAlchemy is used as the ORM.

SQLite is used for the MVP.

**8\. API Flow**

User opens Dashboard

│

▼

Frontend calls API

│

▼

FastAPI Route

│

▼

Service Layer

│

▼

Repository Layer

│

▼

SQLite Database

│

▼

Response returned

│

▼

Dashboard Updated

**9\. Customer Details Flow**

Customer Selected

│

▼

GET /customers/{id}

│

▼

Fetch Customer

│

▼

Fetch Prediction

│

▼

Generate Recommendation

│

▼

Return Complete Customer Profile

**10\. Project Structure**

bankpulse/

├── frontend/

├── backend/

├── datasets/

├── docs/

├── ml/

├── scripts/

└── README.md

**11\. Design Decisions**

- Separate frontend and backend for better scalability.
- REST APIs for communication.
- SQLite for fast local development.
- SQLAlchemy to simplify database operations.
- Machine Learning and Business Rules are separate modules.
- No authentication in the MVP to keep the focus on the core workflow.