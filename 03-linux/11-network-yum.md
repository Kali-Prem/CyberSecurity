# Network YUM Repository (Over FTP)

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/WWyd7gc9Ee?mode=page)

---

## Server-Side Setup
1. Assign a **Static IP** and install `vsftpd`.
2. Copy `AppStream` and `BaseOS` folders into `/var/ftp/pub/rhel/`:
   ```bash
   mkdir -p /var/ftp/pub/rhel
   # Copy AppStream and BaseOS into /var/ftp/pub/rhel/
   ```
3. Enable anonymous login in `/etc/vsftpd/vsftpd.conf`:
   `anonymous_enable=YES`
4. Create `/etc/yum.repos.d/netyum.repo`:
   ```ini
   [APPSTREAM]
   name=Appstream Repo
   baseurl=ftp://<server-ip>/pub/rhel/AppStream
   enabled=1
   gpgcheck=0

   [BASEOS]
   name=Baseos Repo
   baseurl=ftp://<server-ip>/pub/rhel/BaseOS
   enabled=1
   gpgcheck=0
   ```
5. Start `vsftpd` and disable firewall/SELinux for lab access:
   ```bash
   systemctl start vsftpd
   systemctl enable vsftpd
   systemctl stop firewalld
   systemctl disable firewalld
   setenforce 0
   ```

---

## Client-Side Setup
Create `/etc/yum.repos.d/yumclient.repo` on client machines:
```ini
[APPSTREAM]
name=Appstream Repo
baseurl=ftp://<yum-server-ip>/pub/rhel/AppStream
enabled=1
gpgcheck=0

[BASEOS]
name=Baseos Repo
baseurl=ftp://<yum-server-ip>/pub/rhel/BaseOS
enabled=1
gpgcheck=0
```
