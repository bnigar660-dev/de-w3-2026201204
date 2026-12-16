# load.py : CSV-leri DuckDB ulduz sxemine yukleyir (ID 2026201204)
import pandas as pd
from sqlalchemy import create_engine, text

ID = 2026201204
DOM = "kitabxana"

engine = create_engine("duckdb:///library.duckdb")

people = pd.read_csv(f"{DOM}_people_{ID}.csv")
items = pd.read_csv(f"{DOM}_items_{ID}.csv")
events = pd.read_csv(f"{DOM}_events_{ID}.csv")

with engine.begin() as conn:
    # 1) dim_date: 2026-01-01 ... 2026-12-31, bir INSERT ... SELECT ile
    conn.execute(text("""
        INSERT INTO dim_date (date_key, full_date, year, month, day, weekday)
        SELECT CAST(strftime(d, '%Y%m%d') AS INTEGER),
               CAST(d AS DATE),
               year(d), month(d), day(d), isodow(d)
        FROM range(DATE '2026-01-01', DATE '2027-01-01', INTERVAL 1 DAY) AS t(d)
    """))

    # 2) dim_branch: eventlerde ve people-da gorunen filiallar
    branches = sorted(set(events["branch"]) | set(people["branch"]))
    for i, b in enumerate(branches, start=1):
        conn.execute(
            text("INSERT INTO dim_branch (branch_key, branch_name) VALUES (:k, :n)"),
            {"k": i, "n": b},
        )

    # 3) dim_item: item_key = item_id
    conn.execute(
        text("""INSERT INTO dim_item (item_key, item_id, title, category, price)
                VALUES (:item_id, :item_id, :title, :category, :price)"""),
        items.to_dict("records"),
    )

    # 4) dim_person: baslangic versiyasi (SCD 2 novbeti addimda)
    conn.execute(
        text("""INSERT INTO dim_person
                    (person_key, person_id, name, branch, plan,
                     valid_from, valid_to, is_current)
                VALUES (:person_id, :person_id, :name, :branch, :plan,
                        DATE '2026-01-01', DATE '9999-12-31', TRUE)"""),
        people.to_dict("records"),
    )

    # 5) fact_loan: branch adi -> branch_key, tarix -> date_key
    bkey = {b: i for i, b in enumerate(branches, start=1)}
    rows = [
        {
            "loan_key": int(r.event_id),
            "date_key": int(r.event_date.replace("-", "")),
            "person_key": int(r.person_id),
            "item_key": int(r.item_id),
            "branch_key": bkey[r.branch],
            "quantity": int(r.quantity),
        }
        for r in events.itertuples()
    ]
    conn.execute(
        text("""INSERT INTO fact_loan
                    (loan_key, date_key, person_key, item_key, branch_key, quantity)
                VALUES (:loan_key, :date_key, :person_key, :item_key,
                        :branch_key, :quantity)"""),
        rows,
    )

    # 6) setir saylari
    for t in ["dim_date", "dim_branch", "dim_item", "dim_person", "fact_loan"]:
        n = conn.execute(text(f"SELECT COUNT(*) FROM {t}")).scalar()
        print(f"{t}: {n}")