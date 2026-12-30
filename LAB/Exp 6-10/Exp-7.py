
# File Type Identification Using Magic Numbers

def identify_file(filename):
    with open(filename, "rb") as file:
        signature = file.read(8)

    if signature.startswith(b"\x89PNG"):
        file_type = "PNG Image"
    elif signature.startswith(b"\xff\xd8\xff"):
        file_type = "JPEG Image"
    elif signature.startswith(b"%PDF"):
        file_type = "PDF Document"
    elif signature.startswith(b"PK\x03\x04"):
        file_type = "ZIP Archive"
    elif signature.startswith(b"GIF8"):
        file_type = "GIF Image"
    else:
        file_type = "Unknown File Type"

    print("File Name:", filename)
    print("Magic Number:", signature.hex())
    print("Actual File Type:", file_type)


filename = input("Enter file name: ")

try:
    identify_file(filename)
except FileNotFoundError:
    print("File not found!")

