# Linux Users, Groups & Sudo Privileges

## 1. Objective

Understand Linux user and group management, file ownership, permissions, and sudo privileges. Learn how to inspect and manage user accounts securely.

## 2. Important Linux Files

| File | Purpose |
|---|---|
| `/etc/passwd` | Stores user account information |
| `/etc/shadow` | Stores password hashes and password-related information |
| `/etc/group` | Stores group information |
| `/etc/sudoers` | Defines sudo permissions |
| `/etc/sudoers.d/` | Additional sudo configuration files |

## 3. User Enumeration

### Commands

```bash
whoami
id
id root
who
w
users
cat /etc/passwd
getent passwd
```

### Important Points

- `whoami`: Displays current username.
- `id`: Displays UID, GID and group memberships.
- `who`: Shows currently logged-in users.
- `w`: Displays logged-in users and their activities.
- `/etc/passwd`: Contains user account information.

### Practical Task

1. Identify your current username.
2. Find your UID and GID.
3. Identify users with UID 0.
4. Check available user accounts.

## 4. Group Enumeration

### Commands

```bash
groups
id
cat /etc/group
getent group
```

### Important Points

- Groups help manage permissions.
- Users can belong to multiple groups.
- Group membership can affect access to files and system resources.

### Practical Task

```bash
getent group sudo
getent group adm
getent group docker
```

Identify which users belong to these groups.

## 5. User Management

### Create a User

```bash
sudo useradd -m testuser
```

### Set Password

```bash
sudo passwd testuser
```

### Modify User

```bash
sudo usermod -aG sudo testuser
```

### Check User Information

```bash
id testuser
getent passwd testuser
```

### Delete User

```bash
sudo userdel -r testuser
```

**Note:** Perform these operations only on your own lab VM.

## 6. Group Management

### Create Group

```bash
sudo groupadd security
```

### Add User to Group

```bash
sudo usermod -aG security testuser
```

### Check Group Membership

```bash
groups testuser
```

### Delete Group

```bash
sudo groupdel security
```

## 7. Sudo Privilege Enumeration

### Commands

```bash
sudo -l
sudo -v
cat /etc/sudoers
ls -la /etc/sudoers.d/
```

### Important Points

- `sudo -l`: Lists commands the current user can execute through sudo.
- `sudo -v`: Validates or refreshes sudo credentials.
- `/etc/sudoers`: Defines sudo access rules.

### Security Assessment

Check for:

- Excessive sudo privileges.
- Unnecessary administrative access.
- Broad command permissions.
- Insecure sudo configurations.
- Unexpected `NOPASSWD` permissions.

Never modify sudoers directly using a normal text editor. Use `visudo` when configuring your own lab.

## 8. File Ownership & Permissions

### Commands

```bash
ls -l
stat filename
chown user filename
chgrp group filename
chmod 755 filename
```

### Permission Reference

| Permission | Numeric Value |
|---|---|
| Read (r) | 4 |
| Write (w) | 2 |
| Execute (x) | 1 |

Example:

```bash
chmod 755 script.sh
```

Meaning:
- Owner: Read, Write, Execute
- Group: Read, Execute
- Others: Read, Execute

## 9. Practical Lab

Perform the following tasks in your Kali Linux VM:

1. Create a user named `labuser`.
2. Create a group named `pentest`.
3. Add `labuser` to the `pentest` group.
4. Verify UID and GID.
5. Check sudo privileges.
6. Create a test file.
7. Change its ownership.
8. Set permissions to 640.
9. Verify permissions using `ls -l`.
10. Remove the test user and group after completing the lab.

## 10. Security Findings & Observations

Record your findings:

| Test | Result |
|---|---|
| Current user enumeration | Pending |
| UID/GID identification | Pending |
| Group enumeration | Pending |
| Sudo privilege inspection | Pending |
| File permission analysis | Pending |
| User and group management | Pending |

## 11. Key Takeaways

- Linux users and groups control access to system resources.
- UID 0 represents root-level identity.
- Sudo controls administrative command execution.
- Incorrect permissions can expose sensitive files.
- Excessive sudo privileges can increase system security risks.

## 12. References

- Linux Manual: https://man7.org/linux/man-pages/
- GTFOBins: https://gtfobins.github.io/
- HackTricks Linux: https://book.hacktricks.wiki/en/linux-hardening/
