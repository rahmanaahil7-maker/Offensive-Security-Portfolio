## Overview
Today I learned about SQL Injection (SQLi), a web application vulnerability that allows attackers to interfere with database queries by injecting malicious SQL input.

I practiced identifying SQL injection vulnerabilities using Burp Suite and PortSwigger Web Security Academy labs.

## Topics Covered

### 1. Authentication Bypass
- Understood how SQL injection can affect login authentication.
- Learned how vulnerable login queries can be manipulated.
- Practiced analyzing login requests using Burp Suite Repeater.

### 2. UNION-Based SQL Injection
- Understood how the UNION operator works.
- Learned how to determine the number of columns in a query.
- Practiced retrieving data from other database tables in authorized labs.

### 3. Error-Based SQL Injection
- Learned how database error messages can reveal information.
- Practiced analyzing SQL errors and application responses.

### 4. Blind SQL Injection
- Understood Boolean-based SQL injection.
- Learned the concept of Time-based SQL injection.
- Studied how true and false conditions affect application responses.

### 5. SQL Injection Prevention
- Parameterized Queries
- Prepared Statements
- Input Validation
- Least Privilege Principle
- Secure Error Handling

## Tools Used
- Burp Suite Professional
- PortSwigger Web Security Academy
- Web Browser

## Practical Labs Completed

| No. | Lab Name | Status |
|---|---|---|
| 1 | SQL injection vulnerability allowing login bypass | Completed |
| 2 | SQL injection vulnerability in WHERE clause allowing retrieval of hidden data | Completed |
| 3 | SQL injection UNION attack, determining the number of columns returned by the query | Completed |
| 4 | SQL injection UNION attack, retrieving data from other tables | Completed |
| 5 | Visible error-based SQL injection | Completed |

## Key Learnings
- Identifying SQL injection vulnerabilities in web applications.
- Intercepting and modifying HTTP requests using Burp Suite.
- Understanding authentication bypass techniques.
- Understanding UNION-based and Error-based SQL injection.
- Understanding Boolean-based and Time-based Blind SQL injection.
- Learning secure coding practices to prevent SQL injection.

## Resources
- [PortSwigger SQL Injection Learning Path](https://portswigger.net/web-security/sql-injection)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security/all-labs)

## Disclaimer
All practical exercises were performed in authorized PortSwigger Web Security Academy labs for educational purposes.

---
**Day 06 Completed — Offensive Security Learning Journey**
