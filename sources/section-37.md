# Topic 37: Business KPIs and Performance Metrics

This is one of the most important topics in the Dashboard and MIS phase of your AI Engineer interview preparation.

As a developer, you may know how to create charts, write SQL queries and build dashboards. However, you also need to understand what business metrics mean, how to calculate them correctly and how management uses them to make decisions.

We will cover financial, SaaS, sales, marketing, HR, operations, customer support, inventory and AI performance metrics, with formulas, numerical examples and Python implementations.

# Part A: KPI Fundamentals

## 37.1 What is a KPI?

KPI stands for Key Performance Indicator.

It is a measurable value that indicates how effectively an organization, department, employee or system is achieving an important objective.

For example:

| Business objective | KPI |
| --- | --- |
| Increase sales | Revenue growth |
| Improve profitability | Net profit margin |
| Reduce customer losses | Customer churn rate |
| Improve employee efficiency | Output per working hour |
| Reduce AI expenditure | Cost per successful request |
| Improve document processing | Processing success rate |
| Improve customer satisfaction | CSAT score |

## 37.2 Metric vs KPI vs target

Suppose your AI application processes documents.

| Term | Example |
| --- | --- |
| Business objective | Improve document-processing reliability |
| Metric | Number of processed documents |
| KPI | Document-processing success rate |
| Target | 98% |
| Actual performance | 96% |
| Variance | '-2 percentage points |

Every KPI is a metric, but not every metric is a KPI.

A metric becomes a KPI when it is connected to an important objective.

## 37.3 Characteristics of a good KPI

A good KPI should generally follow the SMART framework.

| Characteristic | Meaning |
| --- | --- |
| Specific | Clearly defines what is measured |
| Measurable | Can be calculated consistently |
| Achievable | Has a realistic target |
| Relevant | Supports a business objective |
| Time-bound | Has a defined reporting period |

For example, "Improve AI performance" is too vague.

"Reduce P95 document-analysis latency from 10 seconds to 7 seconds by the end of the quarter while maintaining extraction accuracy" is a measurable objective.

## 37.4 Leading vs lagging KPIs

| Leading indicator | Lagging indicator |
| --- | --- |
| Provides information about possible future outcomes | Measures outcomes that have occurred |
| Qualified sales leads | Actual revenue |
| Customer engagement | Customer retention |
| Growing document backlog | Missed processing deadlines |
| Contract renewal reminders completed | Contracts successfully renewed |

A good management dashboard generally combines both.

# Part B: Financial KPIs

## 37.5 Revenue

Revenue represents income earned through business activities, according to applicable revenue-recognition rules.

For a simple product sales example:

\\[ Revenue=Units\ Sold\times Selling\ Price \\]

Suppose a company sells 1,000 products at ₹500 each.

\\[ Revenue=1000\times500=₹5,00,000 \\]

Gross revenue vs net revenue

| Component | Amount |
| --- | --- |
| Gross sales | ₹10,00,000 |
| Returns | ₹50,000 |
| Discounts | ₹20,000 |
| Net sales revenue | ₹9,30,000 |

\\[ Net\ Revenue=Gross\ Sales-Returns-Discounts \\]

The exact definition depends on accounting policies, tax treatment and the nature of the business.

## 37.6 COGS — Cost of Goods Sold

COGS represents the direct cost associated with goods sold during a reporting period.

For example, if a company sells laptops:

| Component | Amount |
| --- | --- |
| Laptop sales revenue | ₹10 lakh |
| Cost of laptops sold | ₹6 lakh |
| Gross profit | ₹4 lakh |

In a SaaS company, analogous cost-of-revenue expenses might include hosting, third-party AI inference and infrastructure directly associated with delivering the service.

## 37.7 Gross profit

\\[ Gross\ Profit=Revenue-COGS \\]

If revenue is ₹10 lakh and COGS is ₹6 lakh:

\\[ Gross\ Profit=₹4\text{ lakh} \\]

## 37.8 Gross profit margin

\\[ Gross\ Margin=\frac{Gross\ Profit}{Revenue}\times100 \\]

\\[ =\frac{4}{10}\times100=40\% \\]

This means that ₹40 remains from every ₹100 of revenue after covering the applicable direct costs.

## 37.9 Operating expenses — OPEX

Operating expenses are expenses incurred while running the business, apart from costs classified under cost of revenue and other separately presented items.

Examples include office rent, marketing, administrative salaries, software subscriptions and research and development.

## 37.10 EBITDA, EBIT and net profit

These metrics measure profitability at different levels.

| Term | Full form |
| --- | --- |
| EBITDA | Earnings Before Interest, Taxes, Depreciation and Amortization |
| EBIT | Earnings Before Interest and Taxes |
| Net profit | Earnings after applicable expenses, interest and taxes |

Consider a simplified company income statement.

Company profitability breakdown

Illustrative monthly financial statementRevenue

₹50L

Cost of revenue

−₹20L

Gross profit

₹30L

Operating expenses excluding D&A

−₹15L

EBITDA

₹15L

Depreciation and amortization

−₹3L

EBIT / Operating profit

₹12L

Interest expense

−₹2L

Profit before tax

₹10L

Taxes

−₹3L

Net profit

₹7L

Under these simplified assumptions:

| Financial KPI | Calculation | Result |
| --- | --- | --- |
| Gross margin | 30 / 50 × 100 | 60% |
| EBITDA margin | 15 / 50 × 100 | 30% |
| Operating margin | 12 / 50 × 100 | 24% |
| Net profit margin | 7 / 50 × 100 | 14% |

EBITDA is not the same as cash flow, and EBIT and operating profit may differ depending on accounting presentation.

## 37.11 CAPEX vs OPEX

| CAPEX | OPEX |
| --- | --- |
| Capital expenditure | Operating expenditure |
| Investment in long-term assets | Ongoing operational costs |
| Purchase GPU servers | Pay cloud inference bills |
| Purchase office equipment | Pay monthly office rent |
| Generally capitalized under applicable accounting rules | Generally recognized as operating expenses |

For an AI company, purchasing its own GPU infrastructure versus using cloud inference services can involve CAPEX and OPEX trade-offs.

## 37.12 Depreciation vs amortization

| Depreciation | Amortization |
| --- | --- |
| Allocates the cost of tangible assets over their useful life | Allocates the cost of qualifying intangible assets over their useful life |
| Example: GPU server | Example: Capitalized software asset |

If equipment worth ₹5 lakh has a five-year useful life and no residual value, simplified straight-line depreciation is ₹1 lakh per year.

## 37.13 Cash flow

Cash flow measures actual cash movements.

\\[ Net\ Cash\ Flow=Cash\ Inflows-Cash\ Outflows \\]

