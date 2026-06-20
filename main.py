import socket
from datetime import datetime


def scan_port(target, port):

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(1)

        result = s.connect_ex((target, port))

        s.close()

        if result == 0:
            return True

        else:
            return False

    except:
        return False



target = input("Enter IP Address or Website: ")

print("\nScanning started...")
print("Time:", datetime.now())

print("--------------------------------")


for port in range(1,101):

    if scan_port(target, port):

        print("Port",port,"is OPEN")


print("--------------------------------")

print("Scan Completed")