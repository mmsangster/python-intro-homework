import os
import csv

path = os.path.join("data","messy_data.csv" )

parsed = []
errors = []

total_rows = 0

try:
    with open(path, "r") as file:
        reader = csv.DictReader(file)
        for row_number, row in enumerate(reader, start=1):
            total_rows += 1
            
            if None in row:
                errors.append(f"Row {row_number}: Extra column detected - skipped.")
                continue

            try:
                name = row["name"]
                category = row["category"]
                amount = float(row["amount"])

                if not name.strip() or not category.strip():
                    raise ValueError("Missing name or category")

                parsed.append({
                    "name": name,
                    "category": category,
                    "amount": amount
                    })

            except ValueError as e:
                errors.append(f"Row {row_number}: ValueError - {e}")

            except KeyError as e:
                errors.append(f"Row {row_number}: KeyError - Missing column {e}")

        

except FileNotFoundError as e:
    print(f"Could not read file: {e}")
    exit()

print("\n===CSV Report===")

print(f"Rows attempted: {total_rows}")
print(f"Rows parsed: {len(parsed)}")
print(f"Rows skipped: {len(errors)}")

print("\nSkipped rows:")
for error in errors:
    print(error)

print("\nClean data:")
for row in parsed:
    print(f"{row["name"]}  |  {row["category"]}  |  {row["amount"]:.2f}")