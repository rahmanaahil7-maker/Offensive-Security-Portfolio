
# Bash Scripting

## 1. System Information Collector

### Objective
Collect basic Linux system information.

### Script
```bash
#!/bin/bash

echo "Hostname:"
hostname

echo "Current User:"
whoami

echo "Kernel:"
uname -r

echo "IP Address:"
hostname -I

echo "Disk Usage:"
df -h
```

### Execution
```bash
chmod +x system-info.sh
./system-info.sh
```

### Expected Output
Document your actual terminal output here.

### Learning
Explain what each command does.
