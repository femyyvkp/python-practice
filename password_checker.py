print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter your password: ")

score = 0

if len(password) >= 8:
    score += 1

if any(char.isupper() for char in password):
    score += 1

if any(char.islower() for char in password):
    score += 1

if any(char.isdigit() for char in password):
    score += 1

special = "!@#$%^&*()-_+=?"

if any(char in special for char in password):
    score += 1

print("\n===== PASSWORD ANALYSIS =====")
print("Password length:", len(password))

if score <= 2:
    print("Strength: WEAK")
elif score <= 4:
    print("Strength: MEDIUM")
else:
    print("Strength: STRONG")

print("Score:", score, "/ 5")

print("=============================")