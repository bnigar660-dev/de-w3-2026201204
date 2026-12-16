-- person_key (FK) DuckDB-de avtomatik indekslenir, ona gore yalniz bunlar:
CREATE INDEX idx_person_pid  ON dim_person (person_id);
CREATE INDEX idx_person_name ON dim_person (name);