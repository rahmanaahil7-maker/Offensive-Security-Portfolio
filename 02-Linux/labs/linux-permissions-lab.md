
# Linux Permissions Security Lab

## 1. Objective

To understand Linux file permissions, ownership, special permissions and Access Control Lists (ACL). Identify insecure permission configurations and learn how they can affect system security.

## 2. Lab Environment

- OS: Kali Linux / Ubuntu
- Shell: Bash
- User: Non-root user with sudo privileges

## 3. Tools Required

- Linux Terminal
- chmod
- chown
- chgrp
- ls
- getfacl
- setfacl
- find

## 4. Practical Tasks

### Task 1: View File Permissions

Create a test file:

```bash
touch testfile.txt
ls -l testfile.txt
```

Observe:
- File owner
- Group
- Read permissions
- Write permissions
- Execute permissions

### Task 2: Modify File Permissions

```bash
chmod 755 testfile.txt
ls -l testfile.txt

chmod 600 testfile.txt
ls -l testfile.txt

chmod 644 testfile.txt
ls -l testfile.txt
```

Understand the difference between 755, 600 and 644 permissions.

### Task 3: Change File Ownership

```bash
sudo chown root:root testfile.txt
ls -l testfile.txt
```

Observe how ownership changes.

### Task 4: Understand Special Permissions

Check SUID files:

```bash
find / -type f -perm -4000 2>/dev/null
```

Check SGID files:

```bash
find / -type f -perm -2000 2>/dev/null
```

Understand:
- SUID: Executes a program with the file owner's effective privileges.
- SGID: Executes a program with the file group's effective privileges.
- Sticky Bit: Restricts deletion of files in shared directories.

### Task 5: Understand ACL

Check ACL permissions:

```bash
getfacl testfile.txt
```

Set an ACL entry:

```bash
sudo setfacl -m u:nobody:r testfile.txt
```

Verify:

```bash
getfacl testfile.txt
```

Remove the ACL entry:

```bash
sudo setfacl -x u:nobody testfile.txt
```

### Task 6: Identify Insecure Permissions

Find world-writable files in a test directory:

```bash
mkdir permission-lab
touch permission-lab/test.txt
chmod 777 permission-lab/test.txt

find permission-lab -type f -perm -0002
```

Understand why world-writable permissions can create security risks.

## 5. Security Analysis

Investigate the following security issues:

- Files with unnecessary write permissions.
- Incorrect ownership.
- World-writable files.
- Unexpected SUID binaries.
- Excessive ACL permissions.

## 6. Remediation

- Apply the principle of least privilege.
- Avoid unnecessary 777 permissions.
- Review SUID and SGID binaries.
- Assign correct file ownership.
- Audit ACL entries regularly.

## 7. Key Learnings

- Understanding Linux permission models.
- Managing file ownership.
- Identifying special permission bits.
- Auditing insecure file permissions.
- Understanding Linux privilege-related security risks.

## 8. Lab Result

Status: Pending Practical Completion

Add actual terminal screenshots, command outputs and observations after completing the lab.
