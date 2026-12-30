
import socket

# Get domain name from user
domain = input("Enter domain name: ")

print("\nDNS LOOKUP RESULT")
print("----------------------------")

try:
    ip_address = socket.gethostbyname(domain)

    print("Domain Name:", domain)
    print("IP Address:", ip_address)
    print("DNS Lookup: Successful")

except socket.gaierror:
    print("Domain Name:", domain)
    print("DNS Lookup: Failed")
    print("Invalid domain or network error")

print("----------------------------")
