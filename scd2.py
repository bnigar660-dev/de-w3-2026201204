# scd2.py : changes faylini dim_person-a SCD tip 2 kimi tetbiq edir (ID 2026201204)
import pandas as pd
from sqlalchemy import create_engine, text

ID = 2026201204
DOM = "kitabxana"

engine = create_engine("duckdb:///library.duckdb")
changes = pd.read_csv(f"{DOM}_changes_{ID}.csv")
changes = changes.sort_values(["person_id", "changed_at"])

# A) faktlari kenara qoy (DuckDB FK mehdudiyyetine gore ayri tranzaksiya)
with engine.begin() as conn:
    conn.execute(text("CREATE TABLE fact_backup AS SELECT * FROM fact_loan"))
    conn.execute(text("DELETE FROM fact_loan"))

# B) SCD 2: dim_person-u yenile
with engine.begin() as conn:
    next_key = 801  # 1..800 ilk versiyalardir
    for r in changes.itertuples():
        conn.execute(
            text("""UPDATE dim_person
                    SET valid_to = CAST(:d AS DATE) - 1,
                        is_current = FALSE
                    WHERE person_id = :pid AND is_current = TRUE"""),
            {"d": r.changed_at, "pid": int(r.person_id)},
        )
        conn.execute(
            text("""INSERT INTO dim_person
                        (person_key, person_id, name, branch, plan,
                         valid_from, valid_to, is_current)
                    SELECT :k, person_id, name, :b, :p,
                           CAST(:d AS DATE), DATE '9999-12-31', TRUE
                    FROM dim_person
                    WHERE person_id = :pid AND valid_from = DATE '2026-01-01'"""),
            {"k": next_key, "b": r.new_branch, "p": r.new_plan,
             "d": r.changed_at, "pid": int(r.person_id)},
        )
        next_key += 1

# C) faktlari geri yukle: her goturme tarixinde qüvvede olan versiyaya bagla
with engine.begin() as conn:
    conn.execute(text("""
        INSERT INTO fact_loan (loan_key, date_key, person_key, item_key, branch_key, quantity)
        SELECT b.loan_key, b.date_key, v.person_key, b.item_key, b.branch_key, b.quantity
        FROM fact_backup AS b
        JOIN dim_person AS p0 ON p0.person_key = b.person_key
        JOIN dim_person AS v  ON v.person_id = p0.person_id
        JOIN dim_date   AS d  ON d.date_key = b.date_key
        WHERE d.full_date BETWEEN v.valid_from AND v.valid_to
    """))
    conn.execute(text("DROP TABLE fact_backup"))

    print("dim_person:", conn.execute(text("SELECT COUNT(*) FROM dim_person")).scalar())
    print("cari versiyalar:", conn.execute(text(
        "SELECT COUNT(*) FROM dim_person WHERE is_current")).scalar())
    print("fact_loan:", conn.execute(text("SELECT COUNT(*) FROM fact_loan")).scalar())
    print("deyisiklik, amma eyni filial+plan:", conn.execute(text("""
        SELECT COUNT(*) FROM dim_person a JOIN dim_person b
          ON a.person_id = b.person_id AND a.valid_to + 1 = b.valid_from
        WHERE a.branch = b.branch AND a.plan = b.plan""")).scalar())