
# Bash Fundamentals

## 1. Introduction

Bash is a command-line shell and scripting language used for Linux administration and automation.

## 2. Variables

```bash
#!/bin/bash

name="Security Researcher"

echo "Hello, $name"
```

## 3. User Input

```bash
#!/bin/bash

read -p "Enter your name: " name

echo "Welcome, $name"
```

## 4. Conditional Statements

```bash
#!/bin/bash

read -p "Enter a number: " number

if [ "$number" -gt 10 ]; then
    echo "Number is greater than 10"
else
    echo "Number is 10 or less"
fi
```

## 5. For Loop

```bash
#!/bin/bash

for port in 22 80 443
do
    echo "Checking port: $port"
done
```

## 6. While Loop

```bash
#!/bin/bash

count=1

while [ "$count" -le 5 ]
do
    echo "$count"
    ((count++))
done
```

## 7. Functions

```bash
#!/bin/bash

greet() {
    echo "Welcome to Bash scripting"
}

greet
```

## 8. Command-Line Arguments

```bash
#!/bin/bash

echo "First argument: $1"
echo "Second argument: $2"
echo "All arguments: $@"
```

## 9. File Operations

```bash
touch test.txt
echo "Linux Security" > test.txt
cat test.txt
cp test.txt backup.txt
mv backup.txt notes.txt
```

## 10. System Information

```bash
hostname
whoami
uname -a
uptime
df -h
free -h
ip addr
```

## 11. Script Execution

```bash
chmod +x script.sh
./script.sh
```

## 12. Cybersecurity Applications

- System administration.
- Log monitoring.
- File auditing.
- Reconnaissance automation.
- Security checks.
- Repetitive task automation.

## 13. Key Learnings

- Bash syntax.
- Variables.
- Conditions.
- Loops.
- Functions.
- File operations.
- Command-line arguments.
