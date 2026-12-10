
# Wireshark Packet Analysis

## 1. Introduction

Wireshark is a network protocol analyzer used to capture and inspect packets.

It helps understand network communication and investigate suspicious traffic.

## 2. Important Features

- Live packet capture.
- Protocol dissection.
- Display filters.
- TCP stream analysis.
- DNS inspection.
- TLS traffic analysis.
- Packet export.

## 3. Common Display Filters

Show TCP packets:

```text
tcp
```

Show UDP packets:

```text
udp
```

Show DNS packets:

```text
dns
```

Show HTTP packets:

```text
http
```

Show HTTPS/TLS packets:

```text
tls
```

Show traffic for an IP:

```text
ip.addr == 192.168.1.10
```

Show packets from an IP:

```text
ip.src == 192.168.1.10
```

Show packets to an IP:

```text
ip.dst == 192.168.1.10
```

Show TCP SYN packets:

```text
tcp.flags.syn == 1
```

Show TCP reset packets:

```text
tcp.flags.reset == 1
```

## 4. Packet Analysis Process

1. Select the correct network interface.
2. Start packet capture.
3. Generate network traffic.
4. Stop the capture.
5. Apply display filters.
6. Inspect packet headers.
7. Analyze source and destination addresses.
8. Document findings.

## 5. Important Packet Fields

- Source IP.
- Destination IP.
- Source port.
- Destination port.
- Protocol.
- TCP flags.
- Packet length.
- Timestamp.

## 6. Security Applications

- Detect suspicious connections.
- Investigate DNS anomalies.
- Analyze TCP handshakes.
- Identify unusual network communication.
- Investigate unencrypted protocols.

## 7. Key Learnings

- Packet capture.
- Display filtering.
- Protocol analysis.
- TCP stream inspection.
- Network traffic investigation.

## 8. Privacy

Packet captures may contain sensitive information. Never upload personal traffic captures or credentials to a public repository.
