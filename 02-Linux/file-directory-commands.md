# Linux File & Directory Commands

## 1. Directory Navigation

| Command | Description | Example |
|---|---|---|
| `pwd` | Current directory show karta hai | `pwd` |
| `ls` | Files and directories list karta hai | `ls -la` |
| `cd` | Directory change karta hai | `cd /home/kali` |
| `cd ..` | Parent directory mein jaata hai | `cd ..` |
| `cd ~` | Home directory open karta hai | `cd ~` |

## 2. Directory Management

| Command | Description | Example |
|---|---|---|
| `mkdir` | New directory create | `mkdir pentesting` |
| `mkdir -p` | Nested directories create | `mkdir -p labs/web/sqlmap` |
| `rmdir` | Empty directory delete | `rmdir old_folder` |
| `rm -r` | Directory and contents delete | `rm -r test_folder` |
| `tree` | Directory structure display | `tree -L 2` |

## 3. File Management

| Command | Description | Example |
|---|---|---|
| `touch` | Empty file create | `touch notes.txt` |
| `cat` | File content display | `cat notes.txt` |
| `less` | File content page-wise read | `less notes.txt` |
| `head` | First 10 lines display | `head notes.txt` |
| `tail` | Last 10 lines display | `tail notes.txt` |
| `cp` | File copy | `cp notes.txt backup.txt` |
| `mv` | Move or rename file | `mv old.txt new.txt` |
| `rm` | Delete file | `rm notes.txt` |
| `file` | Identify file type | `file suspicious.bin` |
| `stat` | File metadata display | `stat notes.txt` |

## 4. Searching Files and Directories

| Command | Description | Example |
|---|---|---|
| `find` | Search files and directories | `find /home/kali -name "*.txt"` |
| `locate` | Search files by name | `locate passwd` |
| `which` | Find executable location | `which nmap` |
| `whereis` | Locate binary, source and manual | `whereis python3` |

### Useful Find Commands

```bash
# Find all PDF files
find . -type f -name "*.pdf"

# Find all directories
find . -type d

# Find files larger than 100MB
find /home/kali -type f -size +100M

# Find files modified in last 24 hours
find . -type f -mtime -1
```

## 5. File Permissions and Ownership

| Command | Description | Example |
|---|---|---|
| `chmod` | Change file permissions | `chmod 755 script.sh` |
| `chown` | Change file owner | `sudo chown kali file.txt` |
| `chgrp` | Change group ownership | `sudo chgrp kali file.txt` |
| `umask` | Set default permission mask | `umask 022` |

### Permission Examples

```bash
chmod 644 notes.txt
chmod 755 script.sh
chmod +x script.sh
chmod -w notes.txt
```

## 6. Useful File Operations

```bash
# Create a file with content
echo "Linux Security Notes" > notes.txt

# Append content
echo "File Management" >> notes.txt

# Count lines, words and characters
wc notes.txt

# Compare two files
diff file1.txt file2.txt

# Search text inside files
grep -n "password" notes.txt

# Display hidden files
ls -la
```

## 7. Cybersecurity Practical Exercises

1. Create a directory named `Linux-Practice`.
2. Inside it, create `Recon`, `Scanning`, and `Reports`.
3. Create 5 text files inside `Recon`.
4. Copy one file into `Reports`.
5. Rename one file using `mv`.
6. Find all `.txt` files using `find`.
7. Search for the word `password` using `grep`.
8. Change a script's permission using `chmod`.
9. Check file metadata using `stat`.
10. Generate a directory tree using `tree`.

## 8. Important Security Notes

- Never execute unknown files without inspecting them.
- Be careful with `rm -rf`.
- Check permissions before executing scripts.
- Avoid unnecessary use of `sudo`.
- Never modify or delete files on systems without authorization.

---
**Practice Environment:** Kali Linux VM  
**Purpose:** Linux Administration, VAPT and Offensive Security  
**Status:** Commands documented and practical exercises pending.