Suppose a business reports ₹10 lakh revenue, but customers have paid only ₹4 lakh. It has paid ₹6 lakh in expenses.

| Metric | Amount |
| --- | --- |
| Revenue | ₹10 lakh |
| Simplified accounting profit | ₹4 lakh |
| Cash received | ₹4 lakh |
| Cash paid | ₹6 lakh |
| Net cash flow | '-₹2 lakh |

The company can report a profit while experiencing negative cash flow.

Types of cash flow

| Category | Example |
| --- | --- |
| Operating cash flow | Cash received from customers and paid to suppliers |
| Investing cash flow | Purchase or sale of equipment |
| Financing cash flow | Borrowing, repayment or equity financing |

## 37.14 Working capital

\\[ Working\ Capital=Current\ Assets-Current\ Liabilities \\]

Suppose current assets are ₹25 lakh and current liabilities are ₹18 lakh.

Working capital = ₹7 lakh.

It provides information about short-term financial capacity, although liquidity also depends on asset quality and payment timing.

## 37.15 Financial ratios

| Ratio | Formula | Purpose |
| --- | --- | --- |
| Current ratio | Current assets / Current liabilities | Short-term liquidity |
| Quick ratio | Liquid current assets / Current liabilities | Liquidity excluding less-liquid assets |
| Debt-to-equity | Debt / Equity | Financial leverage |
| ROA | Net income / Average total assets | Asset utilization |
| ROE | Net income / Average equity | Return on shareholders' equity |

These are useful when developing finance-oriented MIS dashboards.

# Part C: Business Growth and Comparative Metrics

## 37.16 Month-over-month growth — MoM

MoM measures the change between consecutive months.

\\[ MoM=\frac{Current-Previous}{Previous}\times100 \\]

Suppose October revenue was ₹50 lakh and November revenue was ₹35 lakh.

\\[ MoM=\frac{35-50}{50}\times100=-30\% \\]

## 37.17 Other growth metrics

| Metric | Full form | Comparison |
| --- | --- | --- |
| DoD | Day-over-day | Today vs yesterday |
| WoW | Week-over-week | This week vs previous week |
| MoM | Month-over-month | This month vs previous month |
| QoQ | Quarter-over-quarter | This quarter vs previous quarter |
| YoY | Year-over-year | This period vs corresponding period last year |
| MTD | Month-to-date | Beginning of month to reporting date |
| QTD | Quarter-to-date | Beginning of quarter to reporting date |
| YTD | Year-to-date | Beginning of year to reporting date |

For incomplete periods, compare equivalent time ranges. Comparing the first ten days of December with the entirety of November can produce misleading conclusions.

## 37.18 CAGR — Compound Annual Growth Rate

CAGR measures the equivalent annual compounded growth rate between two values.

\\[ CAGR=\left(\frac{Ending\ Value}{Beginning\ Value}\right)^{1/n}-1 \\]

Suppose company revenue increases from ₹1 crore to ₹2 crore over three years.

\\[ CAGR=(2/1)^{1/3}-1 \\]

The CAGR is approximately 25.99% annually.

₹0.9 Cr₹1.2 Cr₹1.5 Cr₹1.8 Cr₹2.1 CrYear 0Year 1Year 2Year 3

CAGR smooths growth over multiple periods. It does not mean the company actually grew by the same percentage every year.

## 37.19 Percentage change vs percentage points

Suppose profit margin decreases from 40% to 30%.

Absolute change:

\\[ 30\%-40\%=-10\text{ percentage points} \\]

Relative change:

\\[ \frac{30-40}{40}\times100=-25\% \\]

Both are correct, but they describe different measurements.

## 37.20 Actual vs target vs budget

| Term | Meaning |
| --- | --- |
| Actual | Observed business performance |
| Target | Desired performance |
| Budget | Planned financial allocation |
| Forecast | Updated estimate of future performance |
| Variance | Difference between actual and reference value |

For expenses, spending below budget may be favorable. For revenue, falling below target is generally unfavorable.

A dashboard should account for whether higher or lower values are desirable when assigning performance statuses.

# Part D: SaaS Business KPIs

This section is particularly relevant to your existing subscription-based legal technology platform.

SaaS stands for Software as a Service, where customers typically pay for ongoing access to software.

## 37.21 MRR — Monthly Recurring Revenue

MRR represents normalized monthly recurring subscription revenue.

Suppose a SaaS platform has:

| Subscription | Customers | Monthly price | MRR |
| --- | --- | --- | --- |
| Basic | 100 | ₹1,000 | ₹1,00,000 |
| Professional | 50 | ₹3,000 | ₹1,50,000 |
| Enterprise | 10 | ₹10,000 | ₹1,00,000 |
| Total | 160 |  | ₹3,50,000 |

An annual subscription worth ₹12,000 contributes ₹1,000 to normalized MRR.

One-time implementation fees and nonrecurring purchases are generally excluded.

## 37.22 ARR — Annual Recurring Revenue

For a stable monthly recurring revenue base:

\\[ ARR=MRR\times12 \\]

If MRR is ₹3.5 lakh:

\\[ ARR=₹42\text{ lakh} \\]

ARR represents an annualized recurring revenue run rate. It is not necessarily the revenue that will actually be recognized over the next year.

## 37.23 Components of MRR

| Component | Meaning |
| --- | --- |
| New MRR | Revenue from new subscriptions |
| Expansion MRR | Additional revenue from upgrades |
| Contraction MRR | Revenue lost through downgrades |
| Churned MRR | Revenue lost from cancelled subscriptions |
| Reactivation MRR | Revenue from returning subscriptions |

\\[ \begin{aligned} Ending\ MRR={}&Starting\ MRR+New\\ &+Expansion+Reactivation\\ &-Contraction-Churn \end{aligned} \\]

Example:

Monthly recurring revenue movement

Starting MRR

₹3,50,000

New subscriptions

+₹50,000

Upgrades

+₹30,000

Reactivations

+₹10,000

Downgrades

−₹15,000

Cancellations

−₹25,000

Ending MRR

₹4,00,000

Net MRR growth: 14.29%

This would be useful for tracking upgrades, downgrades and subscriptions in your billing system.

## 37.24 ARPU and ARPA

ARPU stands for Average Revenue Per User.

ARPA stands for Average Revenue Per Account.

\\[ ARPA=\frac{MRR}{Active\ Paying\ Accounts} \\]

If a company has ₹4 lakh MRR and 200 paying organizations:

\\[ ARPA=₹2,000/month \\]

For an organization-based SaaS product, distinguish individual users, paid seats and paying organizations.

## 37.25 Customer churn rate

Churn measures customers lost during a reporting period.

\\[ Customer\ Churn=\frac{Lost\ Starting\ Customers}{Starting\ Customers}\times100 \\]

