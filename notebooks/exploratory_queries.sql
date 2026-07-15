-- notebooks/exploratory_queries.sql

-- 1. Day 06 Manual Review: Fetch 5 random companies and their sectors
SELECT c.company_id, c.company_name, s.sector_name 
FROM companies c
JOIN sectors s ON c.sector_id = s.sector_id
ORDER BY RANDOM() LIMIT 5;

-- 2. Check Year Coverage: How many years of P&L data does each company have?
SELECT company_id, COUNT(year) as total_years_recorded
FROM profitandloss
GROUP BY company_id
HAVING total_years_recorded < 5; -- Flags companies with missing historical data

-- 3. Highest Sales: Top 10 companies by sales in 2023
SELECT c.company_name, p.sales 
FROM profitandloss p
JOIN companies c ON p.company_id = c.company_id
WHERE p.year = 2023
ORDER BY p.sales DESC LIMIT 10;

-- 4. Risk Analysis: Companies with negative operating cash flow in 2023
SELECT c.company_name, cf.operating_cash_flow
FROM cashflow cf
JOIN companies c ON cf.company_id = c.company_id
WHERE cf.year = 2023 AND cf.operating_cash_flow < 0;

-- 5. Market Activity: Find the single day with the highest trading volume
SELECT company_id, date, volume, close_price
FROM stock_prices
ORDER BY volume DESC LIMIT 1;

-- 6. Balance Sheet Drift: Check for extreme asset/liability mismatches
SELECT company_id, year, total_assets, total_liabilities,
       ABS(total_assets - total_liabilities) as mismatch_value
FROM balancesheet
ORDER BY mismatch_value DESC LIMIT 5;

-- 7. Sector Averages: Average Net Profit by Sector in 2022
SELECT s.sector_name, ROUND(AVG(p.net_profit), 2) as avg_net_profit
FROM profitandloss p
JOIN companies c ON p.company_id = c.company_id
JOIN sectors s ON c.sector_id = s.sector_id
WHERE p.year = 2022
GROUP BY s.sector_name
ORDER BY avg_net_profit DESC;

-- 8. Find Peer Groups for a specific company (e.g., COMP001)
SELECT c1.company_name as Target_Company, c2.company_name as Peer_Company
FROM peer_groups pg
JOIN companies c1 ON pg.company_id = c1.company_id
JOIN companies c2 ON pg.peer_id = c2.company_id
WHERE pg.company_id = 'COMP001';

-- 9. Volatility: Max and Min close price for each company
SELECT company_id, MAX(close_price) as all_time_high, MIN(close_price) as all_time_low
FROM stock_prices
GROUP BY company_id LIMIT 10;

-- 10. Data Completeness: Total records across all core financial tables per company
SELECT c.company_id, 
       (SELECT COUNT(*) FROM profitandloss WHERE company_id = c.company_id) as pnl_records,
       (SELECT COUNT(*) FROM balancesheet WHERE company_id = c.company_id) as bs_records,
       (SELECT COUNT(*) FROM cashflow WHERE company_id = c.company_id) as cf_records
FROM companies c LIMIT 10;