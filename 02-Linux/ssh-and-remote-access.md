# SSH and Remote Access

## 1. Introduction
SSH (Secure Shell) is a network protocol used to securely access and manage remote Linux systems over an encrypted connection.

**Default Port:** 22  
**Protocol:** TCP

## 2. SSH Basic Commands

### Connect to Remote Machine
```bash
ssh username@IP_ADDRESS
```

Example:
```bash
ssh kali@192.168.1.100
```

### Connect Using Custom Port
```bash
ssh -p 2222 username@IP_ADDRESS
```

### Verbose SSH Connection
```bash
ssh -v username@IP_ADDRESS
```

### Disconnect SSH Session
```bash
exit
```

## 3. SSH Key Authentication

### Generate SSH Key Pair
```bash
ssh-keygen -t ed25519
```

### Display Public Key
```bash
cat ~/.ssh/id_ed25519.pub
```

### Copy Public Key to Remote Server
```bash
ssh-copy-id username@IP_ADDRESS
```

### Connect Using Private Key
```bash
ssh -i ~/.ssh/id_ed25519 username@IP_ADDRESS
```

## 4. Remote File Transfer (SCP)

### Upload File to Remote Machine
```bash
scp file.txt username@IP_ADDRESS:/home/username/
```

### Download File from Remote Machine
```bash
scp username@IP_ADDRESS:/home/username/file.txt .
```

### Transfer Directory
```bash
scp -r folder/ username@IP_ADDRESS:/home/username/
```

## 5. SSH Port Forwarding

### Local Port Forwarding
```bash
ssh -L 8080:localhost:80 username@IP_ADDRESS
```

### Remote Port Forwarding
```bash
ssh -R 8080:localhost:3000 username@IP_ADDRESS
```

## 6. SSH Security

- Use SSH key authentication.
- Avoid password-based authentication where practical.
- Disable root login where appropriate.
- Use strong passphrases for private keys.
- Restrict SSH access using firewall rules.
- Monitor authentication logs.
- Keep SSH software updated.

## 7. SSH Configuration

Configuration file:
```bash
nano ~/.ssh/config
```

Example:
```text
Host myserver
    HostName 192.168.1.100
    User kali
    Port 22
    IdentityFile ~/.ssh/id_ed25519
```

Connect using:
```bash
ssh myserver
```

## 8. SSH Troubleshooting

### Check SSH Service
```bash
sudo systemctl status ssh
```

### Start SSH Service
```bash
sudo systemctl start ssh
```

### Check SSH Port
```bash
ss -tlnp | grep :22
```

### Check Authentication Logs
```bash
sudo journalctl -u ssh
```

## 9. Practical Labs

1. Generate an SSH key pair.
2. Connect to your own Kali Linux VM.
3. Configure SSH key authentication.
4. Transfer files using SCP.
5. Configure SSH client settings.
6. Practice local port forwarding.
7. Analyze SSH authentication logs.

## 10. Important Learning Resources

- OpenSSH: https://www.openssh.com/
- SSH Manual: https://man.openbsd.org/ssh
- TryHackMe: https://tryhackme.com/
- OverTheWire Bandit: https://overthewire.org/wargames/bandit/

## 11. Practical Notes

Document the following after completing practical exercises:

- Commands executed
- Connection configuration
- Authentication methods tested
- Errors encountered
- Troubleshooting steps
- Screenshots of successful labs

**Note:** Perform remote-access and security testing only on systems you own or have explicit permission to access.
