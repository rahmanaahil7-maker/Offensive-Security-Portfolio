# Access Control Testing

## 1. Overview

Access Control Testing is a web application security testing technique used to identify vulnerabilities that allow unauthorized users to access resources, perform actions, or view information beyond their assigned permissions.

The primary objective is to verify that users can only access resources and perform actions permitted by their roles and privileges.

## 2. Key Concepts

### Authentication vs Authorization

- **Authentication:** Verifies who the user is.
- **Authorization:** Determines what an authenticated user is allowed to access.

### Types of Access Control

| Type | Description |
|---|---|
| Vertical Access Control | Prevents lower-privileged users from accessing higher-privileged functionality. |
| Horizontal Access Control | Prevents users from accessing another user's resources at the same privilege level. |
| Context-Dependent Access Control | Restricts actions based on the application's current state or workflow. |

## 3. Common Access Control Vulnerabilities

### 3.1 IDOR (Insecure Direct Object Reference)

IDOR occurs when an application allows users to access another user's resources by modifying an object identifier without properly checking authorization.

**Example:**

```http
GET /api/user/101/profile
```

Changing the identifier:

```http
GET /api/user/102/profile
```

If User 101 can access User 102's private information, the application may be vulnerable to IDOR.

### 3.2 Horizontal Privilege Escalation

Occurs when a user accesses another user's data or functionality without permission.

### 3.3 Vertical Privilege Escalation

Occurs when a low-privileged user gains access to functionality intended for higher-privileged users, such as administrators.

### 3.4 Missing Function-Level Access Control

Occurs when sensitive endpoints are accessible without proper server-side permission checks.

### 3.5 Forced Browsing

Occurs when an attacker directly accesses restricted URLs or application resources without navigating through the normal interface.

## 4. Testing Methodology

### Step 1: Identify User Roles

Identify different application roles:

- Guest
- Normal User
- Premium User
- Administrator

### Step 2: Identify Sensitive Endpoints

Look for:

- User profile endpoints
- Account settings
- Payment information
- Admin dashboards
- Password management
- API endpoints
- File download functionality

### Step 3: Capture Requests

Use Burp Suite Proxy to intercept and inspect HTTP requests.

Identify parameters such as:

- `user_id`
- `account_id`
- `role`
- `id`
- `order_id`
- `document_id`

### Step 4: Modify Parameters

Modify object identifiers and other relevant parameters in Burp Suite Repeater.

Check whether unauthorized access is possible.

### Step 5: Test Different User Roles

Compare requests made by different accounts.

Test whether:
- Normal users can access other users' resources.
- Normal users can access administrator functionality.
- Restricted endpoints enforce authorization.
- Direct URL access bypasses restrictions.

### Step 6: Verify Server-Side Authorization

Check whether authorization is enforced on the server rather than relying only on frontend restrictions.

## 5. Tools Used

| Tool | Purpose |
|---|---|
| Burp Suite Professional | Intercepting, modifying and replaying HTTP requests |
| Burp Repeater | Manual access control testing |
| Burp Proxy | Capturing application traffic |
| Burp Comparer | Comparing responses between different users |
| Browser Developer Tools | Inspecting requests and application behavior |

## 6. PortSwigger Web Security Academy Labs

Completed practical exercises:

| Lab | Status |
|---|---|
| Unprotected admin functionality | Completed |
| Unprotected admin functionality with unpredictable URL | Completed |
| User role controlled by request parameter | Completed |
| User role can be modified in user profile | Completed |
| URL-based access control can be circumvented | Completed |
| Method-based access control can be circumvented | Completed |
| Multi-step process with no access control on one step | Completed |
| Referer-based access control | Completed |
| URL-based access control | Completed |
| User ID controlled by request parameter | Completed |
| User ID controlled by request parameter with unpredictable user IDs | Completed |
| User ID controlled by request parameter with data leakage in redirect | Completed |
| User ID controlled by request parameter with password disclosure | Completed |
| Insecure direct object references | Completed |

## 7. Burp Suite Testing Checklist

- [x] Intercept HTTP requests using Burp Proxy.
- [x] Identify sensitive parameters.
- [x] Modify user IDs and object references.
- [x] Replay requests using Burp Repeater.
- [x] Compare responses from different user accounts.
- [x] Test horizontal privilege escalation.
- [x] Test vertical privilege escalation.
- [x] Test direct URL access.
- [x] Test HTTP method-based access control.
- [x] Check server-side authorization.

## 8. Impact of Access Control Vulnerabilities

Successful exploitation may result in:

- Unauthorized access to sensitive information.
- Account takeover opportunities.
- Privilege escalation.
- Exposure of confidential user data.
- Unauthorized modification or deletion of resources.
- Administrative functionality exposure.

## 9. Remediation

Recommended security practices:

1. Implement server-side authorization checks on every sensitive endpoint.
2. Apply role-based access control (RBAC).
3. Verify resource ownership before returning sensitive data.
4. Never rely on frontend restrictions for authorization.
5. Deny access by default.
6. Validate permissions for every HTTP method.
7. Use unpredictable identifiers where appropriate, but never as a replacement for authorization.
8. Log and monitor unauthorized access attempts.

## 10. Key Learnings

- Understood authentication and authorization differences.
- Learned horizontal and vertical privilege escalation.
- Practiced IDOR identification and testing.
- Used Burp Suite Proxy and Repeater for manual testing.
- Learned to identify missing server-side authorization checks.
- Practiced testing access control across different user roles.
- Understood common access control weaknesses and remediation techniques.

## 11. References

- [PortSwigger - Access Control Vulnerabilities](https://portswigger.net/web-security/access-control)
- [PortSwigger - IDOR Vulnerabilities](https://portswigger.net/web-security/access-control/idor)
- [OWASP - Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)

---

**Category:** Web Application Security  
**Focus:** Access Control, IDOR, Privilege Escalation  
**Tools:** Burp Suite Professional  
**Practice Platform:** PortSwigger Web Security Academy
