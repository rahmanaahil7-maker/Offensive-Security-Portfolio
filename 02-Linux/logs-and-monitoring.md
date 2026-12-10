
# Logs and Monitoring Security Testing

## 1. Overview
- What are application logs?
- What is security monitoring?
- Importance of logging in web application security.

## 2. Types of Logs
- Application Logs
- Authentication Logs
- Access Logs
- Error Logs
- Audit Logs
- Server Logs

## 3. Security Testing Checklist

### A. Sensitive Information in Logs
- Check passwords in logs.
- Check session tokens in logs.
- Check API keys and secrets.
- Check sensitive personal information.

### B. Authentication Logging
- Verify failed login attempts are logged.
- Verify successful login events are logged.
- Check password reset event logging.
- Check account lockout event logging.

### C. Error Logging
- Check whether errors expose:
  - Internal file paths
  - Database information
  - Stack traces
  - Server configuration
  - Framework versions

### D. Access Logging
- Verify unauthorized access attempts are logged.
- Check access to restricted resources.
- Check suspicious HTTP requests.

### E. Log Protection
- Check whether logs are accessible publicly.
- Verify unauthorized users cannot modify logs.
- Check log storage permissions.
- Check log retention policies.

## 4. Tools
- Burp Suite
- Browser Developer Tools
- Linux journalctl
- Linux grep
- OWASP ZAP

## 5. Practical Labs
- PortSwigger Web Security Academy
- OWASP Juice Shop
- DVWA

## 6. Findings
Document vulnerabilities discovered during testing.

| Vulnerability | Severity | Evidence |
|---|---|---|
| Sensitive data in logs | High | Screenshot/Request |
| Verbose error messages | Medium | Error response |
| Public log exposure | High | HTTP response |

## 7. Remediation
- Never log passwords or session tokens.
- Implement centralized logging.
- Restrict log file permissions.
- Sanitize user input before logging.
- Monitor suspicious activities.
- Implement log rotation and retention.
- Protect logs against tampering.

## 8. References
- OWASP Logging Cheat Sheet
- OWASP ASVS
- PortSwigger Web Security Academy
