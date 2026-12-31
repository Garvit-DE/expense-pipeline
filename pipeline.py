import csv
import sqlite3

def extract(path):
	with open(path, newline="") as file:
		return list(csv.DictReader(file))

def transform(rows):
	clean = []
	seen = set()
	for row in rows:
		try:
			amount = float(row["amount"])
		except ValueError:
			continue
		category = row["category"].strip().title()
		record = (row["date"], category, amount)
		if record not in seen:
			seen.add(record)
			clean.append(record)
	return clean

#for record in transform(extract("expenses.csv")):
#	print(record) #simple create a view in memory of the cleaned records

def load(records, db_path):
	conn = sqlite3.connect(db_path)
	with conn:
		conn.execute("""
			CREATE TABLE IF NOT EXISTS expenses (
				date TEXT,
				category TEXT,
				amount REAL	
			)
		""")
		conn.execute("DELETE FROM expenses")
		conn.executemany("INSERT INTO expenses VALUES (?, ?, ?)", records)
	conn.close()

records = transform(extract("expenses.csv"))
load(records, "expenses.db")
print(f"Saved {len(records)} records to expenses.db")