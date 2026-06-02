import os

base_words = ["admin", "welcome", "password", "user"]

generated = []

for word in base_words:
    generated.append(word)
    generated.append(word + "123")
    generated.append(word + "@123")
    generated.append(word.capitalize())
    generated.append(word.replace("a", "@"))

os.makedirs("wordlists", exist_ok=True)

with open("wordlists/custom_wordlist.txt", "w") as file:
    for item in generated:
        file.write(item + "\n")

print("Wordlist Generated Successfully")