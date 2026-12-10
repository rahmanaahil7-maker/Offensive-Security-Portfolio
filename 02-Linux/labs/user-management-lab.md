sudo useradd testuser
sudo passwd testuser
sudo usermod -aG sudo testuser
id testuser
groups testuser
cat /etc/passwd
sudo cat /etc/shadow
sudo userdel testuser
