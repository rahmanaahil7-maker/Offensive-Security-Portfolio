
# TCP Three-Way Handshake Analysis Lab

## 1. Objective

To capture and analyze the TCP three-way handshake using Wireshark and understand how a TCP connection is established.

## 2. Lab Environment

- Kali Linux
- Wireshark
- Browser or curl
- Internet connection

## 3. Tools Required

- Wireshark
- Tcpdump
- curl

## 4. Practical Procedure

### Step 1: Start Wireshark

1. Open Wireshark.
2. Select the active network interface.
3. Start packet capture.

### Step 2: Generate TCP Traffic

Execute:

```bash
curl http://example.com
```

This generates TCP traffic to the web server.

### Step 3: Apply Display Filter

```text
tcp.flags.syn == 1
```

Locate the TCP connection establishment packets.

### Step 4: Analyze SYN Packet

Observe:
- Source IP.
- Destination IP.
- Source port.
- Destination port.
- SYN flag.
- Sequence number.

### Step 5: Analyze SYN-ACK Packet

Apply:

```text
tcp.flags.syn == 1 && tcp.flags.ack == 1
```

Observe:
- SYN flag.
- ACK flag.
- Acknowledgment number.
- Server response.

### Step 6: Analyze Final ACK

Apply:

```text
tcp.flags.ack == 1 && tcp.flags.syn == 0
```

Inspect the packet belonging to the same TCP connection.

## 5. TCP Handshake Diagram

```text
Client                         Server
  |                               |
  |----------- SYN -------------> |
  |                               |
  | <--------- SYN-ACK ---------- |
  |                               |
  |----------- ACK -------------> |
  |                               |
  |       Connection Established  |
```

## 6. Observations

- SYN initiates a TCP connection.
- SYN-ACK acknowledges the request.
- ACK completes the handshake.
- Sequence and acknowledgment numbers help maintain reliable communication.

## 7. Security Analysis

Understanding TCP handshakes helps identify:
- Incomplete TCP connections.
- Unexpected connection attempts.
- SYN-related traffic patterns.
- Abnormal connection behaviour.

## 8. Key Learnings

- TCP connection establishment.
- TCP flags.
- Sequence numbers.
- Acknowledgment numbers.
- Wireshark filtering and analysis.

## 9. Result

Successfully performed TCP handshake analysis using packet capture and protocol inspection.
