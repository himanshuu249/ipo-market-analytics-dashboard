CREATE TABLE dim_company (
    company_id SERIAL PRIMARY KEY,
    company_name VARCHAR(255) NOT NULL,
    sector VARCHAR(100),
    country VARCHAR(100)
);

CREATE TABLE fact_ipo (
    ipo_id SERIAL PRIMARY KEY,
    company_id INT REFERENCES dim_company(company_id),
    issue_price NUMERIC(12,2),
    listing_price NUMERIC(12,2),
    issue_size NUMERIC(18,2),
    listing_date DATE
);