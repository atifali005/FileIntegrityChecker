from hash_utils import calculate_hash
from colorama import Fore
import os

def verify_hash(file_path):

    if not os.path.isfile(file_path):
        print(Fore.RED + "\nError: File does not exist.")
        return

    current_hash = calculate_hash(file_path)

    file_name = os.path.basename(file_path)

    hash_file = "hashes/" + file_name + ".sha256"

    try:

        with open(hash_file, "r") as file:
            lines = file.readlines()
            saved_hash = lines[-1].strip()

        if current_hash == saved_hash:

            print(Fore.GREEN + "\nIntegrity Verified")
            print(Fore.GREEN + "File is ORIGINAL")

        else:

            print(Fore.RED + "\nWARNING!")
            print(Fore.RED + "File has been MODIFIED.")
            print(Fore.YELLOW + "\nStored Hash:")
            print(saved_hash)
            print(Fore.YELLOW + "\nCurrent Hash:")
            print(current_hash)

    except FileNotFoundError:

        print(Fore.RED + "\nHash file not found.")
