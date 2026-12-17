
import ipaddress

ip = input("Enter an IP address: ")

try:
    address = ipaddress.ip_address(ip)
    print("Valid IP address:", address)

except ValueError:
    print("Invalid IP address!")
