import socket

GREEN = "\033[92m"
RED   = "\033[91m"
RESET = "\033[0m"

host = input("IP o host> ")
puertos = [20,21,22,23,25,53,67,68,69,80,110,123,143,161,
           443,445,587,993,995,1433,1521,3306,3389,8080]

for port in puertos:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        s.connect((host, port))
        print(f"{GREEN}[+] ABIERTO{RESET} Puerto > {port}")
    except:
        print(f"{RED}[-] CERRADO{RESET} Puerto > {port}")
    s.close()