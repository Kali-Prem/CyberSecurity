# Linux File Sharing (NFS)

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/MqgEs8vsnl)

---

## Overview
**NFS (Network File System)** allows Linux hosts to mount and access remote directories over a network as if they were local.

- **Port:** `2049`
- **Package:** `nfs-utils`
- **Services:** `rpcbind`, `nfs-server`
- **Config File:** `/etc/exports`
- **Versions:** NFSv2 (legacy), NFSv3 (64-bit files, async writes), NFSv4 (firewall-friendly, default on RHEL 6+).

---

## NFS Server Configuration

```bash
# 1. Install NFS package
yum install nfs-utils -y

# 2. Create shared directory and sample files
mkdir /share
touch /share/f1.txt /share/f2.txt
chmod 777 /share
```

3. Configure `/etc/exports`:
   ```text
   /share *(ro,sync)                # Read-only for all clients
   /share 192.168.1.0/24(ro,sync)   # Read-only for subnet
   /share 192.168.1.10(rw,sync)     # Read-write for specific host
   ```

4. Start services & verify:
   ```bash
   systemctl start rpcbind nfs-server
   systemctl enable rpcbind nfs-server
   exportfs                         # List active NFS exports
   systemctl stop firewalld         # For lab testing
   ```

---

## NFS Client Mounting

```bash
# List available shares on server
showmount -e 192.168.1.10

# Temporary mount
mkdir -p /dir
mount 192.168.1.10:/share /dir

# Permanent mount: add to /etc/fstab
# 192.168.1.10:/share  /dir  nfs  defaults  0 0
mount -a
```
