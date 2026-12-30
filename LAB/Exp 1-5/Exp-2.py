
import hashlib

def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        data = file.read()
        sha256.update(data)

    return sha256.hexdigest()


# Create a sample evidence file
filename = "evidence.txt"

with open(filename, "w") as file:
    file.write("Digital Forensics Evidence")

# Calculate original hash
original_hash = calculate_hash(filename)

print("CHAIN OF CUSTODY VERIFICATION")
print("--------------------------------")
print("Original Hash:", original_hash)

# Verify evidence integrity
current_hash = calculate_hash(filename)

print("Current Hash :", current_hash)

if original_hash == current_hash:
    print("Evidence Status: VERIFIED")
    print("Chain of Custody: MAINTAINED")
else:
    print("Evidence Status: MODIFIED")
    print("Chain of Custody: NOT MAINTAINED")

print("--------------------------------")
