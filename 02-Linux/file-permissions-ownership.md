# Linux File Permissions & Ownership

## 1. Overview

Linux uses a permission-based security model to control access to files and directories.

Every file and directory has:
- Owner (User)
- Group
- Other users

Permissions determine who can read, modify, or execute a file.

## 2. Understanding Linux Permissions

Linux has three basic permissions:

| Permission | Symbol | Numeric Value | Description |
|---|---|---:|---|
| Read | r | 4 | Read file contents |
| Write | w | 2 | Modify file contents |
| Execute | x | 1 | Execute a file or access a directory |

Example:

```bash
ls -l
```

Output:

```text
-rwxr-xr-- 1 kali kali 1200 Dec 10 script.sh
```

Breakdown:

- `-` : Regular file
- `rwx` : Owner permissions
- `r-x` : Group permissions
- `r--` : Others permissions

## 3. Understanding Permission Numbers

Linux permissions can also be represented numerically.

| Permission | Calculation | Value |
|---|---|---:|
| Read + Write + Execute | 4+2+1 | 7 |
| Read + Write | 4+2 | 6 |
| Read + Execute | 4+1 | 5 |
| Read Only | 4 | 4 |
| No Permission | 0 | 0 |

Common permission examples:

```bash
chmod 755 script.sh
chmod 644 notes.txt
chmod 700 private.sh
chmod 600 secret.txt
```

## 4. chmod – Change File Permissions

The `chmod` command modifies file and directory permissions.

Examples:

```bash
chmod 755 script.sh
chmod 644 notes.txt
chmod u+x script.sh
chmod g-w notes.txt
chmod o-r secret.txt
```

Explanation:

- `u` = Owner
- `g` = Group
- `o` = Others
- `a` = All users
- `+` = Add permission
- `-` = Remove permission

## 5. chown – Change File Ownership

The `chown` command changes file ownership.

Examples:

```bash
sudo chown kali file.txt
sudo chown kali:kali file.txt
sudo chown -R kali:kali project/
```

Check ownership:

```bash
ls -l
```

## 6. chgrp – Change Group Ownership

The `chgrp` command changes the group associated with a file.

```bash
sudo chgrp kali file.txt
```

Verify:

```bash
ls -l file.txt
```

## 7. umask – Default Permission Mask

The `umask` command controls default permissions assigned to newly created files and directories.

Check current umask:

```bash
umask
```

Example:

```bash
umask 022
```

With the usual default base permissions:
- Files: 644
- Directories: 755

## 8. Special Linux Permissions

### SUID (Set User ID)

Allows an executable to run with the file owner's effective privileges.

```bash
find / -perm -4000 -type f 2>/dev/null
```

### SGID (Set Group ID)

Allows an executable to run with its file group's effective privileges. On directories, newly created files generally inherit the directory's group.

```bash
find / -perm -2000 -type f 2>/dev/null
```

### Sticky Bit

On a directory, restricts deletion or renaming of entries to their owner, directory owner, or a privileged user.

```bash
chmod +t shared_directory/
```

Check:

```bash
ls -ld /tmp
```

## 9. Security Risks & Misconfigurations

Common Linux permission vulnerabilities:

1. World-writable sensitive files.
2. Incorrect ownership of system files.
3. SUID binaries with dangerous functionality.
4. Writable scripts executed by privileged users.
5. Sensitive configuration files readable by unauthorized users.
6. Incorrect permissions on SSH private keys.
7. Misconfigured shared directories.

Useful security checks:

```bash
find / -type f -perm -0002 2>/dev/null
find / -type f -perm -4000 2>/dev/null
find / -type f -perm -2000 2>/dev/null
find /home -name "*.sh" -type f 2>/dev/null
```

## 10. Practical Lab

### Lab 1: Create a test file

```bash
mkdir permission-lab
cd permission-lab
touch test.txt
ls -l test.txt
```

### Lab 2: Modify permissions

```bash
chmod 600 test.txt
ls -l test.txt
```

### Lab 3: Test executable permissions

```bash
echo '#!/bin/bash' > script.sh
echo 'echo Linux Permission Lab' >> script.sh
chmod +x script.sh
./script.sh
```

### Lab 4: Test ownership

```bash
sudo chown root:root test.txt
ls -l test.txt
```

### Lab 5: Identify risky permissions

```bash
find . -type f -perm -0002
```

## 11. Offensive Security Relevance

During Linux privilege escalation assessments, file permissions and ownership are important areas to investigate.

An authorized security assessment may involve checking:

- SUID/SGID binaries.
- World-writable files and directories.
- Sensitive configuration files.
- Weak ownership configurations.
- Writable scripts used by privileged processes.
- SSH key permissions.

Reference:
- GTFOBins: https://gtfobins.github.io/
- HackTricks Linux Privilege Escalation: https://book.hacktricks.wiki/en/linux-hardening/privilege-escalation/
- Linux man pages: https://man7.org/linux/man-pages/

## 12. Key Takeaways

- `chmod` changes permissions.
- `chown` changes ownership.
- `chgrp` changes group ownership.
- `umask` controls default permission masks.
- SUID, SGID and Sticky Bit are special permission mechanisms.
- Incorrect permissions can introduce security vulnerabilities.

**Lab Status:** To be completed with practical screenshots and observations.

**Environment:** Kali Linux / VirtualBox

**Purpose:** Linux Administration, Security Auditing and Privilege Escalation Fundamentals.
