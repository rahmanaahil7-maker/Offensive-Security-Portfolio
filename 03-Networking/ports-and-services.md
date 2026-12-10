
# Network Ports and Services

## 1. Introduction

A network port identifies an application endpoint on a host.

Ports help multiple network services communicate through the same IP address.

## 2. Port Number Ranges

| Range | Category |
|---|---|
| 0-1023 | Well-known ports |
| 1024-49151 | Registered ports |
| 49152-65535 | Dynamic/private ports |

## 3. Common Network Ports

| Port | Protocol | Service |
|---|---|---|
| 20/21 | TCP | FTP |
| 22 | TCP | SSH |
| 23 | TCP | Telnet |
| 25 | TCP | SMTP |
| 53 | TCP/UDP | DNS |
| 67/68 | UDP | DHCP |
| 80 | TCP | HTTP |
| 110 | TCP | POP3 |
| 123 | UDP | NTP |
| 143 | TCP | IMAP |
| 161/162 | UDP | SNMP |
| 443 | TCP | HTTPS |
| 445 | TCP | SMB |
| 3306 | TCP | MySQL |
| 3389 | TCP | RDP |
| 5432 | TCP | PostgreSQL |
| 8080 | TCP | Alternative HTTP |

## 4. Port States

Nmap commonly identifies:

- Open: A service is accepting connections.
- Closed: The host responds, but no service listens on that port.
- Filtered: A firewall or other network obstacle prevents determining the state.
- Unfiltered: The port is accessible to the scan, but its open or closed state is unknown for the scan type.

## 5. Useful Commands

Show listening TCP and UDP ports:

```bash
ss -tuln
```

Identify processes:

```bash
sudo ss -tulnp
```

Check a local service:

```bash
nc -vz 127.0.0.1 22
```

## 6. Security Considerations

- Disable unnecessary services.
- Avoid insecure protocols such as Telnet.
- Restrict exposed administrative services.
- Monitor unexpected listening ports.
- Apply firewall rules.
- Keep services updated.

## 7. Key Learnings

- Port number classification.
- Common network services.
- Port states.
- Service exposure analysis.