Suppose a company begins November with 200 paying organizations and loses 10 of those organizations.

\\[ Churn=5\% \\]

## 37.26 Customer retention rate

Using the same starting-customer cohort:

\\[ Retention=\frac{Retained\ Starting\ Customers}{Starting\ Customers}\times100 \\]

\\[ Retention=\frac{190}{200}\times100=95\% \\]

New customers should not be counted as retained customers from the starting cohort.

## 37.27 GRR — Gross Revenue Retention

GRR measures retained recurring revenue from existing customers, excluding expansion.

\\[ GRR=\frac{Starting\ MRR-Contraction-Churn}{Starting\ MRR}\times100 \\]

Suppose:

| Metric | Amount |
| --- | --- |
| Starting MRR | ₹3,50,000 |
| Downgrades | ₹15,000 |
| Churned MRR | ₹25,000 |

\\[ GRR=\frac{310000}{350000}\times100=88.57\% \\]

GRR normally cannot exceed 100% under the standard definition.

## 37.28 NRR — Net Revenue Retention

NRR includes expansion revenue from the starting customer cohort.

\\[ NRR=\frac{Starting\ MRR+Expansion-Contraction-Churn}{Starting\ MRR}\times100 \\]

Using expansion revenue of ₹30,000:

\\[ NRR=\frac{340000}{350000}\times100=97.14\% \\]

NRR can exceed 100% when upgrades and expansion outweigh lost recurring revenue.

New customer revenue is excluded.

## 37.29 CAC — Customer Acquisition Cost

CAC measures how much the business spends to acquire a new customer.

\\[ CAC=\frac{Acquisition\ Costs}{New\ Customers} \\]

Suppose sales and marketing expenditure attributable to acquisition is ₹2 lakh, and the business acquires 40 customers.

\\[ CAC=₹5,000/customer \\]

In practice, acquisition costs and customer cohorts must be aligned with the sales cycle.

## 37.30 LTV — Customer Lifetime Value

LTV estimates the economic value generated by a customer over their relationship with the business.

A simplified SaaS estimate is:

\\[ LTV=\frac{Monthly\ ARPA\times Gross\ Margin}{Monthly\ Customer\ Churn} \\]

Suppose:

| Parameter | Value |
| --- | --- |
| Monthly ARPA | ₹2,000 |
| Gross margin | 70% |
| Monthly customer churn | 5% |

\\[ LTV=\frac{2000\times0.70}{0.05}=₹28,000 \\]

This is a simplified steady-state estimate, not a guaranteed customer lifetime value.

## 37.31 LTV-to-CAC ratio and CAC payback period

\\[ LTV:CAC=\frac{LTV}{CAC} \\]

\\[ CAC\ Payback=\frac{CAC}{Monthly\ Gross\ Profit\ per\ Customer} \\]

SaaS unit economics calculator

Monthly revenue per account

₹2,000

Gross margin

70%

Monthly customer churn

5%

Customer acquisition cost

₹5,000

Estimated lifetime value₹28,000

LTV:CAC ratio5.60×

CAC payback period3.6 months

Estimated average lifetime20.0 months

Assumes stable monthly churn, revenue and margin, without discounting or future expansion. Actual unit economics should use cohort-based analysis.

## 37.32 Other SaaS metrics

| KPI | Meaning |
| --- | --- |
| DAU | Daily active users |
| WAU | Weekly active users |
| MAU | Monthly active users |
| DAU/MAU | Daily engagement relative to monthly active users |
| Activation rate | Users completing a defined initial value-producing action |
| Trial conversion | Eligible trial users converting to paid subscriptions |
| Feature adoption | Eligible users using a particular feature |
| Seat utilization | Active seats relative to purchased seats |
| Quota utilization | Consumed quota relative to allocated quota |
| Expansion revenue | Additional revenue from existing customers |

For your platform, Ask, Interact, Draft and Mira could each have separate feature-adoption and usage metrics.

# Part E: Sales KPIs

## 37.33 What is a sales funnel?

A sales funnel represents the stages through which potential customers progress before purchasing.

Leads · 1000

60% progress to next stageQualified leads · 600

50% progress to next stageProduct demonstrations · 300

50% progress to next stageProposals · 150

50% progress to next stageCustomers won · 75

Overall lead-to-customer conversion

7.5%

## 37.34 Important sales metrics

| KPI | Formula | Example |
| --- | --- | --- |
| Conversion rate | Conversions / Eligible opportunities × 100 | 75 / 1,000 = 7.5% |
| Average order value (AOV) | Revenue / Orders | ₹5L / 250 = ₹2,000 |
| Sales target achievement | Actual sales / Target × 100 | ₹35L / ₹55L = 63.64% |
| Win rate | Won opportunities / Closed opportunities × 100 | 75 / 150 = 50% |
| Average deal size | Won deal value / Won deals | ₹10L / 20 = ₹50,000 |
| Sales cycle length | Average time to close eligible deals | 25 days |
| Pipeline value | Sum of open opportunity values | ₹50 lakh |
| Revenue per salesperson | Revenue / Relevant salespeople | ₹10L / 5 = ₹2 lakh |

## 37.35 Weighted sales pipeline

Not every sales opportunity will become revenue.

| Opportunity | Potential value | Closing probability | Weighted value |
| --- | --- | --- | --- |
| Deal A | ₹5L | 80% | ₹4L |
| Deal B | ₹10L | 50% | ₹5L |
| Deal C | ₹20L | 20% | ₹4L |
| Total | ₹35L |  | ₹13L |

\\[ Weighted\ Pipeline=\sum(Deal\ Value\times Probability) \\]

The weighted pipeline is an estimate, not confirmed future revenue.

Probabilities should ideally be calibrated using historical sales outcomes.

# Part F: Marketing KPIs

## 37.36 Understanding digital marketing metrics

Suppose a company spends ₹50,000 on an online advertising campaign.

| Event | Count |
| --- | --- |
| Ad impressions | 1,00,000 |
| Clicks | 5,000 |
| Leads | 500 |
| Purchases | 100 |
| Attributed revenue | ₹2,00,000 |

Important marketing metrics

| KPI | Full form | Formula | Result |
| --- | --- | --- | --- |
| CTR | Click-Through Rate | Clicks / Impressions × 100 | 5% |
| CPC | Cost Per Click | Spend / Clicks | ₹10 |
| CPM | Cost Per Mille | Spend / Impressions × 1,000 | ₹500 |
| CPL | Cost Per Lead | Spend / Leads | ₹100 |
| CPA | Cost Per Acquisition | Spend / Purchases | ₹500 |
| CVR | Conversion Rate | Purchases / Clicks × 100 | 2% |
| ROAS | Return On Ad Spend | Attributed revenue / Ad spend | 4× |

