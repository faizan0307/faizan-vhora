students = [
    ("Mofik", 88),
    ("Aasim", 95),
    ("Riyaz", 72),
    ("Rehan", 85)
]

# Sort students by marks (highest first)
students.sort(key=lambda student: student[1], reverse=True)

print(students)
