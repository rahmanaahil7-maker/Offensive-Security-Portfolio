
# Linux Filesystem Internals

## 1. Linux Filesystem Hierarchy (FHS)

Linux uses a hierarchical filesystem structure. Everything starts from the root directory `/`.

| Directory | Purpose |
|---|---|
| /etc | System configuration files |
| /var | Logs and frequently changing data |
| /usr | User applications and utilities |
| /opt | Optional third-party software |
| /tmp | Temporary files |
| /dev | Device files |
| /proc | Process and kernel information |
| /sys | Hardware and device information |
| /home | User personal directories |

### Practical Commands

```bash
ls -lah /
find /etc -maxdepth 2 -type f
```

## 2. Inodes

An inode is a data structure used by Linux filesystems to store file metadata.

It contains:
- File permissions
- Owner and group
- File size
- Timestamps
- Disk block information
- Link count

An inode does NOT store the filename or actual file content.

### Practical

```bash
ls -i filename.txt
stat filename.txt
```

## 3. Hard Links vs Symbolic Links

### Hard Link

A hard link is another filename pointing to the same inode as the original file.

### Symbolic Link

A symbolic link is a shortcut that points to the pathname of another file.

| Hard Link | Symbolic Link |
|---|---|
| Shares the same inode | Has a different inode |
| Works if original filename is deleted | Breaks if target is deleted |
| Normally stays on same filesystem | Can cross filesystems |
| References the same file data | References a pathname |

### Practical Experiment

```bash
mkdir ~/linux-lab
cd ~/linux-lab

echo "Linux Security Lab" > original.txt

ln original.txt hardlink.txt
ln -s original.txt symlink.txt

ls -li
```

Delete original and test:

```bash
rm original.txt

cat hardlink.txt
cat symlink.txt
```

Observation:
- Hard link still works.
- Symbolic link becomes broken.

## 4. /proc vs /sys

Both are virtual filesystems provided by the Linux kernel.

### /proc
Provides information about running processes and kernel information.

Examples:

```bash
ls /proc
cat /proc/cpuinfo
cat /proc/meminfo
```

### /sys
Provides information about hardware devices, drivers and kernel objects.

Example:

```bash
ls /sys/class
```

| /proc | /sys |
|---|---|
| Process information | Device information |
| Kernel information | Hardware information |
| Process monitoring | Device monitoring |

## 5. Mount Points

Mounting means attaching a filesystem to a directory in the Linux filesystem hierarchy.

Example: A USB drive can be mounted at `/media/username/USB`.

### Practical Commands

```bash
df -hT
lsblk -f
```

- df -hT: Displays filesystem disk usage.
- lsblk -f: Displays storage devices, partitions and filesystem types.

## 6. File Descriptors

A file descriptor (FD) is a number used by a process to identify an opened file or resource.

Linux has three standard file descriptors:

| FD | Name | Purpose |
|---|---|---|
| 0 | stdin | Standard Input |
| 1 | stdout | Standard Output |
| 2 | stderr | Standard Error |

## 7. Pipes and Redirection

### Output Redirection

Overwrite a file:

```bash
echo "Hello Linux" > test.txt
```

Append content:

```bash
echo "Linux Security" >> test.txt
```

Redirect errors:

```bash
ls /wrongfolder 2> error.txt
```

Discard errors:

```bash
ls /wrongfolder 2>/dev/null
```

### Pipes

A pipe sends the output of one command as input to another command.

Example:

```bash
ls /etc | grep passwd
```

Security log example:

```bash
cat /var/log/auth.log | grep "Failed"
```

Note: The auth.log file may not exist on every Linux distribution.

## 8. /etc/passwd vs /etc/shadow

### /etc/passwd

Stores basic user account information:
- Username
- User ID (UID)
- Group ID (GID)
- Home directory
- Login shell

Command:

```bash
cat /etc/passwd
```

### /etc/shadow

Stores password hashes and password aging information.

Access is restricted to privileged users.

Command:

```bash
sudo cat /etc/shadow
```

Never upload /etc/shadow contents to GitHub.

## 9. Important Commands Summary

| Command | Purpose |
|---|---|
| ls -lah / | List root directory |
| find /etc -maxdepth 2 -type f | Find configuration files |
| df -hT | Check disk usage |
| lsblk -f | View storage devices |
| stat /etc/passwd | View file metadata |
| file /etc/passwd | Identify file type |
| ls -li | View inode numbers |
| cat /proc/cpuinfo | View CPU information |

## 10. Key Learnings

After completing this topic, I learned:

1. Linux filesystem hierarchy and important directories.
2. How inodes identify files internally.
3. Difference between hard links and symbolic links.
4. How /proc and /sys provide kernel information.
5. How Linux mounts storage devices.
6. How file descriptors and standard streams work.
7. How pipes and redirection work.
8. Difference between /etc/passwd and /etc/shadow.

## 11. Practical Completion

- [x] Filesystem hierarchy explored.
- [x] Inodes inspected using stat and ls -i.
- [x] Hard link and symbolic link experiment.
- [x] /proc and /sys explored.
- [x] Disk information checked.
- [x] Pipes and redirection practiced.
