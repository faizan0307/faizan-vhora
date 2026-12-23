students = {
    "arsh": 85,
    "faiz": 70,
    "Priya": 92,
    "sonal": 65,
    "viran": 78
}

result = {name: marks for name, marks in students.items() if marks > 75}

print(result)
