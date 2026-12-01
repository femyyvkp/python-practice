import re

print("===== CONTACT INFORMATION EXTRACTOR =====")

text = input("Enter some text: ")

# Extract email addresses
emails = re.findall(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    text
)

# Extract 10-digit phone numbers
phones = re.findall(r'\b[6-9]\d{9}\b', text)

print("\n===== RESULTS =====")

print("\nEmail Addresses:")
if emails:
    for email in emails:
        print(email)
else:
    print("No emails found.")

print("\nPhone Numbers:")
if phones:
    for phone in phones:
        print(phone)
else:
    print("No phone numbers found.")

# Check email format
email = input("\nEnter an email to validate: ")

if re.fullmatch(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    email
):
    print("Valid email format!")
else:
    print("Invalid email format!")

print("\n==========================================")