import csv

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

for record in transform(extract("expenses.csv")):
	print(record)