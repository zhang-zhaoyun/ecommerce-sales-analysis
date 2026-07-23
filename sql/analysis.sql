-- E-Commerce Sales Analysis
-- Compatible with SQLite, PostgreSQL, and most SQL databases
-- after importing data/sales.csv into a table named sales.

-- 1. Overall KPI summary
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(revenue) / COUNT(DISTINCT order_id), 2) AS average_order_value,
    ROUND(100.0 * AVG(returned), 2) AS return_rate_pct
FROM sales;

-- 2. Monthly revenue and profit trend
SELECT
    SUBSTR(order_date, 1, 7) AS month,
    ROUND(SUM(revenue), 2) AS monthly_revenue,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM sales
GROUP BY SUBSTR(order_date, 1, 7)
ORDER BY month;

-- 3. Category performance
SELECT
    category,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(100.0 * SUM(profit) / SUM(revenue), 2) AS profit_margin_pct
FROM sales
GROUP BY category
ORDER BY profit DESC;

-- 4. Regional performance ranking
SELECT
    region,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    RANK() OVER (ORDER BY SUM(revenue) DESC) AS revenue_rank
FROM sales
GROUP BY region
ORDER BY revenue_rank;

-- 5. Sales channel return rate
SELECT
    sales_channel,
    COUNT(*) AS order_lines,
    SUM(returned) AS returned_orders,
    ROUND(100.0 * AVG(returned), 2) AS return_rate_pct
FROM sales
GROUP BY sales_channel
ORDER BY return_rate_pct DESC;

-- 6. Top 5 products by profit
SELECT
    product,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY product
ORDER BY profit DESC
LIMIT 5;

-- 7. Customer segment analysis
SELECT
    customer_segment,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(AVG(revenue), 2) AS avg_order_revenue,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM sales
GROUP BY customer_segment
ORDER BY total_revenue DESC;
