
# Virtualization

## 1. What is Virtualization?
- Definition of virtualization
- How virtualization works
- Host OS vs Guest OS
- Hypervisor: Type 1 vs Type 2

## 2. Virtualization Software
- Oracle VirtualBox
- VMware Workstation
- Hyper-V
- KVM

## 3. My Lab Environment

| Component | Configuration |
|---|---|
| Host OS | Windows |
| Hypervisor | Oracle VirtualBox |
| Guest OS | Kali Linux |
| Network | NAT / Host-only |
| RAM | [Your allocated RAM] |
| CPU | [Your allocated cores] |
| Storage | [Your VM disk size] |

## 4. VirtualBox Installation
- VirtualBox installation
- Kali Linux ISO download
- Creating a new virtual machine
- ISO attachment
- OS installation
- Guest Additions

## 5. VM Networking

### NAT
- What is NAT?
- How NAT works
- When to use it

### Bridged Adapter
- What is Bridged Networking?
- When to use it

### Host-Only Adapter
- What is Host-Only Networking?
- When to use it

## 6. VM Snapshots
- What is a snapshot?
- Creating snapshots
- Restoring snapshots
- Snapshot use cases in security labs

## 7. Practical Commands

```bash
# Check system information
uname -a

# Check CPU information
lscpu

# Check RAM
free -h

# Check disk space
df -h

# Check network interfaces
ip addr

# Check routing table
ip route
```

## 8. Practical Labs
- Lab 1: Create Kali Linux VM
- Lab 2: Configure NAT networking
- Lab 3: Configure Host-Only networking
- Lab 4: Create and restore VM snapshot
- Lab 5: Run two isolated VMs and test connectivity

## 9. Troubleshooting
- VM not starting
- VT-x / AMD-V errors
- Network connectivity issues
- Insufficient RAM
- Disk space issues

## 10. Security Considerations
- Keep vulnerable VMs isolated
- Avoid exposing vulnerable services to public networks
- Take snapshots before testing
- Use isolated lab networks

## 11. What I Learned
- [Add your practical learnings]

## 12. References
- https://www.virtualbox.org/
- https://www.kali.org/docs/virtualization/
