# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 1
# Question: 1.3

n = int(input("How many students? "))
students = ()

for i in range(n):
    print("\nStudent", i + 1)
    roll = input("Roll no: ")
    name = input("Name: ")
    marks = ()
    for j in range(4):
        m = int(input(f"Marks in subject {j + 1} (0-100): "))
        while m < 0 or m > 100:
            m = int(input("Enter marks between 0 and 100: "))
        marks = marks + (m,)
    students = students + ((roll, name, marks),)

results = []
passed = 0
print(f"\n{'Name':<15}{'Total':<8}{'%':<8}{'Grade'}")

for roll, name, (m1, m2, m3, m4) in students:
    total = m1 + m2 + m3 + m4
    per = total / 4
    if per >= 80:
        grade = "A"
    elif per >= 60:
        grade = "B"
    elif per >= 45:
        grade = "C"
    elif per >= 33:
        grade = "D"
    else:
        grade = "F"
    if m1 >= 33 and m2 >= 33 and m3 >= 33 and m4 >= 33:
        passed += 1
    results.append((per, name))
    print(f"{name:<15}{total:<8}{per:<8.2f}{grade}")

results.sort(reverse=True)
print("\nTopper:", results[0][1])
print("Lowest scorer:", results[-1][1])

for j in range(4):
    s = 0
    for roll, name, marks in students:
        s += marks[j]
    print(f"Subject {j + 1} average: {s / n:.2f}")

print("Passed all subjects:", passed)
ranked = tuple(name for per, name in results)
print("Ranking:", ranked)