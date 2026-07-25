from generate import generate_hash
from verify import verify_hash
from colorama import init, Fore

init(autoreset=True)

while True:

    print(Fore.CYAN)
    print("=" * 40)
    print("     FILE INTEGRITY CHECKER")
    print("=" * 40)

    print("1. Generate SHA-256 Hash")
    print("2. Verify File Integrity")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        file_path = input("\nEnter file path: ")

        generate_hash(file_path)

    elif choice == "2":

        file_path = input("\nEnter file path: ")

        verify_hash(file_path)

    elif choice == "3":

        print(Fore.GREEN + "\nThank you for using File Integrity Checker!")

        break

    else:

        print(Fore.RED + "\nInvalid Choice! Please try again.")
