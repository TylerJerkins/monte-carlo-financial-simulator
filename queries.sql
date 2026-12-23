CREATE DATABASE IF NOT EXISTS finance_sim;

CREATE TABLE IF NOT EXISTS finance_sim.top_stocks (
    symbol        VARCHAR(32) PRIMARY KEY,
    company_name  VARCHAR(255) NOT NULL,
    market_cap    BIGINT UNSIGNED NOT NULL,
    price_usd     DECIMAL(16, 4) NOT NULL,
    refreshed_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
)