import requests
import sys

sub_list = open("wordlist2.txt").read() 
directories = sub_list.splitlines()

for dir in directories:
    dir_enum = f"http://{sys.argv[1]}/{dir}.html" 
    r = requests.get(dir_enum)
    if r.status_code==404: 
        pass
    else:
        print("Valid directory:" ,dir_enum)




#=================================================

# Other version of reading files with with key word 

# with open("wordlist2.txt","r") as file:
#     directories = file.read().splitlines()

# domain = sys.argv[1]

# for dir in directories:
#     url = f"http://{domain}/{dir}.html"
#     r = requests.get(url)
#     if r.status_code == 400:
#         pass
#     else:
#         print(f"valid directory : {url}")

#====================================================