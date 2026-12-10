
# SSH Configuration and Security Lab

## 1. Objective

To understand Secure Shell (SSH), configure SSH access, test key-based authentication and identify common SSH security misconfigurations.

## 2. Lab Environment

- OS: Kali Linux / Ubuntu
- SSH Server: OpenSSH
- SSH Client: OpenSSH Client
- Environment: Local Virtual Machine

## 3. Tools Required

- ssh
- ssh-keygen
- ssh-copy-id
- systemctl
- journalctl
- nano
- sshd

## 4. Practical Tasks

### Task 1: Check SSH Service

```bash
sudo systemctl status ssh
```

If SSH server is not installed:

```bash
sudo apt update
sudo apt install openssh-server
```

Start SSH:

```bash
sudo systemctl enable --now ssh
```

### Task 2: Check SSH Configuration

```bash
sudo nano /etc/ssh/sshd_config
```

Review these configuration options:

```text
PermitRootLogin
PasswordAuthentication
PubkeyAuthentication
Port
```

Understand the security purpose of each setting.

### Task 3: Generate SSH Keys

```bash
ssh-keygen -t ed25519
```

Check generated keys:

```bash
ls -la ~/.ssh/
```

Understand:
- Private key
- Public key
- Key-based authentication

Never upload private SSH keys to GitHub.

### Task 4: Test SSH Connection

Check the local IP:

```bash
hostname -I
```

Connect to your authorized lab machine:

```bash
ssh username@IP_ADDRESS
```

Replace the username and IP address with your actual lab details.

### Task 5: Inspect SSH Logs

On Ubuntu:

```bash
sudo journalctl -u ssh
```

On systems using authentication logs:

```bash
sudo tail -n 50 /var/log/auth.log
```

Observe successful and failed authentication events.

### Task 6: Validate SSH Configuration

```bash
sudo sshd -t
```

If no output appears, the configuration syntax check has passed.

After making configuration changes, reload SSH:

```bash
sudo systemctl reload ssh
```

Keep an existing working session open while testing a new connection.

## 5. Security Analysis

Investigate:

- Root login permissions.
- Password-based authentication.
- Public key authentication.
- Weak SSH configurations.
- Failed login attempts.
- SSH service exposure.

## 6. Remediation

- Disable direct root SSH login where appropriate.
- Prefer SSH key authentication.
- Restrict SSH access to authorized users.
- Monitor authentication logs.
- Keep OpenSSH updated.
- Use firewall rules to restrict unnecessary access.

## 7. Key Learnings

- SSH service management.
- SSH key generation.
- Authentication mechanisms.
- SSH configuration auditing.
- Log monitoring.
- Secure remote administration.

## 8. Lab Result

Status: Completed
