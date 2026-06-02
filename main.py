import os
import time
from colorama import Fore, Style, init

init()

# Startup Animation
print(Fore.GREEN + "\nInitializing Password Security Toolkit", end="")

for i in range(5):
    print(".", end="", flush=True)
    time.sleep(0.5)

# ASCII Banner
banner = """

██████╗  █████╗ ███████╗███████╗
██╔══██╗██╔══██╗██╔════╝██╔════╝
██████╔╝███████║███████╗███████╗
██╔═══╝ ██╔══██║╚════██║╚════██║
██║     ██║  ██║███████║███████║
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝

 PASSWORD SECURITY TOOLKIT
"""

while True:

    print(Fore.GREEN + banner)

    print(Fore.CYAN + "1. Dictionary Generator")
    print("2. Hash Generator")
    print("3. Dictionary Attack")
    print("4. Brute Force Attack")
    print("5. Password Strength Analyzer")
    print("6. Advanced Password Analyzer")
    print("7. Exit")

    choice = input(Fore.YELLOW + "\nEnter Your Choice: ")

    # Dictionary Generator
    if choice == "1":
        os.system("python dictionary_generator.py")

    # Hash Generator
    elif choice == "2":
        os.system("python hash_generator.py")

    # Dictionary Attack
    elif choice == "3":
        os.system("python dictionary_attack.py")

    # Brute Force Attack
    elif choice == "4":
        os.system("python brute_force.py")

    # Password Strength Analyzer
    elif choice == "5":
        os.system("python password_strength.py")

    # Advanced Analyzer
    elif choice == "6":
        os.system("python advanced_password_analyzer.py")

    # Exit
    elif choice == "7":
        print(Fore.RED + "\nExiting Toolkit...")
        break

    else:
        print(Fore.RED + "\nInvalid Choice")

    print(Style.RESET_ALL)