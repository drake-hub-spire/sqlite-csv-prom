import csv, sqlite3, sys

con = sqlite3.connect(sys.argv[1])
con.execute("CREATE TABLE IF NOT EXISTS items (k TEXT, v TEXT)")
ok, bad = 0, 0
for row in csv.reader(sys.stdin):
    if len(row) != 2: bad += 1; continue
    con.execute("INSERT INTO items VALUES (?, ?)", row)
    ok += 1
con.commit()
print(f"sqlite_csv_rows_imported_total {ok}", flush=True)
print(f"sqlite_csv_rows_rejected_total {bad}", flush=True)