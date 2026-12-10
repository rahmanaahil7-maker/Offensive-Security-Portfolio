
# Subdomain Enumeration

## 1. Introduction

Subdomain enumeration is the process of identifying subdomains associated with a domain.

It helps security professionals understand the exposed infrastructure of an organization.

## 2. Objectives

- Identify subdomains.
- Discover forgotten assets.
- Understand domain structure.
- Identify exposed services.
- Map the attack surface.

## 3. Tools Required

- Subfinder
- Amass
- dig
- nslookup
- crt.sh

## 4. Subfinder

Subfinder is a tool used for passive subdomain discovery.

Installation:

```bash
go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
```

Enumeration:

```bash
subfinder -d example.com
```

Save results:

```bash
subfinder -d example.com -o subdomains.txt
```

## 5. Amass

Amass is used for attack surface mapping and asset discovery.

Example:

```bash
amass enum -passive -d example.com
```

## 6. Certificate Transparency

Visit:

https://crt.sh/

Search for:

```text
%.example.com
```

Review certificate records for associated hostnames.

## 7. DNS Verification

```bash
dig subdomain.example.com
```

Check whether the discovered subdomain resolves.

## 8. Findings to Document

- Discovered subdomains.
- DNS resolution status.
- Associated IP addresses.
- Interesting services.
- Unexpected exposed assets.

## 9. Security Analysis

Investigate:
- Forgotten subdomains.
- Unnecessary exposed services.
- Development environments.
- Staging environments.
- Potentially misconfigured assets.

Subdomain discovery alone does not establish vulnerability.

## 10. Key Learnings

- Passive subdomain enumeration.
- DNS verification.
- Certificate Transparency.
- Asset discovery.
- Attack surface mapping.