## 37.37 ROAS vs ROI

ROAS measures revenue generated relative to advertising expenditure.

\\[ ROAS=\frac{Revenue}{Advertising\ Spend} \\]

ROI measures net economic benefit relative to an investment.

\\[ ROI=\frac{Net\ Benefit}{Investment}\times100 \\]

A campaign with 4× ROAS is not necessarily profitable because product costs, salaries, discounts and other expenses must also be considered.

## 37.38 Interactive marketing analytics

Marketing performance simulator

Advertising spend

₹50,000

Impressions

1,00,000

Click-through rate

5%

Purchase conversion rate

2%

Average order value

₹2,000

Expected clicks5,000

Expected purchases100

Cost per click₹10.00

Cost per acquisition₹500.00

Estimated revenue₹2,00,000

ROAS4.00×

Illustrative assumptions. Real marketing attribution and conversion measurements require properly defined tracking.

# Part G: HR and Employee Productivity KPIs

## 37.39 Employee-related metrics

| KPI | Formula or definition |
| --- | --- |
| Headcount | Number of employees at a defined time |
| Average headcount | Average workforce size during the period |
| Attrition rate | Employee departures / Average headcount × 100 |
| Attendance rate | Attended scheduled hours / Scheduled hours × 100 |
| Absenteeism rate | Unplanned absence hours / Scheduled hours × 100 |
| Employee productivity | Relevant work output / Labor input |
| Utilization rate | Productive or billable hours / Available working hours × 100 |
| Cost per hire | Recruitment expenditure / Number of hires |
| Time to hire | Time between defined recruitment milestones |
| Revenue per employee | Revenue / Average employee count |

Attrition example

Suppose a company has:

- Starting headcount: 200
- Ending headcount: 220
- Employee departures: 10

Average headcount using a simple approximation:

\\[ Average\ Headcount=\frac{200+220}{2}=210 \\]

\\[ Attrition=\frac{10}{210}\times100=4.76\% \\]

## 37.40 Productivity vs efficiency vs effectiveness

These terms are commonly confused.

| Concept | Meaning | Example |
| --- | --- | --- |
| Productivity | Output relative to input | 100 documents per employee per day |
| Efficiency | Resource utilization relative to an appropriate standard | Completing work with fewer processing hours |
| Effectiveness | Whether the intended outcome was achieved | Extracting correct and useful information |
| Utilization | Proportion of available capacity being used | 80% of available working hours |

An employee or AI system can be highly productive but ineffective if its output is inaccurate.

Productivity metrics should account for task complexity, quality and relevant working conditions rather than being used as simplistic measures of individual performance.

# Part H: Operations and Process Performance KPIs

This section relates directly to your judicial data ingestion and document-processing architecture.

## 37.41 Throughput

Throughput measures completed work per unit of time.

\\[ Throughput=\frac{Completed\ Work}{Time} \\]

If your workers process 72,000 documents in eight hours:

\\[ Throughput=9,000\ documents/hour \\]

## 37.42 TAT — Turnaround Time

Turnaround time measures the complete elapsed time between defined start and completion points.

\\[ TAT=Completion\ Time-Submission\ Time \\]

Suppose:

| Event | Time |
| --- | --- |
| Document submitted | 10:00 AM |
| Worker starts processing | 10:05 AM |
| Processing completes | 10:08 AM |

Then:

| Metric | Duration |
| --- | --- |
| Queue waiting time | 5 minutes |
| Processing time | 3 minutes |
| Turnaround time | 8 minutes |

## 37.43 Operational performance metrics

| KPI | Formula or definition |
| --- | --- |
| Completion rate | Completed eligible jobs / Submitted jobs |
| Success rate | Successful jobs / Terminal eligible jobs |
| Failure rate | Failed jobs / Terminal eligible jobs |
| Retry rate | Jobs requiring retries / Eligible jobs |
| First-pass yield | Jobs completed successfully without rework / Eligible jobs |
| Backlog | Jobs awaiting completion |
| Rework rate | Jobs requiring corrective processing / Eligible jobs |
| SLA compliance | Jobs meeting applicable deadlines / Eligible jobs |
| Cost per successful job | Total relevant processing cost / Successful jobs |
| Resource utilization | Used capacity / Available capacity |

## 37.44 OEE — Overall Equipment Effectiveness

OEE is commonly used in manufacturing to measure equipment productivity.

\\[ OEE=Availability\times Performance\times Quality \\]

Suppose:

| Component | Value |
| --- | --- |
| Availability | 90% |
| Performance | 95% |
| Quality | 98% |

\\[ OEE=0.90\times0.95\times0.98=83.79\% \\]

Similar concepts can inspire AI operational dashboards, although manufacturing OEE definitions should not be directly transferred without adapting them.

## 37.45 Judicial processing operational dashboard

Judicial ingestion performance

Illustrative document-processing batchSubmitted documents10,000

Successful8,500

Failed300

Outstanding1,200

Completed

8,500

Failed

300

Running

200

Queued

1,000

Completion rate85%

Terminal-job success rate96.59%

Terminal-job failure rate3.41%

Cost per successful document₹0.50

Assumes ₹4,250 in total processing expenditure so far.

Notice the difference between completion rate and success rate.

The completion rate uses all submitted jobs as its denominator, while the terminal-job success rate uses successful and failed jobs.

This is why defining the denominator is essential when building MIS dashboards.

# Part I: Customer Support and Satisfaction KPIs

## 37.46 CSAT — Customer Satisfaction Score

CSAT measures how satisfied customers are with a particular interaction, service or product.

\\[ CSAT=\frac{Satisfied\ Responses}{Valid\ Survey\ Responses}\times100 \\]

If 180 out of 200 respondents indicate satisfaction:

\\[ CSAT=90\% \\]

The definition of a satisfied response depends on the survey scale.

## 37.47 NPS — Net Promoter Score

NPS is based on responses to a recommendation question, usually measured on a scale from 0 to 10.

| Score | Category |
| --- | --- |
| 9–10 | Promoters |
| 7–8 | Passives |
| 0–6 | Detractors |

\\[ NPS=\%Promoters-\%Detractors \\]

Net Promoter Score calculator

Promoters

60%

Detractors

20%

Passives

20%

Net Promoter Score+40

NPS ranges from −100 to +100 and is expressed as a score, not a percentage.

## 37.48 Other customer support metrics

| KPI | Meaning |
| --- | --- |
| FRT | First response time |
| Average resolution time | Average duration required to resolve eligible tickets |
| FCR | First contact resolution rate |
| Ticket backlog | Unresolved support tickets |
| Escalation rate | Tickets requiring escalation / Eligible tickets |
| Reopen rate | Reopened tickets / Resolved tickets |
| SLA compliance | Tickets meeting SLA / Eligible tickets |
| CES | Customer Effort Score |
| Cost per ticket | Support operating cost / Tickets handled |

