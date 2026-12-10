
# Python Requests Library

## 1. Introduction

The Requests library allows Python programs to send HTTP requests and process server responses.

## 2. Installation

```bash
pip install requests
```

## 3. GET Request

```python
import requests

url = "https://example.com"

response = requests.get(url, timeout=10)

print("Status:", response.status_code)
print("Headers:", response.headers)
print("URL:", response.url)
```

## 4. POST Request

```python
import requests

url = "https://httpbin.org/post"

data = {
    "username": "testuser",
    "role": "student"
}

response = requests.post(url, data=data, timeout=10)

print(response.status_code)
print(response.text)
```

## 5. HTTP Headers

```python
import requests

response = requests.get(
    "https://example.com",
    timeout=10
)

for header, value in response.headers.items():
    print(header, ":", value)
```

## 6. JSON Response

```python
import requests

response = requests.get(
    "https://httpbin.org/json",
    timeout=10
)

if response.ok:
    print(response.json())
```

## 7. Error Handling

```python
import requests

try:
    response = requests.get(
        "https://example.com",
        timeout=5
    )

    response.raise_for_status()

    print("Request successful")

except requests.RequestException as error:
    print("Request failed:", error)
```

## 8. Cybersecurity Applications

- HTTP response analysis.
- Web server inspection.
- API testing.
- Header analysis.
- Security automation.

## 9. Security Considerations

- Use HTTPS.
- Set request timeouts.
- Never hardcode API secrets.
- Validate server responses.
- Test only authorized applications.

## 10. Key Learnings

- HTTP GET and POST.
- HTTP response codes.
- Headers.
- JSON responses.
- Exception handling.
