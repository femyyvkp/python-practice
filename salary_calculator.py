print("===== EMPLOYEE SALARY CALCULATOR =====")

salaries = []

n = int(input("How many employees? "))

for i in range(n):
    salary = float(input("Enter employee salary: ₹"))
    salaries.append(salary)

# Add 10% bonus using map and lambda
bonus_salaries = list(map(lambda s: s * 1.10, salaries))

# Find salaries above ₹25000 using filter
high_salaries = list(filter(lambda s: s > 25000, salaries))

# Calculate tax (5%)
taxes = list(map(lambda s: s * 0.05, salaries))

print("\n===== SALARY REPORT =====")

print("Original salaries:", salaries)
print("Salaries with bonus:", bonus_salaries)
print("Salaries above ₹25000:", high_salaries)
print("Tax amounts:", taxes)

print("Total salary:", sum(salaries))
print("Highest salary:", max(salaries))
print("Lowest salary:", min(salaries))

print("=========================")