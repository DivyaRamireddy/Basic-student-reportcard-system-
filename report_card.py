def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

print("📚 Student Report Card System")

students = {}

n = int(input("How many students? "))

for i in range(n):
    name = input(f"\nEnter name of student {i+1}: ")
    subjects = {}

    m = int(input(f"How many subjects for {name}? "))

    total = 0
    for j in range(m):
        subject = input(f"Enter subject {j+1} name: ")
        marks = float(input(f"Enter marks for {subject}: "))
        subjects[subject] = marks
        total += marks

    avg = total / m
    grade = calculate_grade(avg)
    students[name] = {
        "subjects": subjects,
        "average": avg,
        "grade": grade
    }

print("\n📊 Final Report Cards:")
for name, data in students.items():
    print(f"\n{name}:")
    for subject, marks in data["subjects"].items():
        print(f"  {subject}: {marks}")
    print(f"  Average: {data['average']:.2f}")
    print(f"  Grade: {data['grade']}")
