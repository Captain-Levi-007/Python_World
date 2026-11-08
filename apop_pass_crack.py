import hashlib


challenge = "<1755.1.5f403625.BcWGgpKzUPRC8vscWn0wuA==@vps-7e2f5a72>"
hash = "4ddd4137b84ff2db7291b568289717f0"

wordlist = "/usr/share/wordlists/rockyou.txt"

with open(wordlist, "r", encoding="latin-1") as file:
    for line in file:
        password = line.strip()

        if not password:
            continue
        
        candidate = challenge + password
        #print(candidate)
        digest = hashlib.md5(candidate.encode()).hexdigest()

        if digest == hash:
            print(f"[+] Found password: {password}")
            break



