-- schema.sql : Kitabxana ulduz sxemi (ID 2026201204), DuckDB

CREATE SEQUENCE IF NOT EXISTS seq_person_key START 1;

CREATE TABLE dim_date (
    date_key  INTEGER  PRIMARY KEY,          -- YYYYMMDD, mes. 20260315
    full_date DATE     NOT NULL UNIQUE,
    year      SMALLINT NOT NULL,
    month     SMALLINT NOT NULL CHECK (month BETWEEN 1 AND 12),
    day       SMALLINT NOT NULL CHECK (day BETWEEN 1 AND 31),
    weekday   SMALLINT NOT NULL CHECK (weekday BETWEEN 1 AND 7)
);

CREATE TABLE dim_branch (
    branch_key  INTEGER PRIMARY KEY,
    branch_name VARCHAR NOT NULL UNIQUE
);

CREATE TABLE dim_item (
    item_key INTEGER PRIMARY KEY,
    item_id  INTEGER NOT NULL UNIQUE,        -- biznes acari
    title    VARCHAR NOT NULL,
    category VARCHAR NOT NULL CHECK (category IN ('A','B','C','D')),
    price    DECIMAL(8,2) NOT NULL CHECK (price > 0)
);

CREATE TABLE dim_person (                    -- SCD tip 2
    person_key INTEGER PRIMARY KEY DEFAULT nextval('seq_person_key'),
    person_id  INTEGER NOT NULL,             -- biznes acari (tekrar ola biler)
    name       VARCHAR NOT NULL,
    branch     VARCHAR NOT NULL,
    plan       VARCHAR NOT NULL CHECK (plan IN ('standart','premium')),
    valid_from DATE    NOT NULL,
    valid_to   DATE    NOT NULL DEFAULT DATE '9999-12-31',
    is_current BOOLEAN NOT NULL,
    CHECK (valid_to >= valid_from),
    UNIQUE (person_id, valid_from)
);

CREATE TABLE fact_loan (
    loan_key   INTEGER PRIMARY KEY,          -- event_id
    date_key   INTEGER  NOT NULL REFERENCES dim_date(date_key),
    person_key INTEGER  NOT NULL REFERENCES dim_person(person_key),
    item_key   INTEGER  NOT NULL REFERENCES dim_item(item_key),
    branch_key INTEGER  NOT NULL REFERENCES dim_branch(branch_key),
    quantity   SMALLINT NOT NULL CHECK (quantity BETWEEN 1 AND 4)
);