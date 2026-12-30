
import hashlib
import shutil

# Create sample evidence file
source = "evidence.txt"
destination = "forensic_copy.txt"

with open(source, "w") as file:
    file.write("Digital Forensic Evidence Data")

# Create forensic copy
shutil.copyfile(source, destination)

# Function to calculate SHA-256 hash
def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        data = file.read()
        sha256.update(data)

    return sha256.hexdigest()

# Calculate hash values
original_hash = calculate_hash(source)
copy_hash = calculate_hash(destination)

print("BIT-STREAM FORENSIC COPY")
print("--------------------------------")
print("Original File Hash:", original_hash)
print("Copied File Hash  :", copy_hash)

# Verify integrity
if original_hash == copy_hash:
    print("Integrity Status: VERIFIED")
    print("Forensic Copy Created Successfully")
else:
    print("Integrity Status: FAILED")

print("--------------------------------")
