import socket
import threading

print("-"*70)
print("Welcome to Port Scanner!")
print("-"*70)
target = input("Enter your Target: ")
target = socket.gethostbyname(target)

starting_port = int(input("Enter the Starting port: "))
ending_port = int(input("Enter the Ending port: "))+1
print("-"*70)
print("Scanning port.......")
print("-"*70)


def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.05)
    conn = s.connect_ex((target, port))
    if conn == 0:
        print(f"Port:{port} is open")
    s.close

for port in range (starting_port, ending_port):
    thread = threading.Thread(target= scan_port, args = [port])
    thread.start()