AI customer support KPIs

For an AI-powered customer support agent, additional KPIs include autonomous resolution rate, human handoff rate, answer accuracy, unsupported-answer rate and cost per successfully resolved issue.

A high autonomous resolution rate is not useful if customers receive incorrect answers.

# Part J: Inventory and Supply Chain KPIs

## 37.49 Inventory turnover

Inventory turnover measures how frequently the average inventory investment is sold during a period.

\\[ Inventory\ Turnover=\frac{COGS}{Average\ Inventory} \\]

Suppose annual COGS is ₹60 lakh and average inventory value is ₹10 lakh.

\\[ Inventory\ Turnover=6 \\]

The business turns over its average inventory approximately six times annually.

## 37.50 Days inventory outstanding — DIO

\\[ DIO=\frac{Average\ Inventory}{Annual\ COGS}\times365 \\]

Using the previous example:

\\[ DIO=\frac{10}{60}\times365=60.83\ days \\]

## 37.51 Other supply chain metrics

| KPI | Meaning |
| --- | --- |
| Stockout rate | Proportion of relevant demand events encountering unavailable stock |
| Fill rate | Proportion of requested demand fulfilled under the chosen definition |
| Order accuracy | Correct orders / Eligible orders |
| On-time delivery | On-time deliveries / Eligible deliveries |
| OTIF | Orders delivered on time and in full |
| Lead time | Time between defined ordering and delivery milestones |
| Inventory carrying cost | Cost of holding inventory |
| Dead stock | Inventory with no meaningful expected demand |

For AI applications, predictive models can estimate demand and identify potential stock shortages.

# Part K: AI and LLM Performance KPIs

This is where your AI engineering experience gives you relevant examples for a business reporting interview.

## 37.52 Technical LLM metrics

| KPI | Full form or meaning |
| --- | --- |
| RPM | Requests per minute |
| TPM | Tokens per minute |
| TTFT | Time to first token |
| TPOT | Time per output token |
| TPS | Tokens per second |
| P50 latency | Median request latency |
| P95 latency | 95th percentile of request latency |
| P99 latency | 99th percentile of request latency |
| Cache hit rate | Proportion of eligible requests served from cache |
| Error rate | Failed requests relative to eligible requests |
| Context utilization | Used context relative to available context capacity |

## 37.53 Calculate RPM and TPM

Suppose a service processes the following workload.

| Time | Requests | Tokens |
| --- | --- | --- |
| 10:00–10:01 | 30 | 50,000 |
| 10:01–10:02 | 40 | 80,000 |
| 10:02–10:03 | 20 | 50,000 |

Average RPM:

\\[ RPM=\frac{90}{3}=30 \\]

Average TPM:

\\[ TPM=\frac{180000}{3}=60000 \\]

However:

Peak observed RPM = 40.

Peak observed TPM = 80,000.

Average utilization can hide short-term rate-limit problems.

## 37.54 LLM inference cost

For a provider pricing input and output tokens separately:

\\[ Cost= \frac{Input\ Tokens}{10^6}\times Input\ Price + \frac{Output\ Tokens}{10^6}\times Output\ Price \\]

Additional charges may apply for cached tokens, tools, retrieval and other provider services.

Consider hypothetical pricing of $3 per million input tokens and $15 per million output tokens.

LLM inference expenditure calculator

Input tokens per request

20,000

Output tokens per request

2,000

Input price / million tokens

$3

Output price / million tokens

$15

Monthly requests

10,000

Input cost / request$0.0600

Output cost / request$0.0300

Total cost / request$0.0900

Monthly inference cost$900

Hypothetical prices, not current Claude, Bedrock or other provider quotations. Excludes retries, caching and additional service costs.

## 37.55 AI quality KPIs

| Metric | Formula or meaning |
| --- | --- |
| Extraction accuracy | Correct extracted fields / Evaluated fields |
| Schema validity rate | Schema-valid responses / Evaluated responses |
| Citation accuracy | Correct supporting citations / Evaluated citations |
| Groundedness | Degree to which claims are supported by evidence |
| Retrieval recall | Relevant items retrieved / Known relevant items |
| Task success rate | Successfully completed tasks / Evaluated tasks |
| Tool-call accuracy | Correct evaluated tool invocations / Evaluated invocations |
| Human intervention rate | Tasks requiring human intervention / Eligible tasks |
| Hallucination rate | Unsupported or incorrect claims relative to evaluated claims, under a defined rubric |

## 37.56 Cost per successful AI task

Suppose two models are evaluated using the same 1,000-document dataset.

| Metric | Model A | Model B |
| --- | --- | --- |
| Total expenditure | ₹500 | ₹800 |
| Successful documents | 600 | 980 |
| Cost per attempted document | ₹0.50 | ₹0.80 |
| Cost per successful document | ₹0.83 | ₹0.82 |
| Success rate | 60% | 98% |

Although Model A is cheaper per attempted document, Model B produces successful results at a slightly lower effective cost in this example.

This is a particularly strong interview point:

Optimize cost per successful task, not simply cost per API call.

## 37.57 AI platform business dashboard metrics

For your existing super-admin LLM usage dashboard, a comprehensive KPI layer could include:

| Category | KPIs |
| --- | --- |
| Consumption | Input tokens, output tokens, total tokens |
| Usage | Sessions, provider requests, active users |
| Financial | Inference expenditure, revenue, cost per organization |
| Quotas | Allocated tokens, consumed tokens, utilization rate |
| Performance | TTFT, P95 latency, throughput |
| Reliability | Error rate, retry rate, cancellation rate |
| Quality | Extraction accuracy, citation accuracy |
| Module analytics | Ask, Interact, Draft and Mira usage |
| Model analytics | Model-wise requests, consumption and cost |
| Customer analytics | Organization adoption and usage trends |

You should also distinguish tokens consumed by the user-facing logical session from provider requests triggered internally through retries, chunking and batch execution.

# Part L: Automation and Investment Return Metrics

## 37.58 ROI — Return on Investment

ROI measures the economic return relative to the investment made.

\\[ ROI=\frac{Total\ Benefits-Total\ Costs}{Total\ Costs}\times100 \\]

Suppose an organization develops an AI reporting automation system.

| Parameter | Amount |
| --- | --- |
| One-time development cost | ₹1,00,000 |
| Monthly operating cost | ₹5,000 |
| Monthly productivity benefit | ₹25,000 |
| Annual productivity benefit | ₹3,00,000 |
| Total first-year cost | ₹1,60,000 |
| First-year net benefit | ₹1,40,000 |

