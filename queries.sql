-- SQL queries for the sample sales table (table name: sales)
SELECT SUM(revenue_inr) AS total_revenue, SUM(profit_inr) AS total_profit FROM sales;
SELECT product, SUM(quantity) AS units, SUM(revenue_inr) AS revenue FROM sales GROUP BY product ORDER BY revenue DESC;
SELECT region, SUM(revenue_inr) AS revenue FROM sales GROUP BY region ORDER BY revenue DESC;
SELECT strftime('%Y-%m', date) AS month, SUM(quantity) AS units, SUM(revenue_inr) AS revenue FROM sales GROUP BY month ORDER BY month;
SELECT customer_type, SUM(revenue_inr) AS revenue FROM sales GROUP BY customer_type ORDER BY revenue DESC;
