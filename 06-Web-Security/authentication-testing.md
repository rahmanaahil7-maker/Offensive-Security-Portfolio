# Authentication Testing – Web Application Security

## 1. Overview

Authentication is the process of verifying the identity of a user before granting access to an application or system.

In Web Application Penetration Testing, authentication testing focuses on identifying weaknesses in login mechanisms, password policies, session handling, multi-factor authentication (MFA), and account recovery functionality.

**Objective:** Identify authentication-related vulnerabilities that could allow unauthorized access to user accounts or application resources.

---

## 2. Authentication Testing Checklist

- [x] Test login functionality.
- [x] Test username and email enumeration.
- [x] Test weak password policies.
- [x] Test brute-force protection.
- [x] Test account lockout mechanisms.
- [x] Test password reset functionality.
- [x] Test Multi-Factor Authentication (MFA).
- [x] Test session management.
- [x] Test remember-me functionality.
- [x] Test logout functionality.
- [x] Test authentication bypass possibilities.
- [x] Test default credentials.
- [x] Test rate-limiting mechanisms.

---

## 3. Tools Used

| Tool                    | Purpose                                       |
| ----------------------- | --------------------------------------------- |
| Burp Suite Professional | Intercept and analyze authentication requests |
| OWASP ZAP               | Web application security testing              |
| Browser Developer Tools | Inspect cookies and HTTP requests             |
| cURL                    | Test HTTP authentication responses            |
| Postman                 | Analyze authentication APIs                   |
| ffuf                    | Authorized endpoint discovery                 |

---

## 4. Login Functionality Testing

### Objective

Identify weaknesses in the application's login mechanism.

### Testing Steps

1. Open the target application.
2. Navigate to the login page.
3. Enter valid credentials and capture the request using Burp Suite.
4. Analyze the HTTP request and response.
5. Test invalid usernames and passwords.
6. Compare error messages for different login scenarios.
7. Check whether authentication responses reveal sensitive information.

### What to Look For

- Different error messages for valid and invalid usernames.
- Passwords transmitted over HTTP instead of HTTPS.
- Missing rate limiting.
- Weak authentication validation.
- Sensitive information exposed in responses.

### Expected Secure Behavior

- Generic login error messages.
- HTTPS enforced.
- Appropriate rate limiting.
- Secure password handling.

---

## 5. Username Enumeration

### Objective

Determine whether an application reveals the existence of registered accounts.

### Testing Steps

1. Enter a registered email address with an incorrect password.
2. Capture the response using Burp Suite.
3. Repeat with an unregistered email address.
4. Compare response messages, status codes, response lengths, and timing.
5. Identify differences that could reveal registered accounts.

### Vulnerability Indicators

- "User does not exist."
- "Incorrect password."
- Different responses for registered and unregistered accounts.
- Noticeable response timing differences.

### Expected Secure Behavior

The application should return a generic message such as:

"Invalid username or password."

---

## 6. Brute-Force Protection Testing

### Objective

Evaluate whether the application protects accounts against repeated login attempts.

### Testing Steps

1. Capture the login request in Burp Suite.
2. Send the request to Repeater.
3. Perform a small number of controlled invalid login attempts against an authorized test account.
4. Observe server responses.
5. Check whether rate limiting or temporary account protection is implemented.
6. Document the results.

### What to Look For

- No login attempt restrictions.
- Missing rate limiting.
- No temporary account protection.
- No suspicious login detection.
- No appropriate delay after repeated failures.

**Important:** Perform testing only within the approved scope and use controlled test accounts. Do not conduct password attacks against real users.

---

## 7. Password Policy Testing

### Objective

Evaluate the strength of the application's password requirements.

### Testing Steps

Check whether the application accepts:

- Very short passwords.
- Common or easily guessed passwords.
- Previously compromised passwords.
- Passwords without sufficient complexity.
- Passwords exceeding reasonable length restrictions.

### Expected Secure Behavior

- Appropriate minimum password length.
- Block commonly used or compromised passwords.
- Prevent password reuse where required by policy.
- Avoid arbitrary complexity rules that encourage predictable passwords.
- Apply secure password hashing on the server side.

---

## 8. Password Reset Testing

### Objective

Identify weaknesses in the password recovery mechanism.

### Testing Steps

1. Navigate to the Forgot Password page.
2. Submit a registered email address.
3. Inspect the password reset workflow.
4. Check whether reset tokens are unpredictable.
5. Verify that reset tokens expire.
6. Check whether reset tokens can be reused.
7. Verify that successful password resets invalidate existing reset tokens.
8. Check whether users receive appropriate notifications.

### Vulnerability Indicators

- Predictable reset tokens.
- Reusable reset links.
- Reset tokens without expiration.
- Sensitive information exposed in reset responses.
- Password reset functionality that allows unauthorized account changes.

### Expected Secure Behavior

- Cryptographically secure reset tokens.
- Single-use tokens.
- Short token validity periods.
- Secure password reset workflow.

---

## 9. Multi-Factor Authentication (MFA) Testing

### Objective

Evaluate whether MFA is properly implemented.

### Testing Steps

1. Enable MFA on an authorized test account.
2. Capture the authentication workflow.
3. Verify that the application requires MFA after password verification.
4. Test whether MFA can be bypassed through alternative login endpoints.
5. Verify OTP expiration.
6. Check whether an OTP can be reused.
7. Verify that repeated invalid OTP attempts are restricted.
8. Check recovery-code security.

