
# Routing and Network Address Translation

## 1. Introduction

Routing determines how packets travel between networks.

Network Address Translation modifies IP address information as packets pass through a router or gateway.

## 2. Routing

A router forwards packets based on its routing table.

Important concepts:
- Default gateway.
- Static routing.
- Dynamic routing.
- Routing table.
- Next hop.
- Network prefix.

## 3. Routing Commands

View routing table:

```bash
ip route
```

View interfaces:

```bash
ip addr
```

Trace network path:

```bash
traceroute example.com
```

Alternative:

```bash
tracepath example.com
```

## 4. NAT

NAT translates IP addresses between network environments.

Types:

- Static NAT: Fixed one-to-one translation.
- Dynamic NAT: Uses a pool of public addresses.
- PAT: Allows multiple private devices to share a public IP using port translation.

## 5. Example

Private network:

192.168.1.10
192.168.1.11
192.168.1.12

These devices may access the internet through a shared public IP using PAT.

## 6. Security Considerations

- NAT is not a replacement for a firewall.
- Restrict unnecessary inbound connections.
- Review port forwarding rules.
- Monitor unusual traffic.
- Secure router administration.

## 7. Key Learnings

- Routing table interpretation.
- Default gateways.
- Packet forwarding.
- NAT and PAT.
- Network boundary security.
