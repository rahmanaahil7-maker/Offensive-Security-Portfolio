
# Linux File Permissions and Access Control

## 1. Basic Permissions

| Permission | Number | Meaning |
|---|---:|---|
| Read (r) | 4 | Read file |
| Write (w) | 2 | Modify file |
| Execute (x) | 1 | Execute file |

## 2. Permission Examples

| Command | Meaning |
|---|---|
| chmod 640 file | Owner RW, Group R |
| chmod 755 file | Owner RWX, Others RX |
| chmod u+x file | Add execute to owner |
| chmod g+w file | Add write to group |
| chmod o-r file | Remove read from others |

## 3. Special Permissions

- SUID: Executes with file owner's privileges.
- SGID: Uses file group privileges; directories inherit group.
- Sticky Bit: Restricts deletion in shared directories.

## 4. ACL

ACL provides permissions to specific users or groups.

Commands:
- getfacl file
- setfacl -m u:user:r file
- setfacl -x u:user file

## 5. Sudoers

- Controls sudo access.
- Check permissions using sudo -l.
- Use visudo to safely edit sudoers.

## 6. Linux Capabilities

Capabilities divide root privileges into smaller permissions.

Example:
- CAP_NET_RAW
- CAP_NET_BIND_SERVICE

## 7. Least Privilege

Give users only the permissions required for their work.

## 8. Practical Lab

1. Created permission-lab directory.
2. Applied chmod 640.
3. Tested symbolic permissions.
4. Tested SGID.
5. Tested Sticky Bit.
6. Inspected ACL.
7. Inspected Linux capabilities.

## 9. Security Research

### SUID Risk
Misconfigured or vulnerable SUID programs can allow privilege escalation.

### Capabilities
They divide traditional root privileges into smaller individual permissions.

### Sudo Misconfiguration
Unnecessary sudo permissions can allow privilege escalation.
