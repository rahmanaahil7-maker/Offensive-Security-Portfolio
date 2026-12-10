# Linux File System

## 1. Introduction

Linux uses a hierarchical file system structure that starts from the root directory `/`.

Everything in Linux is treated as a file, including directories, devices, and system resources.

The Linux filesystem follows the Filesystem Hierarchy Standard (FHS).

## 2. Linux Directory Structure

| Directory | Purpose |
|---|---|
| `/` | Root directory |
| `/bin` | Essential user commands |
| `/sbin` | System administration commands |
| `/etc` | System configuration files |
| `/home` | Regular users' home directories |
| `/root` | Root user's home directory |
| `/var` | Logs, caches and variable data |
| `/tmp` | Temporary files |
| `/usr` | User applications and utilities |
| `/opt` | Optional third-party software |
| `/dev` | Device files |
| `/proc` | Process and kernel information |
| `/sys` | Kernel and hardware information |
| `/boot` | Bootloader and kernel files |
| `/mnt` | Temporary mount points |
| `/media` | Removable media mount points |

## 3. Important Filesystem Commands

### Navigation
```bash
pwd
ls -la
cd /etc
cd ..
cd ~
```

### File and Directory Operations
```bash
touch test.txt
mkdir test
mkdir -p test/subfolder
cp file.txt backup.txt
mv file.txt newfile.txt
rm file.txt
rmdir test
```

### File Inspection
```bash
cat /etc/passwd
less /etc/passwd
head -n 10 /etc/passwd
tail -n 20 /var/log/syslog
file /bin/bash
stat /etc/passwd
```

## 4. Hidden Files

Linux files beginning with a dot (`.`) are hidden files.

Examples:
- `.bashrc`
- `.profile`
- `.ssh`
- `.bash_history`

List hidden files:
```bash
ls -la
```

## 5. File Permissions

Linux uses three permission categories:

- User (u)
- Group (g)
- Others (o)

Permission types:

| Permission | Symbol | Numeric Value |
|---|---|---|
| Read | r | 4 |
| Write | w | 2 |
| Execute | x | 1 |

Example:
```bash
-rwxr-xr--
```

### Permission Commands

```bash
ls -l
chmod 755 script.sh
chmod 644 file.txt
chmod u+x script.sh
chown user:user file.txt
```

## 6. Symbolic Links and Hard Links

### Symbolic Link
```bash
ln -s original.txt shortcut.txt
```

### Hard Link
```bash
ln original.txt hardlink.txt
```

Inspect links:
```bash
ls -li
readlink shortcut.txt
```

## 7. Disk and Filesystem Information

```bash
df -h
du -sh /home
lsblk
mount
findmnt
```

## 8. Important Files for Security Testing

| File/Directory | Security Relevance |
|---|---|
| `/etc/passwd` | User account information |
| `/etc/shadow` | Password hashes (restricted) |
| `/etc/group` | Group information |
| `/etc/sudoers` | Sudo privileges |
| `/etc/ssh/sshd_config` | SSH server configuration |
| `/var
