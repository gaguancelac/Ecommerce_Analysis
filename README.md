# E-Commerce Analytics — Olist Brazil

A SQL + Python analysis of 100,000 Brazilian e-commerce orders across 8 relational 
tables, with an interactive Plotly dashboard and advanced SQL including window functions.

## Dataset
**Source:** Olist Brazilian E-Commerce Public Dataset
- 99,441 orders · 112,650 items · 99,224 reviews · 3,095 sellers
- Date range: 2016–2018
- 8 tables joined via order_id, customer_id, product_id, seller_id

## Tools Used
- **SQL (SQLite)** — 10 queries including RANK() and cumulative SUM() window functions
- **Python** — pandas, matplotlib, seaborn, plotly
- **Jupyter Notebook** — static charts and analysis
- **Plotly** — interactive 6-chart dashboard

## Key Findings
- **Revenue grew from R$46k (Oct 2016) to R$1.1M/month by late 2017** — 
  23x growth in just over a year
- **Health & beauty is the top category** at R$1.23M, followed by watches/gifts 
  and bed/bath/table
- **96.9% of customers only ordered once** — critical retention problem; 
  only 3.1% are repeat buyers, suggesting strong need for loyalty programs
- **Credit card dominates payments** at 76,795 transactions (74%) vs boleto (19%)
- **SP state receives deliveries in 8.8 days** while AM takes 26.4 days — 
  a 3x geographic gap in logistics performance
- **AL state has the highest late delivery rate at 23.9%** vs SP which 
  performs significantly better
- **Cumulative revenue reached R$15.4M** over the 2-year period
- **Books have the highest customer satisfaction** (4.45 avg score) while 
  top revenue categories don't necessarily lead in satisfaction

## Business Recommendations
1. **Launch a repeat-buyer incentive program** — with 96.9% one-time buyers, 
   even converting 5% to repeat customers would significantly boost revenue
2. **Invest in logistics for northern states** — AM, AL, PA have 19-26 day 
   delivery times and highest late rates; warehouse expansion could improve scores
3. **Double down on health & beauty** — highest revenue category with strong 
   order volume; prime candidate for expanded inventory

## Dashboard
Open `output/dashboard.html` in any browser for the full interactive dashboard.