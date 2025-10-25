import json


students = [
    {"name": "Ali",    "age": 20, "marks": 85},
    {"name": "Sara",   "age": 19, "marks": 72},
    {"name": "Hassan", "age": 21, "marks": 66},
    {"name": "Ayesha", "age": 18, "marks": 91}
]


with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, indent=4, ensure_ascii=False)

print("Wrote students.json.")


with open("students.json", "r", encoding="utf-8") as f:
    loaded_students = json.load(f)


print("\nStudents with marks > 70:")
for s in loaded_students:
    
    if s.get("marks", 0) > 70:
        print(f"- {s['name']} (age: {s['age']}, marks: {s['marks']})")


json_string = json.dumps(loaded_students, ensure_ascii=False)
print("\nJSON string of file content:")
print(json_string)
