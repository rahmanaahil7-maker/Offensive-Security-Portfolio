
# HTTP, HTTPS and TLS

## 1. Introduction

HTTP is an application-layer protocol used for communication between web clients and servers.

HTTPS protects HTTP communication using TLS.

## 2. HTTP

HTTP follows a request-response communication model.

Common methods:

| Method | Purpose |
|---|---|
| GET | Retrieve a resource |
| POST | Submit data |
| PUT | Create or replace a resource |
| PATCH | Partially update a resource |
| DELETE | Delete a resource |
| HEAD | Retrieve response headers |

## 3. HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 301 | Moved Permanently |
| 302 | Found |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |

## 4. HTTPS

HTTPS uses TLS to protect HTTP traffic.

Benefits:
- Confidentiality.
- Integrity.
- Server authentication.
- Protection against network interception.

## 5. TLS Handshake

A simplified TLS handshake includes:

1. ClientHello.
2. ServerHello.
3. Certificate and authentication.
4. Key establishment.
5. Secure encrypted communication.

Exact handshake messages depend on the TLS version and configuration.

## 6. Useful Commands

Inspect HTTP headers:

```bash
curl -I http://example.com
```

Inspect HTTPS headers:

```bash
curl -I https://example.com
```

Inspect TLS certificate:

```bash
openssl s_client -connect example.com:443 -servername example.com
```

## 7. Cybersecurity Applications

- HTTP request analysis.
- Web server enumeration.
- TLS certificate inspection.
- Identifying insecure configurations.
- Understanding web application attack surfaces.

## 8. Key Learnings

- HTTP methods.
- Status codes.
- HTTPS encryption.
- TLS handshake.
- Certificate verification.
