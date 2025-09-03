import sys
import socket
import pyfiglet

ascii_banner = pyfiglet.figlet_format("Tcp_port_scanner")
print(ascii_banner)

ip = "10.201.11.32"
open_ports = []

ports = range(1,65535)
# ports = { 21, 22, 23, 53, 80, 135, 443, 445}

def prob_port(ip, port ,result=1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        r = sock.connect_ex((ip,port))
        if r == 0 :
            result = r
        sock.close()
    except Exception as e:
        pass
    return result


for port in ports:
    sys.stdout.flush()
    response = prob_port(ip,port)
    if response == 0:
        open_ports.append(port)

if open_ports: 
  print ("Open Ports are: ") 
  print (sorted(open_ports)) 
else: 
  print ("Looks like no ports are open :(")

