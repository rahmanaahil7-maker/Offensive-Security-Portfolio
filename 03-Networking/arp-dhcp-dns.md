
# ARP, DHCP and DNS

## 1. Introduction

ARP, DHCP and DNS are essential networking protocols used for local communication, automatic network configuration and domain resolution.

## 2. ARP

Address Resolution Protocol maps an IPv4 address to a MAC address on a local network.

ARP process:
1. Device checks its ARP cache.
2. If no entry exists, it broadcasts an ARP request.
3. The device owning the requested IP responds.
4. The sender stores the mapping.

Commands:

```bash
ip neigh
arp -a
```

Security risks:
- ARP spoofing.
- ARP poisoning.
- Man-in-the-middle attacks.

## 3. DHCP

Dynamic Host Configuration Protocol automatically assigns network configuration to clients.

DHCP DORA process:

1. Discover
2. Offer
3. Request
4. Acknowledge

DHCP commonly uses:
- UDP port 67: Server
- UDP port 68: Client

Commands:

```bash
ip addr
ip route
cat /etc/resolv.conf
```

Security risks:
- Rogue DHCP servers.
- DHCP starvation.
- Unauthorized network configuration.

## 4. DNS

Domain Name System translates domain names into IP addresses.

Common DNS record types:

| Record | Purpose |
|---|---|
| A | IPv4 address |
| AAAA | IPv6 address |
| CNAME | Canonical name |
| MX | Mail server |
| NS | Name server |
| TXT | Text information |
| PTR | Reverse DNS |
| SOA | Zone authority information |

DNS commonly uses UDP port 53 and can also use TCP port 53.

## 5. Practical DNS Commands

```bash
nslookup example.com
```

```bash
dig example.com
```

Check MX records:

```bash
dig example.com MX
```

Check NS records:

```bash
dig example.com NS
```

Reverse lookup:

```bash
dig -x 8.8.8.8
```

## 6. Cybersecurity Applications

- DNS enumeration.
- DNS traffic analysis.
- Detecting suspicious DNS queries.
- Identifying rogue DHCP servers.
- Investigating ARP anomalies.

## 7. Key Learnings

- IP-to-MAC resolution.
- DHCP address allocation.
- DNS resolution.
- Common protocol security risks.
