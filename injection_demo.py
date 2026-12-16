# injection_demo.py : SQL injection nümayişi (yalniz lokal test bazasi)
import duckdb

con = duckdb.connect("library.duckdb", read_only=True)

def search_vulnerable(branch):
    # PIS: setir birlesdirme
    sql = f"SELECT person_id, name, branch FROM dim_person WHERE branch = '{branch}' AND is_current"
    return con.execute(sql).fetchall()

def search_safe(branch):
    # DUZGUN: parametrli sorgu
    return con.execute(
        "SELECT person_id, name, branch FROM dim_person WHERE branch = ? AND is_current",
        [branch],
    ).fetchall()

normal = "Xətai"
attack = "x' OR '1'='1"

print("Normal giris (vulnerable):", len(search_vulnerable(normal)), "setir")
print("Hucum (vulnerable):       ", len(search_vulnerable(attack)), "setir  <- butun cari oxucular sizdi")
print("Normal giris (safe):      ", len(search_safe(normal)), "setir")
print("Hucum (safe):             ", len(search_safe(attack)), "setir  <- 0, giris sadəcə mətn kimi axtarıldı")