\\[ First\ Year\ ROI=\frac{140000}{160000}\times100=87.5\% \\]

## 37.59 Payback period

Payback period estimates how long it takes to recover an initial investment through net benefits.

\\[ Payback=\frac{Initial\ Investment}{Monthly\ Net\ Benefit} \\]

For the previous example:

\\[ Payback=\frac{100000}{25000-5000}=5\ months \\]

## 37.60 Automation ROI calculator

AI automation business case

Initial development investment

₹1,00,000

Monthly productivity benefit

₹25,000

Monthly operating expenditure

₹5,000

Monthly net benefit₹20,000

First-year ROI87.5%

Payback period5.0 months

First-year net benefit₹1,40,000

Assumes constant monthly benefits and expenditure. Productivity gains do not necessarily translate into direct cash savings.

## 37.61 Important AI automation business metrics

| KPI | Formula |
| --- | --- |
| Hours saved | Manual effort − Automated human effort |
| Time reduction | Hours saved / Original hours × 100 |
| Cost reduction | Cost saved / Original cost × 100 |
| Automation coverage | Automated eligible tasks / Total eligible tasks |
| Straight-through processing rate | Tasks completed without human intervention / Eligible tasks |
| Human intervention rate | Tasks requiring review / Eligible tasks |
| Error reduction | Reduction in errors / Original errors × 100 |
| ROI | Net benefit / Investment × 100 |
| Payback period | Initial investment / Periodic net benefit |

These metrics help demonstrate the actual business value of an AI automation project.

# Part M: Advanced KPI Engineering Concepts

## 37.62 Cohort analysis

A cohort is a group of users sharing a common characteristic or starting event.

For example, customers who subscribed in August form the August acquisition cohort.

Customer retention cohort analysis

| Cohort | M0 | M1 | M2 | M3 | M4 |
| --- | --- | --- | --- | --- | --- |
| Aug | 100% | 90% | 82% | 75% | 70% |
| Sep | 100% | 93% | 85% | 80% | — |
| Oct | 100% | 95% | 88% | — | — |
| Nov | 100% | 96% | — | — | — |
| Dec | 100% | — | — | — | — |

Synthetic data. M0 represents acquisition month; subsequent columns represent completed months since acquisition. Unobserved periods are blank, not zero.

Cohort analysis helps distinguish whether newer customers are retaining better than older customers.

You could apply cohort analysis to subscriptions, feature adoption, customer retention and trial conversion.

## 37.63 Segmentation

Segmentation divides data into meaningful groups.

For an AI SaaS platform, possible segments include subscription plan, organization size, geographical region, AI module, model provider and document type.

Instead of reporting only overall customer churn, management can investigate churn separately for Basic, Professional and Enterprise subscribers.

## 37.64 Weighted averages

Suppose:

| Module | Requests | Average latency |
| --- | --- | --- |
| Ask | 1,000 | 2 seconds |
| Interact | 100 | 10 seconds |

Incorrect overall average:

\\[ \frac{2+10}{2}=6s \\]

Correct request-weighted average:

\\[ \frac{1000\times2+100\times10}{1100}=2.73s \\]

This is particularly important when aggregating precomputed dashboard metrics.

However, percentiles such as P95 cannot generally be combined through an ordinary weighted average. You need the underlying observations or an appropriate mergeable distribution representation.

## 37.65 Simpson's paradox

Simpson's paradox occurs when a pattern observed within separate groups reverses after combining the groups.

Consider two document extraction models.

| Document type | Model A success | Model B success |
| --- | --- | --- |
| Digital PDFs | 95/100 = 95% | 900/1,000 = 90% |
| Scanned PDFs | 700/1,000 = 70% | 60/100 = 60% |
| Overall | 795/1,100 = 72.27% | 960/1,100 = 87.27% |

Model A performs better within both document categories but worse overall because it processes a much larger proportion of difficult scanned documents.

This demonstrates why model comparisons should use matched evaluation datasets or appropriately stratified analysis.

## 37.66 Vanity metrics vs actionable metrics

| Vanity metric | More actionable metric |
| --- | --- |
| Total registered users | Active paying users |
| Total downloads | Activated and retained users |
| Total LLM calls | Successfully completed user tasks |
| Total tokens consumed | Cost per successful task |
| Total documents discovered | Unique validated documents ingested |
| Website impressions | Qualified leads and conversion |
| Total employee activity | Quality-adjusted business outcomes |

A large number is not necessarily evidence of good business performance.

## 37.67 KPI aggregation mistakes

| Mistake | Correct approach |
| --- | --- |
| Averaging profit margins | Divide aggregate profit by aggregate revenue |
| Adding daily closing balances | Use the appropriate period-end balance |
| Counting provider calls as user sessions | Count distinct session IDs |
| Comparing incomplete and complete months | Compare equivalent reporting periods |
| Treating missing data as zero | Preserve missingness unless zero is justified |
| Comparing unmatched customer cohorts | Align cohort definitions |
| Summing amounts after a one-to-many join | Aggregate at the correct grain |
| Averaging P95 values | Calculate from appropriate combined distribution data |
| Combining multiple currencies | Convert using a defined exchange-rate policy |

# Part N: Implementing a KPI Calculation Engine in Python

## 37.68 Create reusable financial KPI functions

```python
from decimal import Decimaldef safe_ratio(numerator, denominator):    numerator = Decimal(str(numerator))    denominator = Decimal(str(denominator))    if denominator == 0:        return None    return numerator / denominatordef percentage(numerator, denominator):    ratio = safe_ratio(numerator, denominator)    return ratio * 100 if ratio is not None else Nonedef growth_rate(current, previous):    if previous <= 0:        return None    return percentage(        current - previous,        previous    )def calculate_financial_kpis(    revenue,    expenses,    target,
```

Usage:

```python
result = calculate_financial_kpis(    revenue=3500000,    expenses=3100000,    target=5500000,    previous_revenue=5000000)print(result)
```

Expected results, rounded for display:

| KPI | Result |
| --- | --- |
| Revenue | ₹35,00,000 |
| Expenses | ₹31,00,000 |
| Profit | ₹4,00,000 |
| Profit margin | 11.43% |
| Target achievement | 63.64% |
| Revenue growth | '-30% |
| Target variance | '-₹20,00,000 |

The growth function deliberately returns None for a nonpositive baseline. Businesses should define how growth is represented when the previous value is zero or negative.

## 37.69 Implement a SaaS KPI calculator

```python
def calculate_saas_kpis(    starting_customers,    churned_customers,    starting_mrr,    new_mrr,    expansion_mrr,    contraction_mrr,    churned_mrr,    reactivation_mrr=0):    ending_mrr = (        starting_mrr        + new_mrr        + expansion_mrr        + reactivation_mrr        - contraction_mrr        - churned_mrr    )    gross_retained_mrr = (        starting_mrr        - contraction_mrr        - churned_mrr    )    net_retained_mrr = (        gross_retained_mrr        + expansion_mrr    )    return {        "mrr": ending_mrr,        "arr": ending_mrr * 12,        "customer_churn": percentage(            churned_customers,
```

