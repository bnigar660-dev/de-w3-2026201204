# time_queries.py : her sorgunun vaxtini olcur
import glob, time
import duckdb

con = duckdb.connect("library.duckdb", read_only=True)
for path in sorted(glob.glob("queries/*.sql")):
    sql = open(path, encoding="utf-8").read()
    best = 1e9
    for _ in range(5):
        t = time.perf_counter()
        con.execute(sql).fetchall()
        best = min(best, time.perf_counter() - t)
    print(f"{best*1000:8.1f} ms  {path}")