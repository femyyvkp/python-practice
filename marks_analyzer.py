print("===== STUDENT MARKS ANALYZER =====")

marks = []

n = int(input("How many students? "))

for i in range(n):
    mark = int(input("Enter mark: "))
    marks.append(mark)

# List comprehension
passed = [m for m in marks if m >= 40]

failed = [m for m in marks if m < 40]

# Add 5 bonus marks, maximum 100
bonus_marks = [min(m + 5, 100) for m in marks]

print("\n===== RESULTS =====")

print("All marks:", marks)
print("Passed marks:", passed)
print("Failed marks:", failed)
print("Bonus marks:", bonus_marks)

if marks:
    print("Highest mark:", max(marks))
    print("Lowest mark:", min(marks))
    print("Average mark:", sum(marks) / len(marks))

print("Number passed:", len(passed))
print("Number failed:", len(failed))

print("==============================")