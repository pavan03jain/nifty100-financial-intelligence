-- db/schema.sql

-- 1. Sectors (Parent Table)
CREATE TABLE IF NOT EXISTS sectors (
    sector_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sector_name TEXT UNIQUE NOT NULL
);

-- 2. Companies (Parent Table)
CREATE TABLE IF NOT EXISTS companies (
    company_id TEXT PRIMARY KEY,
    company_name TEXT NOT NULL,
    sector_id INTEGER,
    FOREIGN KEY (sector_id) REFERENCES sectors(sector_id)
);

-- 3. Profit and Loss
CREATE TABLE IF NOT EXISTS profitandloss (
    company_id TEXT,
    year INTEGER,
    sales REAL,
    operating_profit REAL,
    net_profit REAL,
    PRIMARY KEY (company_id, year),
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

-- 4. Balance Sheet
CREATE TABLE IF NOT EXISTS balancesheet (
    company_id TEXT,
    year INTEGER,
    total_assets REAL,
    total_liabilities REAL,
    PRIMARY KEY (company_id, year),
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

-- 5. Cash Flow
CREATE TABLE IF NOT EXISTS cashflow (
    company_id TEXT,
    year INTEGER,
    operating_cash_flow REAL,
    PRIMARY KEY (company_id, year),
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

-- 6. Stock Prices
CREATE TABLE IF NOT EXISTS stock_prices (
    company_id TEXT,
    date TEXT,
    close_price REAL,
    volume INTEGER,
    PRIMARY KEY (company_id, date),
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

-- 7. Financial Ratios
CREATE TABLE IF NOT EXISTS financial_ratios (
    company_id TEXT,
    year INTEGER,
    pe_ratio REAL,
    debt_to_equity REAL,
    PRIMARY KEY (company_id, year),
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

-- 8. Peer Groups
CREATE TABLE IF NOT EXISTS peer_groups (
    company_id TEXT,
    peer_id TEXT,
    PRIMARY KEY (company_id, peer_id),
    FOREIGN KEY (company_id) REFERENCES companies(company_id),
    FOREIGN KEY (peer_id) REFERENCES companies(company_id)
);

-- 9. Pros and Cons
CREATE TABLE IF NOT EXISTS prosandcons (
    company_id TEXT,
    type TEXT CHECK(type IN ('PRO', 'CON')),
    description TEXT,
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

-- 10. Documents
CREATE TABLE IF NOT EXISTS documents (
    doc_id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id TEXT,
    year INTEGER,
    doc_type TEXT,
    url TEXT,
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);