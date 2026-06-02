import hashlib

password = input("Enter Password: ")

sha256_hash = hashlib.sha256(password.encode()).hexdigest()

print("\nGenerated SHA256 Hash:\n")
print(sha256_hash)

with open("hashes/hash.txt", "w") as file:
    file.write(sha256_hash)

print("\nHash saved successfully.")