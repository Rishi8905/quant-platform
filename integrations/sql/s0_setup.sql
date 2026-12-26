-- Topic: S0 setup (database, user, first table). Run in Workbench as root.

-- Create the project's database; skip if it already exists.
CREATE DATABASE IF NOT EXISTS quant_platform;

-- Login for Python, usable only from this laptop.
-- Keep CHANGE_ME here: never save a real password in a public repo.
CREATE USER IF NOT EXISTS 'quant_user'@'localhost' IDENTIFIED BY 'CHANGE_ME';

-- Full rights, but only on this project's database.
GRANT ALL PRIVILEGES ON quant_platform.* TO 'quant_user'@'localhost';

-- Make later commands apply to this database.
USE quant_platform;

-- One row per stock per trading day.
CREATE TABLE IF NOT EXISTS prices (
    date   DATE        NOT NULL,  -- trading day
    ticker VARCHAR(20) NOT NULL,  -- stock code, e.g. TCS.NS
    close  DOUBLE      NOT NULL,  -- closing price
    PRIMARY KEY (date, ticker)    -- this pair cannot repeat
);