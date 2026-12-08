
import hashlib
import os

def calculate_hash(filename):
    sha256 = hashlib.sha256()

    try:
        with open(filename, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        print("File not found!")
        return None


filename = input("Enter file path: ")

file_hash = calculate_hash(filename)

if file_hash:
    print("\nFile Integrity Check")
    print("--------------------")
    print("SHA-256:", file_hash)
input("\nPress Enter to exit...")
