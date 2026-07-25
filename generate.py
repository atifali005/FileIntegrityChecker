from hash_utils import calculate_hash
from colorama import Fore
import os
from datetime import datetime

def generate_hash(file_path):

    if not os.path.isfile(file_path):
        print(Fore.RED + "\nError: File does not exist.")
        return

    hash_value = calculate_hash(file_path)

    file_name = os.path.basename(file_path)

    output_file = "hashes/" + file_name + ".sha256"

    with open(output_file, "w") as file:
        file.write(f"File: {file_name}\n")
        file.write("Algorithm: SHA-256\n")
        file.write(f"Generated On: {datetime.now()}\n\n")
        file.write("Hash:\n")
        file.write(hash_value)

    print(Fore.GREEN + "\nHash Generated Successfully")
    print(Fore.YELLOW + "File :", file_name)
    print(Fore.YELLOW + "Hash :", hash_value)
    print(Fore.CYAN + "Saved :", output_file)
    print(Fore.MAGENTA + "Generated On :", datetime.now())
