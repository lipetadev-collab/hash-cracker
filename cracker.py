import hashlib

def crack_hash(target_hash, words, algorithm="md5"):
    for word in words:
        if algorithm == "md5":
            word_hash = hashlib.md5(word.encode()).hexdigest()
        elif algorithm == "sha256":
            word_hash = hashlib.sha256(word.encode()).hexdigest()
        else:
            return None

        if word_hash == target_hash:
            return word

    return None


print("=== Hash Cracker ===")
algorithm = input("Algorithm (md5/sha256): ").strip().lower()

with open("wordlist.txt", "r") as file:
    words = file.read().splitlines()

hashes_filename = "hashes_" + algorithm + ".txt"

with open(hashes_filename, "r") as file:
    hashes = file.read().splitlines()

results = {}

for h in hashes:
    found = crack_hash(h, words, algorithm)
    results[h] = found

print(f"\n=== Results (using {hashes_filename}) ===")
for h, password in results.items():
    if password:
        print(h, "->", password)
    else:
        print(h, "-> NOT FOUND")