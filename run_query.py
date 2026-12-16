# run_query.py : bir .sql faylini isledib neticenin ilk setirlerini cap edir
import sys
import duckdb

con = duckdb.connect("library.duckdb", read_only=True)
sql = open(sys.argv[1], encoding="utf-8").read()
print(con.execute(sql).fetchdf().head(15).to_string())