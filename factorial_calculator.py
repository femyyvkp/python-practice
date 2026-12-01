print("===== FACTORIAL CALCULATOR =====")

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


number = int(input("Enter a number: "))

if number < 0:
    print("Factorial is not possible for negative numbers.")
else:
    result = factorial(number)
    print("Factorial of", number, "is:", result)

print("===============================")