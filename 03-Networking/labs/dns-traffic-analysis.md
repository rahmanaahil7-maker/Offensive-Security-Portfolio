
# DNS Traffic Analysis Lab

## 1. Objective

To capture and analyze DNS queries and responses using Wireshark and understand domain name resolution.

## 2. Lab Environment

- Kali Linux
- Wireshark
- Terminal
- Internet connection

## 3. Tools Required

- Wireshark
- nslookup
- dig
- Tcpdump

## 4. Practical Procedure

### Step 1: Start Packet Capture

1. Open Wireshark.
2. Select the active network interface.
3. Start capturing packets.

### Step 2: Generate DNS Queries

Execute:

```bash
nslookup example.com
```

Generate another query:

```bash
dig example.com
```

### Step 3: Apply DNS Filter

```text
dns
```

This displays DNS packets.

### Step 4: Inspect DNS Query

Observe:
- Source IP.
- Destination IP.
- Query name.
- Query type.
- Transaction ID.

### Step 5: Inspect DNS Response

Observe:
- Response code.
- Answer records.
- Resolved IP address.
- Query and response relationship.

### Step 6: Analyze DNS Record Types

Test:

```bash
dig example.com A
dig example.com AAAA
dig example.com MX
dig example.com NS
dig example.com TXT
```

## 5. Important DNS Concepts

- DNS Query.
- DNS Response.
- Recursive Resolver.
- Authoritative Name Server.
- DNS Cache.
- DNS Record Types.

## 6. Security Analysis

Investigate:
- Unusual DNS queries.
- Repeated failed lookups.
- Suspicious domain names.
- Unexpected DNS servers.
- Potential DNS tunneling indicators.

A suspicious indicator requires further investigation and is not proof of an attack.

## 7. Key Learnings

- DNS resolution process.
- DNS query inspection.
- DNS response analysis.
- DNS record identification.
- Network traffic filtering.

## 8. Result

Successfully performed DNS traffic analysis using Wireshark and command-line DNS utilities.
