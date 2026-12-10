
# Linux User and Group Management Security Lab

## 1. Objective

To understand Linux user and group management, account security, password management and privilege assignment.

## 2. Lab Environment

- OS: Kali Linux / Ubuntu
- Shell: Bash
- Access: Local Virtual Machine

## 3. Tools Required

- useradd
- usermod
- userdel
- passwd
- id
- groups
- getent
- sudo
- chage

## 4. Practical Tasks

### Task 1: Create a New User

```bash
sudo useradd -m labuser
sudo passwd labuser
```

Verify:

```bash
id labuser
```

### Task 2: Create a Group

```bash
sudo groupadd securitylab
```

Verify:

```bash
getent group securitylab
```

### Task 3: Add User to a Group

```bash
sudo usermod -aG securitylab labuser
```

Verify:

```bash
groups labuser
```

### Task 4: Inspect User Information

```bash
cat /etc/passwd
```

Check a particular account:

```bash
getent passwd labuser
```

Understand:
- Username
- User ID (UID)
- Group ID (GID)
- Home directory
- Default shell

### Task 5: Inspect Password Information

```bash
sudo cat /etc/shadow
```

Understand why password hashes must be protected.

Never publish actual password hashes or sensitive account information on GitHub.

### Task 6: Check Sudo Privileges

```bash
sudo -l
```

Check group membership:

```bash
groups
```

Understand how excessive sudo permissions can create security risks.

### Task 7: Check Password Aging

```bash
sudo chage -l labuser
```

Understand password expiration and account aging policies.

### Task 8: Remove Test User and Group

```bash
sudo userdel -r labuser
sudo groupdel securitylab
```

Verify:

```bash
id labuser
getent group securitylab
```

## 5. Security Analysis

Investigate:

- Unnecessary user accounts.
- Users with excessive privileges.
- Unrestricted sudo permissions.
- Weak password policies.
- Incorrect group assignments.
- Inactive accounts.

## 6. Remediation

- Remove unnecessary accounts.
- Apply strong password policies.
- Restrict sudo access.
- Review group memberships.
- Disable unused accounts.
- Regularly audit user privileges.

## 7. Key Learnings

- Linux user administration.
- Group management.
- Account enumeration.
- Password policy auditing.
- Sudo privilege management.

## 8. Lab Result

Status: Completed

