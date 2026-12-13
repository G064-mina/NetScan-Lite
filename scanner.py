import socket
import sys
from datetime import datetime

# Clear the screen or just print a banner
print("-" * 50)
print("NETSCAN-LITE: Basic Network Scanner")
print("-" * 50)

# Ask the user for the target
target = input("Enter target IP address (e.g., 127.0.0.1 for localhost): ")

# Get the IP address of the target
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("\n[!] Error: Could not resolve hostname. Exiting.")
    sys.exit()

print(f"\n[+] Starting scan on target: {target_ip}")
print(f"[+] Time started: {str(datetime.now())}")

# Scan the most common ports (1 to 1024)
try:
    for port in range(1, 1025):
        # Create a socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) # Don't wait too long for a response
        
        # Try to connect to the port
        result = s.connect_ex((target_ip, port))
        
        # If result is 0, the port is OPEN
        if result == 0:
            print(f"[+] Port {port}: OPEN")
            
        s.close()

except KeyboardInterrupt:
    print("\n[!] Exiting program.")
    sys.exit()
except socket.error:
    print("\n[!] Couldn't connect to server.")
    sys.exit()

print(f"\n[+] Scan completed in: {str(datetime.now())}")