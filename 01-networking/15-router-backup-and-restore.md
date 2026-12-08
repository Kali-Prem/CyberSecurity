# Router Backup and Restore

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/orfYD9puBu)

---

## Overview
When routers are upgraded or replaced, configurations can be backed up and restored using **TFTP** or **FTP** servers.

### Requirements
- TFTP or FTP server must be reachable over the network (verify with `ping`).

### Types & Methods
- **Backup Types:** NVRAM Backup (`startup-config`) and Flash Backup (`IOS`).
- **TFTP:** No authentication required.
- **FTP:** Requires username & password authentication.

---

## 1. TFTP Backup & Restore (Server IP: `192.168.2.100`)

### Backup NVRAM to TFTP
```ios
Router# copy startup-config tftp
Address or name of remote host []? 192.168.2.100
Destination filename [Router-config]? backup
```

### Restore NVRAM from TFTP
```ios
Router# copy tftp running-config
Address or name of remote host []? 192.168.2.100
Source filename []? backup
Destination filename [running-config]? [Press Enter]
Router# write
```

---

## 2. FTP Backup & Restore (Server IP: `192.168.2.100`)

### Backup NVRAM to FTP
```ios
Router(config)# ip ftp username sam
Router(config)# ip ftp password 123
Router# copy startup-config ftp
Address or name of remote host []? 192.168.2.100
Destination filename [India-confg]? backup
```

### Restore NVRAM from FTP
```ios
Router# copy ftp running-config
Address or name of remote host []? 192.168.2.100
Source filename []? backup
Destination filename [running-config]? [Press Enter]
Router# write
```

---

## Summary

| Operation | Protocol | Authentication | Command |
| :--- | :--- | :---: | :--- |
| **Backup** | TFTP | No | `copy startup-config tftp` |
| **Restore** | TFTP | No | `copy tftp running-config` |
| **Backup** | FTP | Yes | `ip ftp username`, `ip ftp password`, `copy startup-config ftp` |
| **Restore** | FTP | Yes | `copy ftp running-config` |
