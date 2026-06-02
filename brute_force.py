import itertools
import string
import time

target_password = "ab"

characters = string.ascii_lowercase

start_time = time.time()

print("\nStarting Brute Force Attack...\n")

for attempt in itertools.product(characters, repeat=2):

    guess = ''.join(attempt)

    print("Trying:", guess)

    if guess == target_password:

        end_time = time.time()

        print("\nPASSWORD FOUND!")
        print("Password:", guess)

        total_time = end_time - start_time

        print("Time Taken:", total_time, "seconds")

        break