
# Deleted File Recovery Simulation

# Sample storage data
storage_data = (
    b"\x00\x00\x89PNG\r\n\x1a\n"
    b"IMAGE DATA"
    b"\x00\x00%PDF"
    b"PDF DATA"
    b"\x00\x00\xff\xd8\xff"
    b"JPEG DATA"
)

# File signatures
signatures = {
    b"\x89PNG\r\n\x1a\n": "PNG Image",
    b"%PDF": "PDF Document",
    b"\xff\xd8\xff": "JPEG Image"
}

print("DELETED FILE RECOVERY SIMULATION")
print("--------------------------------")

count = 0

# Scan storage data
for signature, file_type in signatures.items():
    position = storage_data.find(signature)

    if position != -1:
        count += 1
        print("Recoverable File:", file_type)
        print("Byte Position:", position)
    else:
        print("Not Found:", file_type)

print("--------------------------------")
print("Total Recoverable Files:", count)
