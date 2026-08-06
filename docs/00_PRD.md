**BANKPULSE PRD**

**Product Requirements Document (PRD)**

**Tagline:** Making smarter customer decisions, every day.

**1\. Overview**

BankPulse is an AI-powered Relationship Manager (RM) Copilot built for banks.

Relationship Managers are responsible for managing hundreds of customers. Every day, they need to decide which customers should be contacted, who is becoming inactive, who might leave the bank, and who is eligible for new banking products.

Today, this process is mostly manual and requires checking multiple reports and dashboards.

BankPulse brings all of this information into a single dashboard and helps the RM decide where to focus first.

**2\. Problem**

Relationship Managers spend a significant amount of time every morning reviewing customer data.

Some common challenges are:

- Large customer portfolios
- No clear customer prioritization
- Important customers can be missed
- Manual analysis of reports
- Difficulty identifying cross-sell opportunities
- No single place to view customer health

This reduces productivity and can lead to missed business opportunities.

**3\. Solution**

BankPulse automatically analyzes customer data and presents the most important insights in one dashboard.

The application helps the RM by:

- Ranking customers based on priority
- Predicting customer health
- Identifying churn and dormancy risks
- Highlighting cross-sell opportunities
- Recommending the next best action
- Explaining why a customer has been prioritized

The goal is to reduce manual effort and support faster decision-making.

**4\. Target User**

**Primary User**

- Relationship Manager

**MVP Assumption**

- No authentication
- Single logged-in user
- User Name: Ria Gupte
- Branch: Mumbai

**5\. Goals**

**Business Goals**

- Reduce manual customer analysis
- Help RMs focus on high-value customers
- Improve customer engagement
- Increase cross-selling opportunities
- Reduce customer churn

**Product Goals**

- Clean enterprise dashboard
- AI-powered prioritization
- Easy customer search and filtering
- Explainable recommendations
- Fast and responsive interface

**6\. Out of Scope (MVP)**

The following features will not be included in Version 1:

- Customer login
- Admin panel
- Authentication
- Real-time notifications
- Email or SMS integration
- Core banking integration
- Live ML model retraining

**7\. Success Metrics**

The MVP will be considered successful if it can:

- Display customer priorities
- Show AI-generated recommendations
- Allow quick customer search
- Present meaningful dashboard insights
- Demonstrate an end-to-end workflow from prediction to recommendation

**8\. Tech Stack**

**Frontend**

- Next.js
- TypeScript
- Tailwind CSS
- shadcn/ui
- Recharts
- Framer Motion

**Backend**

- FastAPI
- SQLAlchemy
- SQLite

**Machine Learning**

- Scikit-learn
- Random Forest

**9\. Deliverables**

- Dashboard
- Customer Management
- Customer Details Drawer
- Opportunities
- Reports
- Machine Learning Prediction
- Business Rule Recommendation Engine
- REST APIs
- Project Documentation