
# IP Addressing and Subnetting

## 1. Introduction

IP addressing identifies devices on a network and allows communication between different networks.

## 2. IPv4 Addressing

IPv4 uses a 32-bit address divided into four octets.

Example:

192.168.1.10

Each octet contains 8 bits.

## 3. Private IP Address Ranges

| Class | Private IP Range |
|---|---|
| A | 10.0.0.0 - 10.255.255.255 |
| B | 172.16.0.0 - 172.31.255.255 |
| C | 192.168.0.0 - 192.168.255.255 |

## 4. Public and Private IP

- Public IP: Routable on the public internet.
- Private IP: Used within private networks.
- Loopback IP: 127.0.0.1
- APIPA: 169.254.0.0/16

## 5. Subnet Mask

A subnet mask separates network and host portions of an IPv4 address.

Example:

IP Address: 192.168.1.10
Subnet Mask: 255.255.255.0
CIDR: /24

## 6. CIDR Notation

CIDR represents the number of network bits.

| CIDR | Subnet Mask | Total Addresses |
|---|---|---:|
| /8 | 255.0.0.0 | 16,777,216 |
| /16 | 255.255.0.0 | 65,536 |
| /24 | 255.255.255.0 | 256 |
| /25 | 255.255.255.128 | 128 |
| /26 | 255.255.255.192 | 64 |
| /27 | 255.255.255.224 | 32 |
| /28 | 255.255.255.240 | 16 |
| /30 | 255.255.255.252 | 4 |

Traditional usable host count is total addresses minus network and broadcast addresses for ordinary IPv4 subnets.

## 7. IPv6 Addressing

IPv6 uses 128-bit addresses.

Example:

2001:db8::1

Advantages:
- Large address space.
- Simplified address configuration.
- No broadcast addressing.
- Improved support for modern networking.

## 8. Practical Commands

```bash
ip addr
ip route
ip -4 addr
ip -6 addr
```

Check connectivity:

```bash
ping 192.168.1.1
```

## 9. Cybersecurity Applications

- Network reconnaissance.
- Identifying target network ranges.
- Understanding attack surfaces.
- Network segmentation analysis.
- Firewall rule auditing.

## 10. Key Learnings

- IPv4 and IPv6.
- Private and public addressing.
- Subnet masks.
- CIDR notation.
- Network and host identification.
