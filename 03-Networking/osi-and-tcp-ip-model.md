
# OSI and TCP/IP Models

## 1. Introduction

The OSI and TCP/IP models explain how data travels between devices across a network.

Understanding these models helps cybersecurity professionals troubleshoot communication and analyze network traffic.

## 2. OSI Model

The OSI model consists of seven layers.

| Layer | Name | Function | Examples |
|---|---|---|---|
| 7 | Application | User-facing network services | HTTP, DNS, FTP |
| 6 | Presentation | Data encoding and encryption | TLS, JPEG |
| 5 | Session | Session management | RPC |
| 4 | Transport | End-to-end communication | TCP, UDP |
| 3 | Network | Logical addressing and routing | IP, ICMP |
| 2 | Data Link | MAC addressing and frames | Ethernet, ARP |
| 1 | Physical | Transmission of bits | Cables, radio |

## 3. TCP/IP Model

The TCP/IP model contains four layers.

| Layer | Function | Examples |
|---|---|---|
| Application | Application-level communication | HTTP, DNS, SSH |
| Transport | Process-to-process delivery | TCP, UDP |
| Internet | Logical addressing and routing | IP, ICMP |
| Network Access | Local network communication | Ethernet, Wi-Fi |

## 4. OSI vs TCP/IP

| OSI Model | TCP/IP Model |
|---|---|
| Application | Application |
| Presentation | Application |
| Session | Application |
| Transport | Transport |
| Network | Internet |
| Data Link | Network Access |
| Physical | Network Access |

## 5. Data Encapsulation

Data passes through different layers during transmission.

- Application: Data
- Transport: Segment or Datagram
- Network: Packet
- Data Link: Frame
- Physical: Bits

The receiving device performs decapsulation.

## 6. Cybersecurity Applications

- Network troubleshooting.
- Firewall configuration.
- Packet inspection.
- Protocol analysis.
- Network attack detection.
- Identifying suspicious traffic.

## 7. Practical Commands

```bash
ip addr
ip route
ping 8.8.8.8
traceroute google.com
```

## 8. Key Learnings

- Understanding the seven OSI layers.
- Understanding the four TCP/IP layers.
- Data encapsulation and decapsulation.
- Mapping protocols to network layers.
- Applying networking concepts to security analysis.
