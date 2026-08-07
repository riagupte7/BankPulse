# 🚀 BankPulse

> **Making smarter customer decisions, every day.**

BankPulse is an AI-powered Relationship Manager (RM) Copilot designed for banks. It helps Relationship Managers prioritize customers, identify business opportunities, monitor portfolio health, and make data-driven decisions using Machine Learning.

This project was built as a production-style MVP using a clean architecture, modern full-stack technologies, and an enterprise-inspired UI.

---

## ✨ Features

### 📊 Dashboard
- AI Morning Brief
- Portfolio KPIs
- Priority Customers
- Portfolio Health Charts
- Revenue Opportunities
- Recent AI Recommendations

### 👥 Customer Management
- Search customers
- Sorting & Filtering
- Pagination
- Interactive Customer Details Drawer

### 🤖 AI Insights
- Priority Score
- Customer Health
- Business Value
- Dormancy Risk
- Churn Risk
- Explainable AI Recommendation
- Next Best Action
- Potential Revenue

### 📈 Opportunities
- High Value Customers
- Dormant Customers
- Cross Sell Opportunities
- Churn Risk Customers

### 📄 Reports
- Portfolio Summary
- Portfolio Statistics
- Executive Dashboard

---

# 🏗 Tech Stack

## Frontend

- Next.js (App Router)
- TypeScript
- Tailwind CSS
- shadcn/ui
- TanStack Query
- Framer Motion
- Recharts
- Lucide Icons

## Backend

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## Machine Learning

- Scikit-learn
- Random Forest Regressor
- Joblib

---

# 📂 Project Structure

```
BankPulse
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── hooks/
│   ├── lib/
│   └── public/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── ml/
│   │   ├── models/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   └── services/
│   └── requirements.txt
│
├── scripts/
├── docs/
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/<your-username>/BankPulse.git
cd BankPulse
```

---

## 2. Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 3. Configure Environment Variables

Create a `.env` file inside the `backend` folder.

Example:

```env
DATABASE_URL=sqlite:///./bankpulse.db
FRONTEND_URL=http://localhost:3000
```

---

## 4. Initialize the Database

From the project root:

```bash
python scripts/init_db.py
```

Seed the database:

```bash
python scripts/seed_db.py
```

Generate AI predictions:

```bash
python scripts/generate_predictions.py
```

---

## 5. Start the Backend

```bash
uvicorn backend.main:app --reload
```

Backend:

```
http://localhost:8000
```

Swagger API:

```
http://localhost:8000/docs
```

---

# 💻 Frontend Setup

Open another terminal.

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run:

```bash
npm run dev
```

Frontend:

```
http://localhost:3000
```

---

# 🧠 Machine Learning Pipeline

The application uses a **Random Forest Regressor** to predict customer priority scores.

The model considers factors such as:

- Business Value
- Last Transaction
- Last Login
- Complaint Count
- Salary Credits
- FD Maturity
- Relationship Duration

Predictions are generated offline and stored in the database for fast API responses.

---

# 🏛 Architecture

The backend follows **Clean Architecture**.

```
Frontend

↓

REST APIs

↓

FastAPI

↓

Services

↓

Repositories

↓

SQLite

↓

Machine Learning
```

Business logic, database access, and API layers are separated to improve scalability and maintainability.

# 🚀 Future Improvements

- Authentication & RBAC
- XGBoost model
- Real-time notifications
- Explainable AI (SHAP)
- LLM-generated Call Scripts
- PDF & CSV Export
- Docker Deployment
- PostgreSQL
- Redis Caching

---

# 👩‍💻 Author

**Ria Gupte**

B.Tech Computer Science

Built as a production-style AI + Full Stack portfolio project.
