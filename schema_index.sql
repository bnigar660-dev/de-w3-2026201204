CREATE INDEX idx_fact_person ON fact_loan (person_key);
CREATE INDEX idx_person_pid  ON dim_person (person_id);