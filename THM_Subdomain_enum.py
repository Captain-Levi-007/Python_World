import requests
import sys

sub_list = open("wordlist2.txt").read() 
subdoms = sub_list.splitlines()

for sub in subdoms:
    sub_domains = f"http://{sub}.{sys.argv[1]}" 

    try:
        requests.get(sub_domains)
    
    except requests.ConnectionError: 
        pass
    
    else:
        print("Valid domain: ",sub_domains)



"""===================================
            Other Version
=========================================

# if len(sys.argv) != 2:
#     print(f"Usage: python3 {sys.argv[0]} <domain>")
#     sys.exit(1)

# domain = sys.argv[1]

# with open("wordlist2.txt" ,"r") as file:
#     subdomain = file.read().splitlines()

# for sub in subdomain:
#     url = f"http://{sub}.{domain}"

#     try:
#         response = requests.get(url,timeout=3)

#         if response.status_code < 400:
#             print(f"[+] Found: {sub}")
#     except requests.ConnectionError:
#         pass

"""