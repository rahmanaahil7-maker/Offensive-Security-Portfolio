
# Network Scanning

## 1. Introduction

Network scanning is used to discover hosts, identify open ports and determine services running on authorized systems.

## 2. Nmap

Nmap is a network exploration and security auditing tool.

## 3. Basic Scanning Commands

Scan an authorized host:

```bash
nmap 192.168.1.10
```

Scan selected ports:

```bash
nmap -p 22,80,443 192.168.1.10
```

Detect service versions:

```bash
nmap -sV 192.168.1.10
```

Perform default script scanning:

```bash
nmap -sC 192.168.1.10
```

Detect operating system:

```bash
sudo nmap -O 192.168.1.10
```

Scan an authorized local subnet:

```bash
nmap -sn 192.168.1.0/24
```

## 4. Scan Types

- Host discovery.
- TCP connect scan.
- SYN scan.
- UDP scan.
- Service version detection.
- OS detection.

## 5. Understanding Results

| Result | Meaning |
|---|---|
| Open | Service is listening |
| Closed | No service is listening |
| Filtered | Filtering prevents a clear result |

## 6. Security Applications

- Asset discovery.
- Attack surface identification.
- Service enumeration.
- Exposure assessment.
- Vulnerability assessment preparation.

## 7. Important Note

Only scan systems and networks for which explicit authorization has been provided.

## 8. Key Learnings

- Nmap fundamentals.
- Host discovery.
- Port scanning.
- Service enumeration.
- Scan result interpretation.
