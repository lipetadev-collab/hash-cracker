import hashlib

algorithm = input("Which algorithm? (md5/sha256): ").strip().lower()

with open("wordlist.txt", "r") as file:
    words = file.read().splitlines()

output_filename = "hashes_" + algorithm + ".txt"

with open(output_filename, "w") as output_file:
    for word in words:
        if algorithm == "md5":
            word_hash = hashlib.md5(word.encode()).hexdigest()
        elif algorithm == "sha256":
            word_hash = hashlib.sha256(word.encode()).hexdigest()
        else:
            print("Invalid algorithm.")
            break

        output_file.write(word_hash + "\n")
        print(word, "->", word_hash)

print(f"\nHashes saved to {output_filename}")