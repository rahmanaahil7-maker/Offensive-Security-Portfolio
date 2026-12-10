
# Wireshark Network Traffic Analysis Lab

## 1. Objective

To capture, filter and inspect network packets using Wireshark.

## 2. Lab Environment

- Kali Linux / Ubuntu
- Wireshark
- Internet connection

## 3. Tools Required

- Wireshark
- Tcpdump
- Ping
- Curl

## 4. Practical Procedure

### Step 1: Open Wireshark

Launch Wireshark and select the active network interface.

### Step 2: Start Packet Capture

Start capturing network traffic.

### Step 3: Generate Network Traffic

Execute:

```bash
ping -c 4 8.8.8.8
```

Generate HTTP traffic:

```bash
curl -I http://example.com
```

Generate HTTPS traffic:

```bash
curl -I https://example.com
```

### Step 4: Apply Display Filters

ICMP:

```text
icmp
```

TCP:

```text
tcp
```

UDP:

```text
udp
```

DNS:

```text
dns
```

TLS:

```text
tls
```

### Step 5: Inspect Packet Details

Examine:
- Ethernet header.
- IP header.
- TCP or UDP header.
- Application protocol.
- Packet length.
- Source and destination addresses.

### Step 6: Follow a TCP Stream

1. Select a TCP packet.
2. Right-click the packet.
3. Select Follow.
4. Select TCP Stream.

Observe the communication between client and server.

### Step 7: Save Capture

Save the packet capture in PCAPNG format for local analysis.

## 5. Security Analysis

Understand how packet analysis can help:
- Identify suspicious communication.
- Detect unexpected connections.
- Investigate DNS activity.
- Analyze TCP retransmissions.
- Understand unencrypted traffic exposure.

## 6. Key Learnings

- Wireshark interface.
- Packet capture.
- Display filters.
- Packet dissection.
- TCP stream analysis.
- Network investigation.

## 7. Result

Successfully captured and analyzed network traffic using Wireshark.
