# Linux Package Management

## 1. Introduction

Package management is the process of installing, updating, upgrading, configuring and removing software packages in a Linux operating system.

Different Linux distributions use different package managers.

## 2. APT – Debian / Ubuntu / Kali Linux

### Update Package Repository
```bash
sudo apt update
```

### Upgrade Installed Packages
```bash
sudo apt upgrade
```

### Install a Package
```bash
sudo apt install nmap
```

### Remove a Package
```bash
sudo apt remove nmap
```

### Completely Remove a Package
```bash
sudo apt purge nmap
```

### Search for a Package
```bash
apt search wireshark
```

### Display Package Information
```bash
apt show nmap
```

### Remove Unnecessary Dependencies
```bash
sudo apt autoremove
```

## 3. DPKG – Debian Package Manager

### Install a .deb File
```bash
sudo dpkg -i package.deb
```

### List Installed Packages
```bash
dpkg -l
```

### Check Whether a Package Is Installed
```bash
dpkg -s nmap
```

### Remove a Package
```bash
sudo dpkg -r package-name
```

## 4. Snap Package Manager

### Install a Package
```bash
sudo snap install package-name
```

### List Installed Snap Packages
```bash
snap list
```

### Remove a Package
```bash
sudo snap remove package-name
```

## 5. Package Management for Red Hat-Based Systems

### DNF Commands
```bash
sudo dnf check-update
sudo dnf upgrade
sudo dnf install package-name
sudo dnf remove package-name
dnf search package-name
dnf info package-name
```

## 6. Repository Management

Repositories are software storage locations from which Linux downloads packages.

Check APT repository configuration:
```bash
cat /etc/apt/sources.list
```

Check additional repository files:
```bash
ls /etc/apt/sources.list.d/
```

## 7. Practical Tasks

- [x] Update Kali Linux package repositories.
- [x] Install Nmap using APT.
- [x] Verify Nmap installation.
- [x] Check installed package information.
- [x] Remove a test package.
- [x] Identify unnecessary dependencies.
- [x] Explore APT repository configuration.

## 8. Cybersecurity Applications

Package management is important in penetration testing because security professionals frequently install and maintain tools such as:

- Nmap – Network scanning
- Wireshark – Network traffic analysis
- Burp Suite – Web application security testing
- Gobuster – Directory enumeration
- Metasploit – Security testing framework

## 9. Key Takeaways

- APT manages packages on Debian-based distributions.
- DPKG handles individual Debian packages.
- DNF manages packages on Fedora and other compatible distributions.
- Repository updates refresh package information.
- Package upgrades install newer available versions.

**Environment:** Kali Linux  
**Category:** Linux Administration / Offensive Security
