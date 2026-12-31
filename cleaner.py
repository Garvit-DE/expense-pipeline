import csv
from datetime import date

def clean_date(value):
	return date.fromisoformat(value.strip()).isoformat()

def clean_text(value):
	if not value.strip():
		raise ValueError("Empty text")
	return value.strip().title()

RULES = {"date": clean_date, "category": clean_text, "amount": float}

def clean(rows):
	good, bad, seen = [], [], set()
	for row in rows:
		try:
			result = {col: rule(row[col]) for col, rule in RULES.items()}
			key = tuple(result.values())
			if key in seen:
				raise ValueError("Duplicate row")
			seen.add(key)
			good.append(result)
		except ValueError as error:
			bad.append({**row, "reason": str(error)})
	return good, bad

def save(path, rows, columns):
	with open(path, "w", newline="") as file:
		writer = csv.DictWriter(file, fieldnames=columns)
		writer.writeheader()
		writer.writerows(rows)

with open("expenses.csv", newline="") as file:
	good, bad = clean(csv.DictReader(file))

save("clean.csv", good, list(RULES))
save("rejected.csv", bad, list(RULES) + ["reason"])
print(f"Clean: {len(good)} | Rejected: {len(bad)}")