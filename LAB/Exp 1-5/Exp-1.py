
import os
import time
from datetime import datetime

filename = "evidence.txt"

# Create a sample evidence file
with open(filename, "w") as file:
    file.write("Digital Forensics Evidence File")

# Read file metadata
metadata = os.stat(filename)

print("LOCARD'S EXCHANGE PRINCIPLE")
print("--------------------------------")

print("File Name:", filename)
print("File Size:", metadata.st_size, "bytes")

print("Creation Time:",
      datetime.fromtimestamp(metadata.st_ctime))

print("Modification Time:",
      datetime.fromtimestamp(metadata.st_mtime))

print("Access Time:",
      datetime.fromtimestamp(metadata.st_atime))

print("--------------------------------")
print("Metadata trace recorded successfully.")
print("Any interaction with the file may leave")
print("digital traces in its metadata.")
