
# Reconnaissance Tools

This directory documents tools used during passive and active reconnaissance.

## 1. Nmap

Purpose:
- Host discovery.
- Port scanning.
- Service enumeration.
- OS detection.

Documentation:
https://nmap.org/docs.html

## 2. Subfinder

Purpose:
- Passive subdomain discovery.
- Attack surface mapping.

Repository:
https://github.com/projectdiscovery/subfinder

## 3. Amass

Purpose:
- Attack surface mapping.
- DNS enumeration.
- Asset discovery.

Repository:
https://github.com/owasp-amass/amass

## 4. Gobuster

Purpose:
- Directory enumeration.
- DNS enumeration.
- Virtual host discovery.

Repository:
https://github.com/OJ/gobuster

## 5. Whois

Purpose:
- Domain registration information.
- Registrar information.
- Name server information.

Command:

```bash
whois example.com
```

## 6. Dig

Purpose:
- DNS record inspection.
- DNS troubleshooting.
- Reverse DNS lookup.

Command:

```bash
dig example.com
```

## 7. WhatWeb

Purpose:
- Web technology identification.
- Server information collection.
- Web application fingerprinting.

Command:

```bash
whatweb https://example.com
```

## 8. Curl

Purpose:
- HTTP requests.
- Response header inspection.
- API communication.

Command:

```bash
curl -I https://example.com
```

## 9. Tool Usage Guidelines

- Use tools only against authorized targets.
- Respect testing scope.
- Avoid disruptive scans.
- Document commands and results.
- Protect collected information.

## 10. Learning Objectives

- Understand reconnaissance tools.
- Select appropriate tools for assessments.
- Interpret tool output.
- Document findings professionally.
