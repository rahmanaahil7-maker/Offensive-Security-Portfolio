
# Active Reconnaissance

## 1. Introduction

Active reconnaissance involves directly interacting with authorized systems to collect technical information.

It is commonly used to identify hosts, open ports, running services and exposed network infrastructure.

## 2. Objectives

- Discover active hosts.
- Identify open ports.
- Detect running services.
- Understand network exposure.
- Map the authorized attack surface.

## 3. Tools Required

- Nmap
- Netcat
- Ping
- Traceroute
- WhatWeb
- Curl

## 4. Host Discovery

```bash
ping -c 4 192.168.1.10
```

Use Nmap:

```bash
nmap -sn 192.168.1.0/24
```

## 5. Port Scanning

```bash
nmap 192.168.1.10
```

Scan selected ports:

```bash
nmap -p 22,80,443 192.168.1.10
```

## 6. Service Enumeration

```bash
nmap -sV 192.168.1.10
```

## 7. Web Technology Identification

```bash
whatweb https://example.com
```

Inspect HTTP headers:

```bash
curl -I https://example.com
```

## 8. Information to Document

- Target IP.
- Host availability.
- Open ports.
- Service names.
- Service versions.
- Web technologies.
- Network exposure.

## 9. Security Analysis

Identify:
- Unnecessary open services.
- Outdated software.
- Exposed administrative interfaces.
- Unencrypted communication.
- Unexpected network services.

## 10. Ethical Considerations

Active reconnaissance generates traffic and may trigger security monitoring.

Only perform it against systems covered by explicit authorization.

## 11. Key Learnings

- Active information gathering.
- Host discovery.
- Port scanning.
- Service identification.
- Attack surface mapping.
