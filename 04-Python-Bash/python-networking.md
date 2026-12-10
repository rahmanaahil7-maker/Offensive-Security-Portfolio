
# Python Networking

## 1. Introduction

Python provides networking libraries that allow developers to interact with network services, resolve hostnames and check connectivity.

## 2. Important Libraries

- socket
- ipaddress
- ssl
- urllib
- subprocess

## 3. Hostname Resolution

```python
import socket

hostname = "example.com"

ip_address = socket.gethostbyname(hostname)

print("Hostname:", hostname)
print("IP Address:", ip_address)
```

## 4. Reverse DNS Lookup

```python
import socket

ip_address = "8.8.8.8"

try:
    result = socket.gethostbyaddr(ip_address)
    print("Hostname:", result[0])
except socket.herror:
    print("No reverse DNS record found")
```

## 5. Check Local IP Address

```python
import socket

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

print("Hostname:", hostname)
print("IP Address:", ip_address)
```

## 6. Validate IPv4 Address

```python
import ipaddress

ip = "192.168.1.10"

try:
    address = ipaddress.ip_address(ip)
    print("Valid IP:", address)
except ValueError:
    print("Invalid IP address")
```

## 7. TCP Connectivity Test

```python
import socket

host = "example.com"
port = 443

try:
    with socket.create_connection((host, port), timeout=3):
        print("Connection successful")
except OSError as error:
    print("Connection failed:", error)
```

## 8. Cybersecurity Applications

- Hostname resolution.
- Network connectivity checks.
- IP address validation.
- Security automation.
- Network reconnaissance.

## 9. Key Learnings

- Python socket library.
- IP address handling.
- DNS resolution.
- TCP connectivity testing.
