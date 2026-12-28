import csv

input_file = "practice-data.csv"
output_file = "asset-register.csv"

assets = {}

with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        asset = row["asset"]

        if asset not in assets:
            assets[asset] = {
                "asset": asset,
                "owner": "Not provided",
                "services": set(),
                "total_events": 0
            }

        assets[asset]["services"].add(row["service"])
        assets[asset]["total_events"] += 1

with open(output_file, "w", newline="") as file:
    fields = ["asset", "owner", "services", "total_events"]
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()

    for asset in sorted(assets):
        record = assets[asset]
        record["services"] = "; ".join(sorted(record["services"]))
        writer.writerow(record)

print("Asset Register created successfully!")
print("Total unique assets:", len(assets))
