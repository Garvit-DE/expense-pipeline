import csv

header = ["date", "category", "amount"]

rows = [
	["2026-12-01", "Food", "12.50"],
	["2026-12-02", " food ", "8.00"],
	["2026-12-03", "Transport", "3.20"],
	["2026-12-04", "FOOD", ""],
	["2026-12-05", "Rent", "800"],
	["2026-12-06", "transport", "abc"],
	["2026-12-03", "Transport", "3.20"],
	["", "", ""],
	["2026-12-04", "Entertainment", "-0.23"]
]
with open("expense.csv", "w", newline="") as file:
	writer = csv.writer(file)
	writer.writerow(header)
	writer.writerows(rows)

print("Created expenses.csv")