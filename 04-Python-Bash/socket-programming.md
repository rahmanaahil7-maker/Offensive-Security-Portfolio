
# Python Socket Programming

## 1. Introduction

Socket programming allows applications to communicate over a network.

Python provides the socket module for TCP and UDP communication.

## 2. Socket Types

| Type | Description |
|---|---|
| SOCK_STREAM | TCP communication |
| SOCK_DGRAM | UDP communication |

## 3. TCP Client Example

```python
import socket

host = "example.com"
port = 80

try:
    with socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    ) as client:

        client.settimeout(5)
        client.connect((host, port))

        request = (
            "HEAD / HTTP/1.1\r\n"
            "Host: example.com\r\n"
            "Connection: close\r\n\r\n"
        )

        client.sendall(request.encode())

        response = client.recv(4096)

        print(response.decode(errors="replace"))

except OSError as error:
    print("Socket error:", error)
```

## 4. UDP Example

```python
import socket

host = "127.0.0.1"
port = 9999

with socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
) as client:

    message = b"Hello from Python"

    client.sendto(message, (host, port))

    print("UDP message sent")
```

## 5. Important Socket Functions

| Function | Purpose |
|---|---|
| socket() | Create a socket |
| connect() | Connect to a remote host |
| bind() | Bind to a local address |
| listen() | Listen for connections |
| accept() | Accept a connection |
| send() | Send data |
| recv() | Receive data |
| close() | Close a socket |

## 6. Cybersecurity Applications

- TCP connectivity testing.
- Network programming.
- Service interaction.
- Building network utilities.
- Understanding client-server communication.

## 7. Security Considerations

- Use timeouts.
- Validate received data.
- Handle exceptions.
- Avoid exposing unnecessary services.
- Restrict testing to authorized systems.

## 8. Key Learnings

- TCP sockets.
- UDP sockets.
- Client-server communication.
- Socket functions.
- Network error handling.
