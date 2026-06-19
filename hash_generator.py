import hashlib

word = input("Enter the word to hash: ")

md5_hash = hashlib.md5(word.encode()).hexdigest()
sha256_hash = hashlib.sha256(word.encode()).hexdigest()

print("Word:", word)
print("MD5 hash:", md5_hash)
print("SHA-256 hash:", sha256_hash)