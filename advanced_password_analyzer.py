import re
import math

common_passwords = [
    "password",
    "admin",
    "welcome",
    "123456",
    "password123",
    "admin123"
]

password = input("Enter Password: ")

score = 0

# Length Check
if len(password) >= 8:
    score += 1

# Uppercase
if re.search(r"[A-Z]", password):
    score += 1

# Lowercase
if re.search(r"[a-z]", password):
    score += 1

# Numbers
if re.search(r"\d", password):
    score += 1

# Special Characters
if re.search(r"[!@#$%^&*]", password):
    score += 1

# Entropy Calculation
charset = 0

if re.search(r"[a-z]", password):
    charset += 26

if re.search(r"[A-Z]", password):
    charset += 26

if re.search(r"\d", password):
    charset += 10

if re.search(r"[!@#$%^&*]", password):
    charset += 8

entropy = len(password) * math.log2(charset) if charset > 0 else 0

print("\nPassword Score:", score, "/5")

# Strength Rating
if score == 5:
    print("Strength: Strong Password")

elif score >= 3:
    print("Strength: Medium Password")

else:
    print("Strength: Weak Password")

# Common Password Detection
if password.lower() in common_passwords:
    print("WARNING: Common Password Detected!")

# Entropy Output
print("Estimated Entropy:", round(entropy, 2), "bits")

# Crack Difficulty
if entropy < 28:
    print("Crack Difficulty: EASY")

elif entropy < 36:
    print("Crack Difficulty: MODERATE")

elif entropy < 60:
    print("Crack Difficulty: HARD")

else:
    print("Crack Difficulty: VERY HARD")

# Recommendations
print("\nSecurity Recommendations:")

if len(password) < 12:
    print("- Use at least 12 characters")

if not re.search(r"[A-Z]", password):
    print("- Add uppercase letters")

if not re.search(r"\d", password):
    print("- Add numbers")

if not re.search(r"[!@#$%^&*]", password):
    print("- Add special characters")