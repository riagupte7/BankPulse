**UI / UX Design**

**BankPulse**

**1\. Design Goal**

BankPulse should have a modern enterprise SaaS interface that is clean, premium, and easy to navigate.

The UI should help Relationship Managers quickly identify high-priority customers without feeling overwhelmed.

The design inspiration is similar to products like Stripe, Linear, Retool, and the reference dashboard.

**2\. Design Language**

The application should follow these design principles:

- Modern enterprise dashboard
- Soft rounded cards (16-20px radius)
- Plenty of whitespace
- Light theme
- Subtle gradients
- Soft shadows
- Minimal borders
- Professional typography
- Smooth animations
- Clean icons
- Responsive layout

**3\. Color Palette**

| **Element** | **Color**       |
| ----------- | --------------- |
| Primary     | Indigo / Violet |
| Accent      | Purple          |
| Success     | Emerald Green   |
| Warning     | Amber           |
| Danger      | Rose Red        |
| Background  | #F7F8FC         |
| Cards       | White           |
| Sidebar     | Dark Navy       |

**4\. Typography**

Font Family

- Inter

Headings

- Bold
- Large
- High contrast

Body

- Medium weight
- Easy to read

Badges

- Small
- Rounded
- Color coded

**5\. Navigation**

A fixed left sidebar contains:

- Dashboard
- Customers
- Opportunities
- Reports

The active page is highlighted.

A user profile is displayed in the top-right corner.

A global search bar is available in the header.

**6\. Dashboard Layout**

The dashboard contains the following sections:

**Header**

- Greeting
- Search Bar
- Notifications
- User Profile

**KPI Cards**

Display:

- High Priority Customers
- Revenue Opportunities
- Dormancy Risks
- Follow-ups Due

Each KPI card includes:

- Icon
- Metric
- Trend Indicator
- Mini Sparkline Chart

**Priority Customer Table**

Displays:

- Customer
- Priority
- Opportunity Type
- AI Score
- Next Best Action
- Estimated Revenue

The table includes:

- Search
- Filters
- Sorting
- Export

**Analytics Section**

Charts include:

- Portfolio Distribution
- Customer Activity
- Revenue Opportunities

**7\. Customer Details Drawer**

Clicking a customer opens a right-side drawer.

The drawer includes:

**Customer Profile**

- Name
- Customer ID
- Priority Badge

**AI Summary**

- AI Score
- Dormancy Risk
- Business Value

**AI Insight**

A short explanation describing why the customer has been prioritized.

Example:

- Salary credits stopped
- No recent transactions
- FD matures in 6 days

**Key Factors**

Shows important reasons behind the prediction.

**Confidence Meter**

Displays prediction confidence using a radial progress chart.

**Recommended Action**

Displays the next best action.

Example:

- Contact customer
- Offer FD renewal
- Schedule relationship review

**Business Impact**

Displays:

- Estimated Revenue
- Probability of Retention

**Actions**

Buttons:

- View Full Profile
- Next Customer

**8\. Components**

Reusable components include:

- Sidebar
- Top Navigation
- KPI Card
- Sparkline Chart
- Customer Table
- Search Bar
- Filter Button
- Sort Button
- Export Button
- Customer Drawer
- AI Insight Card
- Status Badge
- Confidence Chart
- Recommendation Card
- Activity Timeline
- Chart Card

**9\. Charts**

Charts should use Recharts.

The dashboard includes:

- Donut Chart
- Line Chart
- Bar Chart
- Radial Progress Chart
- Mini Sparkline Charts

Charts should use soft colors and rounded elements.

**10\. Animations**

Framer Motion will be used for:

- Page transitions
- Card hover effects
- Customer drawer slide animation
- KPI count animation
- Table row hover
- Fade-in transitions

Animations should feel smooth and subtle.

**11\. Responsive Design**

Desktop is the primary layout.

Tablet support includes:

- Collapsible sidebar
- Responsive cards
- Scrollable tables
- Resizable charts

**12\. Loading States**

Display skeleton loaders for:

- Dashboard
- KPI Cards
- Customer Table
- Customer Drawer
- Charts

**13\. Empty States**

Examples:

- No customers found
- No recommendations available
- No opportunities found

Each empty state should include a short descriptive message.

**14\. Error States**

Display user-friendly error cards for:

- Failed API requests
- Server unavailable
- No internet connection

Each error should provide a Retry option.

**15\. User Flow**

Open BankPulse

│

▼

Dashboard

│

▼

Review AI Morning Brief

│

▼

View Priority Customers

│

▼

Open Customer Drawer

│

▼

Review AI Insights

│

▼

Take Recommended Action