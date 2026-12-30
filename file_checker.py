
import hashlib
import os


def calculate_hash(filename):
    with open(filename, "rb") as file:
        content = file.read()

    return hashlib.sha256(content).hexdigest()


def create_baseline():
    try:
        file_hash = calculate_hash("sample.txt")

        with open("baseline.txt", "w") as file:
            file.write(file_hash)

        print("\nBaseline created successfully!")

    except FileNotFoundError:
        print("\nERROR: sample.txt was not found.")


def check_integrity():
    try:
        with open("baseline.txt", "r") as file:
            original_hash = file.read().strip()

        current_hash = calculate_hash("sample.txt")

        print("\n================================")
        print("       FILE INTEGRITY CHECKER")
        print("================================")

        if original_hash == current_hash:
            print("Status: UNCHANGED")
            print("File integrity is maintained.")
        else:
            print("Status: MODIFIED")
            print("WARNING: File contents have changed!")

        print("================================")

    except FileNotFoundError:
        print("\nERROR: sample.txt or baseline.txt was not found.")


while True:
    print("\n===== FILE INTEGRITY CHECKER =====")
    print("1. Create baseline")
    print("2. Check file integrity")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        create_baseline()

    elif choice == "2":
        check_integrity()

    elif choice == "3":
        print("\nExiting program. Goodbye!")
        break

    else:
        print("\nInvalid choice. Please enter 1, 2, or 3.")
