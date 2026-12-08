# Linux FTP Server (`vsftpd`)

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/ji6Iug8Ula?mode=page)

---

## Overview
- **Ports:** `21` (Control), `20` (Data in Active mode; Passive mode uses high/ephemeral ports)
- **Packages:** `vsftpd` (Server), `ftp` (Client)
- **Config File:** `/etc/vsftpd/vsftpd.conf`
- **Anonymous Root:** `/var/ftp` (Regular user root: `/home/<username>`)

---

## Server Setup (Anonymous FTP)

```bash
# 1. Install vsftpd
yum install vsftpd -y

# 2. Create test files for anonymous access
mkdir -p /var/ftp/share
touch /var/ftp/f1.txt /var/ftp/f2.txt

# 3. Enable anonymous login in /etc/vsftpd/vsftpd.conf
#    anonymous_enable=YES

# 4. Start & enable service (and stop firewall for lab testing)
systemctl start vsftpd
systemctl enable vsftpd
systemctl stop firewalld
```

### Enable Anonymous Upload
```bash
mkdir -p /var/ftp/upload
chmod 757 /var/ftp/upload/
# In /etc/vsftpd/vsftpd.conf uncomment:
#   anon_upload_enable=YES
systemctl restart vsftpd
setenforce 0
```

---

## Linux FTP Client Usage

```bash
yum install ftp -y              # Install FTP client
ftp <server-ip>                 # Connect (username: anonymous, blank password)
```

| FTP Prompt Command | Purpose |
| :--- | :--- |
| `ls` | List remote files |
| `get <file>` | Download a file |
| `put <file>` | Upload a file |
| `mget *.*` | Download multiple files |
| `mput *.*` | Upload multiple files |
| `bye` / `exit` | Close FTP session |