### Vulnerability Indicators

- MFA not required for sensitive operations.
- OTP reuse.
- Missing OTP expiration.
- Insufficient OTP attempt restrictions.
- Insecure MFA recovery mechanisms.

### Expected Secure Behavior

MFA should be enforced consistently, and OTPs should expire and be single-use.

---

## 10. Session Management Testing

### Objective

Identify weaknesses in session creation, storage, and termination.

### Testing Steps

1. Log in to the application.
2. Open Browser Developer Tools.
3. Navigate to Application/Storage → Cookies.
4. Inspect authentication cookies.
5. Check cookie security attributes.
6. Log out and inspect whether the session is invalidated.
7. Change the password and verify whether existing sessions are invalidated according to the application's security policy.

### Important Cookie Attributes

| Attribute         | Purpose                                       |
| ----------------- | --------------------------------------------- |
| Secure            | Sends cookies only over HTTPS                 |
| HttpOnly          | Prevents JavaScript access to cookies         |
| SameSite          | Helps mitigate cross-site request forgery     |
| Expires / Max-Age | Controls cookie lifetime                      |
| Path              | Defines the URL path where the cookie is sent |
| Domain            | Defines the cookie's domain scope             |

### Expected Secure Behavior

- Secure session identifiers.
- HttpOnly and Secure attributes where appropriate.
- Appropriate SameSite configuration.
- Session expiration.
- Session invalidation after logout.
- Session identifier rotation after authentication.

---

## 11. Authentication Bypass Testing

### Objective

Identify flaws that allow access without completing the intended authentication process.

### Testing Steps

1. Identify protected application endpoints.
2. Access protected resources without logging in.
3. Observe server responses.
4. Log in with a low-privileged test account.
5. Verify that authentication is enforced on every protected endpoint.
6. Test direct access to protected API routes.
7. Check whether client-side authentication controls are incorrectly trusted.

### Vulnerability Indicators

- Protected pages accessible without authentication.
- APIs returning sensitive data without valid sessions.
- Authentication checks performed only on the frontend.
- Improper authorization checks.

### Expected Secure Behavior

All protected server-side resources must enforce authentication independently of frontend controls.

---

## 12. Burp Suite Practical Workflow

### Tools

- Proxy
- HTTP History
- Repeater
- Intruder
- Decoder
- Comparer

### Workflow

1. Configure the browser to use Burp Proxy.
2. Visit the authorized testing application.
3. Capture login and authentication requests.
4. Send interesting requests to Repeater.
5. Modify test parameters and analyze responses.
6. Compare authentication responses.
7. Inspect cookies and session tokens.
8. Record findings and supporting evidence.

---

## 13. Recommended Practice Labs

Practice authentication vulnerabilities in intentionally vulnerable environments.

| Platform                         | Topics                                 |
| -------------------------------- | -------------------------------------- |
| PortSwigger Web Security Academy | Authentication vulnerabilities         |
| OWASP Juice Shop                 | Login and authentication weaknesses    |
| TryHackMe                        | Web application security               |
| Hack The Box Academy             | Web requests and authentication        |
| DVWA                             | Brute force and authentication testing |

### Recommended Resources

- PortSwigger Authentication Labs: [https://portswigger.net/web-security/authentication](https://portswigger.net/web-security/authentication)
- OWASP Juice Shop: [https://owasp.org/www-project-juice-shop/](https://owasp.org/www-project-juice-shop/)
- TryHackMe: [https://tryhackme.com/](https://tryhackme.com/)
- Hack The Box Academy: [https://academy.hackthebox.com/](https://academy.hackthebox.com/)
- DVWA: [https://github.com/digininja/DVWA](https://github.com/digininja/DVWA)

---

## 14. Vulnerability Reporting Format

Every identified vulnerability should be documented professionally.

### Finding Template

**Vulnerability Name:**

**Severity:** Critical / High / Medium / Low / Informational

**Affected URL:**

**Description:**

Explain the authentication weakness identified during testing.

**Steps to Reproduce:**

1.
2.
3.

**Evidence:**

Attach relevant screenshots or sanitized HTTP request/response samples.

**Impact:**

Explain how the vulnerability could affect application security.

**Recommendation:**

Provide practical remediation steps.

**References:**

- OWASP Authentication Cheat Sheet
- OWASP Web Security Testing Guide
- CWE references where applicable

---

## 15. Learning Resources

### OWASP Documentation

- Authentication Cheat Sheet: [https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- Session Management Cheat Sheet: [https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- Password Storage Cheat Sheet: [https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- OWASP Web Security Testing Guide: [https://owasp.org/www-project-web-security-testing-guide/](https://owasp.org/www-project-web-security-testing-guide/)

---

## 16. Practical Learning Goals

After completing this module, I should be able to:

- Analyze login requests and responses using Burp Suite.
- Identify username enumeration vulnerabilities.
- Evaluate brute-force protection.
- Assess password reset security.
- Test MFA implementations.
- Inspect session cookies and their security attributes.
- Identify authentication bypass vulnerabilities.
- Write professional VAPT findings.

---

## 17. Final Notes

Authentication testing is an important part of Web Application Penetration Testing.

A secure authentication mechanism should ensure that only legitimate users can access protected resources.

**Testing Environment:** Authorized labs and applications only.

**Primary Tool:** Burp Suite Professional.

**Learning Focus:** Practical Web Application VAPT and Authentication Security.
