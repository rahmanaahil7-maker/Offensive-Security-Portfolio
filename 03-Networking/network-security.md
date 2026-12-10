
# Network Security

## 1. Introduction

Network security protects network infrastructure, connected devices and data against unauthorized access, misuse and attacks.

## 2. Common Network Threats

| Threat | Description |
|---|---|
| ARP Spoofing | Forged ARP messages |
| DNS Spoofing | Manipulation of DNS responses |
| Man-in-the-Middle | Interception of communication |
| DoS | Disruption of service availability |
| Rogue DHCP | Unauthorized DHCP server |
| Port Scanning | Discovery of network services |
| Packet Sniffing | Capturing network traffic |

## 3. Network Security Controls

- Firewalls.
- Network segmentation.
- IDS and IPS.
- VPN.
- Access Control Lists.
- Secure protocols.
- Network monitoring.
- Regular patching.

## 4. Linux Network Security Commands

Check listening services:

```bash
ss -tulnp
```

Check firewall status:

```bash
sudo ufw status verbose
```

Check network interfaces:

```bash
ip addr
```

Check routes:

```bash
ip route
```

Monitor network traffic:

```bash
sudo tcpdump -i any
```

## 5. Security Best Practices

- Disable unnecessary services.
- Restrict administrative access.
- Use encrypted protocols.
- Monitor network traffic.
- Maintain firewall rules.
- Update network devices.
- Use strong authentication.
- Segment sensitive systems.

## 6. Cybersecurity Applications

- Network security auditing.
- Vulnerability assessment.
- Firewall assessment.
- Traffic investigation.
- Network reconnaissance.

## 7. Key Learnings

- Common network threats.
- Network defense mechanisms.
- Traffic monitoring.
- Secure network configuration.
