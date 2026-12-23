class_roster = {
    "student1": {
        "name": "vishal",
        "marks": [80, 90, 85]
    },
    "student2": {
        "name": "neha",
        "marks": [75, 85, 95]
    },
    "student3": {
        "name": "Amit",
        "marks": [70, 80, 90]
    }
}

for student in class_roster.values():
    average = sum(student["marks"]) / len(student["marks"])
    print(student["name"], "Average:", average)
