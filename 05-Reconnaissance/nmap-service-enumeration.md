
# Nmap Service Enumeration

## 1. Introduction

Service enumeration identifies services and potentially their software versions running on open network ports.

This information helps security professionals assess exposed services and identify outdated software.

## 2. Objectives

- Identify open ports.
- Detect running services.
- Identify service versions.
- Understand exposed infrastructure.
- Document potential security risks.

## 3. Tools Required

- Nmap
- Netcat
- ss

## 4. Basic Port Scan

```bash
nmap 192.168.1.10
```

## 5. Scan Specific Ports

```bash
nmap -p 22,80,443 192.168.1.10
```

## 6. Service Version Detection

```bash
nmap -sV 192.168.1.10
```

## 7. Default Script Scanning

```bash
nmap -sC 192.168.1.10
```

## 8. Combined Service Enumeration

```bash
nmap -sC -sV 192.168.1.10
```

## 9. Scan All TCP Ports

```bash
nmap -p- 192.168.1.10
```

## 10. Save Results

```bash
nmap -sV -oN service-enumeration.txt 192.168.1.10
```

## 11. Understanding Results

| Field | Meaning |
|---|---|
| PORT | Port number and protocol |
| STATE | Port state |
| SERVICE | Identified service |
| VERSION | Detected software version |

## 12. Security Analysis

Investigate:
- Outdated services.
- Unnecessary exposed ports.
- Insecure protocols.
- Exposed administrative services.
- Unexpected network services.

## 13. Remediation

- Update outdated services.
- Disable unnecessary services.
- Restrict exposed ports.
- Apply firewall rules.
- Use secure communication protocols.

## 14. Key Learnings

- Port enumeration.
- Service identification.
- Version detection.
- Nmap scripting.
- Attack surface assessment.
