import hashlib
import os

os.makedirs("reports", exist_ok=True)

target_password = "admin123"

target_hash = hashlib.sha256(target_password.encode()).hexdigest()

print("\nStarting Dictionary Attack...\n")

report = open("reports/dictionary_attack_report.txt", "w")

found = False

with open("wordlists/custom_wordlist.txt", "r") as file:

    for line in file:

        guess = line.strip()

        print("Trying:", guess)

        report.write("Trying: " + guess + "\n")

        guess_hash = hashlib.sha256(guess.encode()).hexdigest()

        if guess_hash == target_hash:

            print("\nPASSWORD CRACKED SUCCESSFULLY!")
            print("Password Found:", guess)

            report.write("\nPASSWORD CRACKED SUCCESSFULLY!\n")
            report.write("Password Found: " + guess)

            found = True
            break

if found == False:

    print("\nPassword Not Found")
    report.write("\nPassword Not Found")

report.close()