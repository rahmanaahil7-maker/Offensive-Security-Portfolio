
# Passive Reconnaissance

## 1. Introduction

Passive reconnaissance is the process of collecting information about a target using publicly available sources without directly probing its infrastructure.

It is commonly used during the initial information-gathering phase of penetration testing.

## 2. Objectives

- Identify domain information.
- Discover publicly known subdomains.
- Collect DNS records.
- Identify technology information.
- Understand the public attack surface.

## 3. Information Sources

- Search engines.
- WHOIS databases.
- Certificate Transparency logs.
- Public DNS records.
- GitHub repositories.
- Public documentation.
- Internet archives.

## 4. WHOIS Lookup

WHOIS provides registration information about domain names and IP resources.

Command:

```bash
whois example.com
```

Information may include:
- Registrar.
- Registration dates.
- Name servers.
- Domain status.
- Registrant information, when publicly available.

## 5. DNS Information

Use dig:

```bash
dig example.com
```

Check name servers:

```bash
dig example.com NS
```

Check mail servers:

```bash
dig example.com MX
```

## 6. Certificate Transparency

Certificate Transparency logs can help identify publicly issued TLS certificates and associated hostnames.

Resource:

https://crt.sh/

Search using the authorized domain.

## 7. Search Engine Reconnaissance

Search engines can reveal publicly indexed information.

Examples:

```text
site:example.com
site:example.com filetype:pdf
site:example.com inurl:login
```

Use these queries only to review publicly accessible information within the authorized assessment scope.

## 8. Security Analysis

Review:
- Exposed domain information.
- Publicly indexed sensitive documents.
- Unexpected subdomains.
- Technology disclosures.
- Publicly exposed configuration information.

## 9. Key Learnings

- Passive information gathering.
- WHOIS analysis.
- DNS record collection.
- Certificate Transparency.
- Search engine reconnaissance.
- Attack surface identification.
