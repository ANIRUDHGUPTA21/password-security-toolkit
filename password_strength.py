import re

password = input("Enter Password: ")

score = 0

# Minimum Length
if len(password) >= 8:
    score += 1

# Uppercase Letter
if re.search(r"[A-Z]", password):
    score += 1

# Lowercase Letter
if re.search(r"[a-z]", password):
    score += 1

# Number
if re.search(r"\d", password):
    score += 1

# Special Character
if re.search(r"[!@#$%^&*]", password):
    score += 1

print("\nPassword Score:", score, "/5")

if score == 5:
    print("Strong Password")

elif score >= 3:
    print("Medium Password")

else:
    print("Weak Password")