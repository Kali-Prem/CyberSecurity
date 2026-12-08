# Linux HTTP (Apache `httpd`)

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/aHFNr9cIWs?mode=page)

---

## Apache (`httpd`) Reference
- **Ports:** `80` (HTTP), `443` (HTTPS)
- **RHEL Package / Service:** `httpd`
- **Document Root:** `/var/www/html`
- **Main Config:** `/etc/httpd/conf/httpd.conf`
- **Virtual Hosts:** `/etc/httpd/conf.d/*.conf`

---

## 1. IP-Based Web Hosting (Default Port 80)

```bash
# Install Apache
yum install http* -y

# Create website content
mkdir -p /var/www/html/web1
echo "Welcome" > /var/www/html/web1/index.html
```

Create `/etc/httpd/conf.d/www.conf`:
```apache
<VirtualHost 192.168.1.10:80>
    ServerAdmin mysite1
    DocumentRoot /var/www/html/web1
    ServerName 192.168.1.10
</VirtualHost>
```

```bash
systemctl start httpd
systemctl stop firewalld
# Access: http://192.168.1.10
```

---

## 2. Hosting on a Non-Default Port (Port 81)

```bash
mkdir -p /var/www/html/web2
echo "Welcome to India" > /var/www/html/web2/index.html
```

Add to `/etc/httpd/conf.d/www.conf`:
```apache
Listen 81

<VirtualHost 192.168.1.10:81>
    ServerAdmin mysite1
    DocumentRoot /var/www/html/web2
    ServerName 192.168.1.10
</VirtualHost>
```

```bash
systemctl restart httpd
# Access: http://192.168.1.10:81
```
