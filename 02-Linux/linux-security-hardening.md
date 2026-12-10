
# Linux Security Hardening

## 1. System Updates

```bash
sudo apt update
sudo apt upgrade
```

## 2. Firewall Configuration

```bash
sudo ufw status
sudo ufw enable
sudo ufw status verbose
```

## 3. Check SSH Configuration

```bash
sudo nano /etc/ssh/sshd_config
```

Review:
- PermitRootLogin
- PasswordAuthentication
- PubkeyAuthentication

## 4. Check SUID Files

```bash
find / -perm -4000 -type f 2>/dev/null
```

## 5. Authentication Logs

```bash
sudo journalctl -u ssh
```

## Findings
Add actual findings from your own Linux VM.
