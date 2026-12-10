
# DNS Enumeration

## 1. Introduction

DNS enumeration involves collecting DNS information associated with a domain to understand its infrastructure and identify publicly available records.

## 2. Objectives

- Identify DNS records.
- Discover name servers.
- Identify mail servers.
- Perform reverse DNS lookups.
- Understand domain configuration.

## 3. Tools Required

- dig
- nslookup
- host
- whois

## 4. A Record

Identifies an IPv4 address.

```bash
dig example.com A
```

## 5. AAAA Record

Identifies an IPv6 address.

```bash
dig example.com AAAA
```

## 6. MX Record

Identifies mail servers.

```bash
dig example.com MX
```

## 7. NS Record

Identifies authoritative name servers.

```bash
dig example.com NS
```

## 8. TXT Record

Retrieves text records.

```bash
dig example.com TXT
```

These may include SPF, domain verification and other information.

## 9. SOA Record

```bash
dig example.com SOA
```

## 10. Reverse DNS Lookup

```bash
dig -x 8.8.8.8
```

## 11. DNS Lookup Using nslookup

```bash
nslookup example.com
```

## 12. DNS Enumeration Using host

```bash
host example.com
```

## 13. Security Analysis

Investigate:
- Unexpected DNS records.
- Misconfigured mail records.
- Unnecessary information disclosure.
- Incorrect DNS configurations.
- Unexpected name servers.

## 14. Key Learnings

- DNS record identification.
- DNS query analysis.
- Reverse DNS.
- Domain infrastructure analysis.
