
# Network Enumeration Lab

## 1. Objective

To discover authorized network hosts, identify open ports and enumerate running services using Nmap.

## 2. Lab Environment

- Kali Linux
- VirtualBox
- Authorized local lab network
- Nmap

## 3. Tools Required

- Nmap
- ip
- ping
- ss

## 4. Practical Procedure

### Step 1: Identify Local Network Configuration

```bash
ip addr
ip route
```

Identify the local IP address and subnet.

### Step 2: Discover Active Hosts

Scan your authorized lab subnet:

```bash
nmap -sn 192.168.1.0/24
```

### Step 3: Scan an Authorized Host

```bash
nmap 192.168.1.10
```

### Step 4: Scan Specific Ports

```bash
nmap -p 22,80,443 192.168.1.10
```

### Step 5: Identify Service Versions

```bash
nmap -sV 192.168.1.10
```

### Step 6: Perform Default Script Scanning

```bash
nmap -sC 192.168.1.10
```

### Step 7: Save Scan Results

```bash
nmap -sV -oN scan-results.txt 192.168.1.10
```

## 5. Enumeration Findings

Document:
- Target IP address.
- Host availability.
- Open ports.
- Service names.
- Service versions.
- Potentially exposed services.

## 6. Security Analysis

Identify:
- Unnecessary open ports.
- Outdated services.
- Exposed administrative services.
- Unencrypted services.
- Unnecessary network exposure.

## 7. Remediation

- Close unnecessary ports.
- Disable unused services.
- Apply security updates.
- Restrict network access.
- Configure firewall policies.

## 8. Key Learnings

- Host discovery.
- Port scanning.
- Service enumeration.
- Nmap result interpretation.
- Network attack surface identification.

## 9. Result

Successfully performed network enumeration in an authorized lab environment.
