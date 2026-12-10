
# Linux Processes & Services Enumeration

## 1. Running Processes

Running processes identify karne ke commands.

```bash
ps aux
ps -ef
ps aux | grep root
top
htop
```

**What to check:**
- Processes running as root
- Unusual processes
- Unknown scripts
- Suspicious process names
- Processes running from unusual directories

## 2. Process Details

```bash
ps -p PID -f
cat /proc/PID/cmdline
ls -la /proc/PID/
```

Replace PID with the actual process ID.

## 3. Running Services

System services enumerate karne ke commands.

```bash
systemctl list-units --type=service
systemctl --type=service --state=running
service --status-all
```

## 4. Service Information

```bash
systemctl status SERVICE_NAME
systemctl cat SERVICE_NAME
systemctl show SERVICE_NAME
```

**What to check:**
- Services running as root
- Unusual service configurations
- Writable service files
- Unexpected startup services

## 5. Network-Related Processes

```bash
ss -tulpn
ss -antp
lsof -i
netstat -tulpn
```

**What to check:**
- Listening ports
- Unknown network services
- Unexpected connections
- Processes associated with open ports

## 6. Scheduled Tasks

```bash
crontab -l
sudo crontab -l
ls -la /etc/cron.d/
ls -la /etc/cron.daily/
cat /etc/crontab
```

**What to check:**
- Root scheduled tasks
- Writable scripts
- Unusual scheduled commands
- Scripts executed automatically

## 7. Startup Services

```bash
systemctl list-unit-files --type=service
systemctl is-enabled SERVICE_NAME
```

## 8. Security Enumeration Checklist

- [ ] Enumerated running processes
- [ ] Identified root-owned processes
- [ ] Enumerated running services
- [ ] Checked service configurations
- [ ] Identified listening ports
- [ ] Checked scheduled tasks
- [ ] Checked startup services
- [ ] Investigated suspicious processes

## 9. Practical Lab Findings

| Finding | Observation |
|---|---|
| Running Processes | Add your observation |
| Root Processes | Add your observation |
| Running Services | Add your observation |
| Listening Ports | Add your observation |
| Cron Jobs | Add your observation |
| Suspicious Services | Add your observation |

## 10. Key Takeaways

Document your practical findings and explain
how process and service enumeration helps
identify potential Linux privilege escalation vectors.
