import csv
import json
import os

input_csv = "users.csv"
output_json = "users.json"


if not os.path.exists(input_csv):
    sample_data = [
        ["name", "email", "age"],
        ["Bilal", "bilal@example.com", "17"],
        ["Zain", "zain@example.com", "25"],
        ["Maya", "maya@example.com", "22"],
        ["Nida", "nida@example.com", "18"]
    ]
    with open(input_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(sample_data)
    print("Created sample users.csv ✅")

selected_users = []

with open(input_csv, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            age = int(row["age"])
        except:
            continue
        if age > 18:
            selected_users.append(row)

with open(output_json, "w", encoding="utf-8") as f:
    json.dump(selected_users, f, indent=4)

print(f"✅ Wrote {len(selected_users)} users to {output_json}")
