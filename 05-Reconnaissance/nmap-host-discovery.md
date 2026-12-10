
# Nmap Host Discovery

## 1. Introduction

Host discovery identifies active devices within an authorized network.

Nmap provides different techniques to determine whether hosts are reachable.

## 2. Objectives

- Identify active hosts.
- Understand network ranges.
- Discover accessible devices.
- Map network infrastructure.

## 3. Tools Required

- Nmap
- Ping
- ip
- Traceroute

## 4. Identify Local Network

```bash
ip addr
ip route
```

## 5. Ping Test

```bash
ping -c 4 192.168.1.10
```

## 6. Nmap Host Discovery

```bash
nmap -sn 192.168.1.0/24
```

The command performs host discovery without a port scan.

## 7. Discover a Specific Host

```bash
nmap -sn 192.168.1.10
```

## 8. TCP SYN Discovery

```bash
sudo nmap -sn -PS80,443 192.168.1.0/24
```

## 9. TCP ACK Discovery

```bash
sudo nmap -sn -PA80,443 192.168.1.0/24
```

## 10. Save Results

```bash
nmap -sn 192.168.1.0/24 -oN host-discovery.txt
```

## 11. Understanding Results

Nmap may report:
- Host is up.
- Host is down.
- Latency.
- MAC address, where available.

Firewalls and network filtering can affect discovery results.

## 12. Security Applications

- Network asset discovery.
- Network inventory.
- Attack surface mapping.
- Infrastructure auditing.

## 13. Key Learnings

- Host discovery.
- ICMP-based discovery.
- TCP-based discovery.
- Network range identification.
- Nmap result interpretation.