This example assumes expansion, contraction and churn are measured for the starting subscription cohort.

## 37.70 Calculate business KPIs using SQL

Suppose PostgreSQL contains a sales table with revenue, expenses, region and transaction date.

```sql
SELECT
    region,

    SUM(revenue) AS total_revenue,

    SUM(expenses) AS total_expenses,

    SUM(revenue) - SUM(expenses)
        AS total_profit,

    ROUND(
        100.0 *
        (SUM(revenue) - SUM(expenses))
        / NULLIF(SUM(revenue), 0),
        2
    ) AS profit_margin

FROM sales

WHERE transaction_date >= '2026-11-01'
  AND transaction_date < '2026-12-01'

GROUP BY region

ORDER BY total_profit DESC;
```

Important concepts used here include aggregation, filtering, grouping, handling zero denominators and calculating ratios after aggregation.

## 37.71 Calculate MoM growth using SQL window functions

```sql
WITH monthly_sales AS (

    SELECT
        DATE_TRUNC(
            'month',
            transaction_date
        ) AS month,

        SUM(revenue) AS revenue

    FROM sales

    GROUP BY 1
),

comparison AS (

    SELECT
        month,

        revenue,

        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_revenue

    FROM monthly_sales
)

SELECT
    month,
    revenue,
    previous_revenue,

    CASE
        WHEN previous_revenue > 0
        THEN ROUND(
            100.0 *
            (revenue - previous_revenue)
            / previous_revenue,
            2
        )
        ELSE NULL
    END AS growth_pct

FROM comparison

ORDER BY month;
```

If a month has no transactions, it may be absent from this result. A production implementation should use a complete calendar dimension or generate missing reporting periods so that LAG() compares consecutive calendar months rather than merely consecutive available records.

# Part O: Practical Project — Comprehensive Business KPI Dashboard

## 37.72 Design a multi-department dashboard

Management should be able to select a department and view its relevant KPIs rather than navigating through unrelated information.

Executive KPI Dashboard

November 2026 · Illustrative business data

FinanceSaaSOperationsAI Usage

Revenue₹35L

−30% MoM

Net profit₹4L

−80% MoM

Profit margin11.43%

−28.57 pp

Target achievement63.64%

Below target

Monthly revenue

Unit: ₹ lakh

Management insight

Revenue and profitability declined in November. Investigate regional sales and operating expenses.

Switch departments to explore different KPI categories. The insights are predefined educational examples, not live AI-generated analyses.

## 37.73 Design a central KPI registry

Rather than implementing different business formulas independently in every API and dashboard, create a centralized registry.

```python
from dataclasses import dataclassfrom typing import Callable@dataclass(frozen=True)class MetricDefinition:    name: str    description: str    unit: str    direction: str    calculate: CallableMETRICS = {    "profit_margin": MetricDefinition(        name="Profit Margin",        description="Profit relative to revenue",        unit="percentage",        direction="higher_is_better",        calculate=lambda data: percentage(            data["revenue"] - data["expenses"],            data["revenue"]        )    ),    "failure_rate": MetricDefinition(        name="Processing Failure Rate",        description="Failed terminal jobs",        unit="percentage",        direction="lower_is_better",        calculate=lambda data: percentage(            data["failed"],            data["completed"] + data["failed"]        )
```

This allows your dashboards, AI agents and automated reports to reuse the same approved business definitions.

## 37.74 Integrate the KPI engine with an AI agent

User asks a business question

Why did profitability decline?

LLM identifies analytical intent

Profit margin and period comparison

KPI registry selects approved metrics

Revenue, expenses, profit and growth

SQL / Python calculates metrics

Deterministic and validated calculations

Analytical tools investigate contributors

Regional and product-level breakdown

LLM generates explanation

Verified findings and investigation suggestions

Dashboard displays results

Charts, tables, alerts and report exports

This architecture would be particularly useful for your proposed AI business analyst portfolio project.

# Part P: Important Interview Questions and Answers

| Interview question | Interview-ready answer |
| --- | --- |
| What is a KPI? | A measurable indicator connected to an important business objective. |
| Metric vs KPI? | A metric measures a value; a KPI measures performance against an important objective. |
| What is revenue? | Income earned from business activities under applicable recognition rules. |
| What is gross profit? | Revenue minus cost of goods sold or applicable cost of revenue. |
| What is EBITDA? | Earnings before interest, taxes, depreciation and amortization. |
| What is net profit? | Earnings remaining after applicable expenses, interest and taxes. |
| What is profit margin? | Profit divided by revenue, expressed as a percentage. |
| What is cash flow? | Actual cash inflows and outflows. |
| CAPEX vs OPEX? | Investment in qualifying long-term assets versus ongoing operational expenditure. |
| What is working capital? | Current assets minus current liabilities. |
| What is MRR? | Normalized monthly recurring subscription revenue. |
| What is ARR? | Annualized recurring revenue run rate. |
| What is ARPU? | Average revenue per user. |
| What is churn? | Loss of customers or recurring revenue over a defined period. |
| What is retention? | Proportion of a starting cohort retained. |
| What is GRR? | Recurring revenue retention excluding expansion. |
| What is NRR? | Recurring revenue retention including expansion from existing customers. |
| Can NRR exceed 100%? | Yes, when expansion exceeds contraction and churn. |
| What is CAC? | Cost of acquiring a new customer. |
| What is LTV? | Estimated lifetime economic value of a customer. |
| What is AOV? | Average order value. |
| What is CTR? | Clicks divided by impressions. |
| What is CPC? | Advertising spend divided by clicks. |
| What is CPA? | Advertising spend divided by attributed acquisitions. |
| What is ROAS? | Attributed revenue divided by advertising spend. |
| What is ROI? | Net economic benefit relative to investment. |
| What is CAGR? | Equivalent compounded annual growth rate. |
| What is attrition? | Employee departures relative to a defined workforce base. |
| What is throughput? | Completed work per unit of time. |
| What is TAT? | Total elapsed turnaround time for an operation. |
| What is CSAT? | Customer satisfaction score. |
| What is NPS? | Percentage of promoters minus percentage of detractors. |
| What is inventory turnover? | Cost of goods sold divided by average inventory. |
| What is RPM? | Requests per minute. |
| What is TPM? | Tokens per minute. |
| What is TTFT? | Time to first token. |
| What is cost per successful task? | Total relevant expenditure divided by successfully completed tasks. |
| What is cohort analysis? | Analysis of groups sharing a common starting event or characteristic. |
| What is a vanity metric? | A metric that appears impressive but has limited decision-making value. |
| What is a KPI registry? | A centralized collection of approved metric definitions and calculations. |

