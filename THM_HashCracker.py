import hashlib
import pyfiglet

ascii_banner = pyfiglet.figlet_format("hash cracker")
print(ascii_banner)

# print(hashlib.algorithms_available)
wordlist_file_location = str(input('Enter the path to wordlists: '))
hash_input = str(input("Hash value: "))

with open(wordlist_file_location,"r") as file:
    for line in file:
        hash_ob = hashlib.sha256(line.strip().encode())
        hash_pass = hash_ob.hexdigest()
        if hash_pass == hash_input:
            print('Found clear text :' + line.strip())
            exit(0)


