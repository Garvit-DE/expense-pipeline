import sqlite3

conn = sqlite3.connect("expenses.db")
for row in conn.execute("SELECT * FROM expenses"):
	print(row)
conn.close()