# Part Q: Scenario-Based Interview Questions

## Scenario 1: Revenue increased, but profit decreased. Why?

Suggested answer:

I would investigate whether cost of revenue, operating expenses, discounts or customer acquisition costs increased faster than revenue. I would compare gross margin, operating margin and net margin across periods and then perform a departmental or product-level breakdown.

Revenue growth alone does not guarantee profitability.

## Scenario 2: Your SaaS application has growing MRR but high customer churn

New subscriptions may be compensating for losses from existing customers. I would analyze new MRR separately from expansion, contraction and churned MRR.

I would also calculate GRR, NRR and cohort retention to understand whether the business is dependent on continually acquiring new customers.

## Scenario 3: LLM usage increased by 50%. Is that good or bad?

It depends on the associated business outcomes. Higher usage could indicate increased customer adoption, but it could also result from inefficient prompts, retries, excessive context or duplicate processing.

I would examine active users, successful tasks, revenue, token consumption per task and inference costs together.

## Scenario 4: Management asks which AI model is the cheapest

I would compare more than token prices. I would evaluate extraction accuracy, success rate, latency, retry frequency and cost per successful task using the same representative dataset.

The model with the lowest token price may not be the most economical overall.

## Scenario 5: Two dashboards display different success rates

I would investigate the numerator, denominator, time window, cancellation handling and underlying fact-table grain.

I would establish a centralized KPI definition so that both dashboards calculate the same metric consistently.

## Scenario 6: An AI agent claims that marketing expenditure caused revenue growth

I would distinguish correlation from causation. Historical analytics can identify an association, but establishing causal impact may require controlled experiments, appropriate attribution methods or further statistical analysis.

The AI should describe the evidence and its limitations.

## Scenario 7: How would you demonstrate the business value of your AI automation project?

I would measure the manual process baseline, processing time, human effort, error rates and operating costs.

After automation, I would compare equivalent workloads and calculate time saved, cost per successful task, quality improvements, ROI and payback period.

I would distinguish potential productivity gains from realized financial savings.

## Scenario 8: How would you build a dashboard for senior management?

I would first understand the organization's objectives and identify the KPIs associated with those objectives.

I would implement standardized metric definitions, validated data pipelines and appropriate reporting dimensions. The dashboard would provide executive summaries, period comparisons, target tracking, exception alerts and drill-down capabilities.

AI could provide explanations and natural-language interaction using verified underlying data.

# Part R: Relating KPIs to Your Professional Experience

| Your project or feature | Relevant KPIs |
| --- | --- |
| LLM usage dashboard | RPM, TPM, average tokens per request |
| Ask, Interact and Draft | Feature adoption and module-wise consumption |
| Billing system | MRR, ARR, churn, subscription utilization |
| Organization token pool | Quota utilization and consumption |
| Claude batch processing | Completion rate and cost per successful request |
| Interact streaming | TTFT, TPOT, P95 latency |
| Judicial data ingestion | Throughput and completion rate |
| Judicial deduplication | Duplicate rate and inference savings |
| OCR benchmarks | CER, WER and cost per page |
| Nemotron extraction | Field accuracy and schema validity |
| JSON repair | Parsing failure and recovery rates |
| OpenSearch synchronization | Indexing success and data freshness |
| Contract lifecycle management | Approval TAT, renewal rate, overdue contracts |
| Litigation management | Pending cases, hearing compliance and case aging |
| OfflineLM | Tokens per second, RAM usage and model loading time |

Interview-ready explanation

My background is in AI engineering, where I have worked with usage analytics, document-processing metrics, token consumption, batch processing and large-scale judicial data workflows.

I understand how technical metrics can be converted into meaningful business KPIs, including processing efficiency, success rates, resource utilization and cost per successful task.

I can implement deterministic KPI calculations using Python and SQL, build interactive dashboards and integrate LLMs to generate management insights.

I would maintain standardized metric definitions, appropriate aggregation logic and data validation to ensure that management receives accurate and actionable information.

Distinguish the analytics you have already implemented from proposed dashboard enhancements when discussing your experience.

# Revision Cheat Sheet

| Category | Must-know KPIs |
| --- | --- |
| Finance | Revenue, gross profit, EBITDA, net profit, cash flow |
| Growth | MoM, YoY, QoQ, CAGR |
| SaaS | MRR, ARR, ARPU, GRR, NRR |
| Customers | CAC, LTV, churn, retention |
| Sales | Conversion, AOV, win rate, target achievement |
| Marketing | CTR, CPC, CPA, ROAS |
| HR | Attrition, attendance, utilization, productivity |
| Operations | Throughput, TAT, success rate, backlog |
| Support | CSAT, NPS, FCR, SLA compliance |
| Inventory | Turnover, stockout rate, DIO |
| AI | RPM, TPM, TTFT, TPS, P95 latency |
| AI quality | Accuracy, groundedness, task success |
| Automation | ROI, payback period, hours saved |

All financial figures, thresholds, pricing assumptions and dashboards in this lesson are illustrative. The Python and SQL examples have not been independently executed here. Actual business KPI definitions should be agreed upon with the relevant stakeholders.

# Preparation Progress

Overall interview preparation77.08%

37 of 48 topics completed

Phase 1: AI and Automation

17/17

Phase 2: Python Development

17/17

Phase 3: Dashboard and MIS

3/14

# Next: Topic 38 — Exploratory Data Analysis (EDA)

| Upcoming concept | What you will learn |
| --- | --- |
| EDA fundamentals | Understand unfamiliar datasets |
| Data profiling | Automatically examine data characteristics |
| Univariate analysis | Analyze individual variables |
| Bivariate analysis | Analyze relationships between two variables |
| Multivariate analysis | Analyze multiple variables |
| Frequency distribution | Understand occurrence patterns |
| Histograms | Visualize numerical distributions |
| Box plots | Identify spread and potential outliers |
| Scatter plots | Understand variable relationships |
| Correlation matrix | Measure associations |
| Skewness | Understand distribution asymmetry |
| Kurtosis | Understand tail behaviour |
| Outlier detection | IQR, Z-score and Isolation Forest |
| Missing-value analysis | Identify data completeness problems |
| Time-series exploration | Trends and seasonality |
| Pareto analysis | Identify major contributors |
| Segmentation | Discover business patterns |
| Root-cause investigation | Analyze declining performance |
| Automated EDA | Python-based profiling reports |
| AI-powered EDA | Autonomous data exploration agents |
| Practical project | Automatically analyze an unfamiliar business dataset |
