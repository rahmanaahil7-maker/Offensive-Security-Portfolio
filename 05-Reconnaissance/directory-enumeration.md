
# Web Directory Enumeration

## 1. Introduction

Directory enumeration is a technique used to identify publicly accessible directories and files on a web server.

It helps assess the exposed content and attack surface of an authorized web application.

## 2. Objectives

- Discover accessible directories.
- Identify public files.
- Understand web application structure.
- Identify potentially exposed resources.
- Review access control configurations.

## 3. Tools Required

- Gobuster
- Dirsearch
- Curl
- Browser
- Wordlists

## 4. Gobuster Installation

```bash
sudo apt update
sudo apt install gobuster
```

## 5. Basic Directory Enumeration

Against an authorized lab target:

```bash
gobuster dir -u http://127.0.0.1 -w /usr/share/wordlists/dirb/common.txt
```

## 6. Save Results

```bash
gobuster dir -u http://127.0.0.1 -w /usr/share/wordlists/dirb/common.txt -o directory-results.txt
```

## 7. Inspect HTTP Response

```bash
curl -I http://127.0.0.1
```

## 8. Common HTTP Response Codes

| Code | Meaning |
|---|---|
| 200 | Resource found |
| 301 | Permanent redirect |
| 302 | Temporary redirect |
| 401 | Authentication required |
| 403 | Access forbidden |
| 404 | Resource not found |
| 500 | Server error |

## 9. Security Analysis

Investigate:
- Publicly accessible backup files.
- Exposed configuration files.
- Unprotected administrative directories.
- Directory listing.
- Unnecessary public resources.

## 10. Remediation

- Restrict sensitive directories.
- Disable directory listing.
- Remove unnecessary backup files.
- Implement access controls.
- Avoid exposing configuration files.

## 11. Key Learnings

- Directory enumeration.
- HTTP response analysis.
- Web attack surface discovery.
- Access control review.
