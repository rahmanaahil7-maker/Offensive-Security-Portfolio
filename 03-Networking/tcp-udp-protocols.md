
# TCP and UDP Protocols

## 1. Introduction

TCP and UDP are transport-layer protocols used for communication between applications over IP networks.

## 2. TCP

Transmission Control Protocol is connection-oriented and provides reliable data delivery.

Features:
- Connection establishment.
- Reliable transmission.
- Error detection.
- Sequencing.
- Acknowledgements.
- Flow control.

## 3. TCP Three-Way Handshake

TCP establishes a connection using three steps:

1. SYN: Client requests a connection.
2. SYN-ACK: Server acknowledges and responds.
3. ACK: Client acknowledges the response.

```text
Client                    Server
  |                         |
  |-------- SYN ----------> |
  |                         |
  | <----- SYN-ACK -------- |
  |                         |
  |-------- ACK ----------> |
  |                         |
  |    Connection Ready     |
```

## 4. TCP Flags

| Flag | Purpose |
|---|---|
| SYN | Start connection |
| ACK | Acknowledge data |
| FIN | Close connection |
| RST | Reset connection |
| PSH | Push data |
| URG | Urgent data |

## 5. UDP

User Datagram Protocol is connectionless.

Features:
- No handshake.
- Low protocol overhead.
- No delivery guarantee.
- No built-in retransmission.
- Suitable for latency-sensitive communication.

## 6. TCP vs UDP

| Feature | TCP | UDP |
|---|---|---|
| Connection | Connection-oriented | Connectionless |
| Reliability | Reliable delivery | No delivery guarantee |
| Handshake | Yes | No |
| Ordering | Maintains order | No ordering guarantee |
| Overhead | Higher | Lower |
| Examples | HTTPS, SSH | DNS, VoIP |

## 7. Practical Commands

Check TCP connections:

```bash
ss -t
```

Check UDP sockets:

```bash
ss -u
```

Display listening ports:

```bash
ss -tuln
```

Capture TCP traffic:

```bash
sudo tcpdump -i any tcp
```

Capture UDP traffic:

```bash
sudo tcpdump -i any udp
```

## 8. Cybersecurity Applications

- TCP handshake analysis.
- Port scanning.
- Firewall testing.
- Traffic monitoring.
- Detecting unusual connections.
- Network troubleshooting.

## 9. Key Learnings

- TCP connection establishment.
- TCP flags.
- UDP communication.
- Transport-layer analysis.
