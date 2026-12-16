# run_explain.py : EXPLAIN ANALYZE planini tam cap edir
import sys
import duckdb

con = duckdb.connect("library.duckdb", read_only=True)
sql = open(sys.argv[1], encoding="utf-8").read()
rows = con.execute(sql).fetchall()
for _, plan in rows:
    print(plan)