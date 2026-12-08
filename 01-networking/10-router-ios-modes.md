# Router IOS Modes

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/jPEO8e7Bks)

---

## Introduction to Cisco IOS
- **IOS (Internetwork Operating System):** Proprietary operating system for Cisco devices.
- **CLI (Command-Line Interface):** Primary interface for configuring and managing IOS.

---

## IOS Modes Overview

| Mode | Prompt | Description |
| :--- | :--- | :--- |
| **User EXEC** | `Router>` | Default mode after login. Limited monitoring commands; no configuration allowed. |
| **Privileged EXEC** | `Router#` | Full access to `show`/`debug` commands. Accessed via `enable`. |
| **Global Configuration** | `Router(config)#` | Configure device-wide settings. Accessed via `configure terminal`. |
| **Interface Configuration** | `Router(config-if)#` | Configure specific interfaces (IP address, bandwidth, `no shutdown`). |
| **Sub-Interface Configuration** | `Router(config-subif)#` | Configure virtual interfaces (e.g., VLANs / Frame Relay via `interface fa0/0.1`). |
| **Line Configuration** | `Router(config-line)#` | Configure terminal lines (console, Telnet, SSH). |
| **Dynamic Routing Config** | `Router(config-router)#` | Configure dynamic routing protocols (RIP, EIGRP, OSPF). |
| **DHCP Configuration** | `Router(dhcp-config)#` | Configure DHCP pools and options on the router. |
| **ROMMON Mode** | `rommon 1 >` | Recovery/diagnostics when IOS is missing, corrupt, or interrupted (`Ctrl+C` within 60s of boot). |

---

## Key Mode Transition Commands

```ios
Router> enable                              ! Enter Privileged EXEC mode
Router# configure terminal                  ! Enter Global Configuration mode
Router(config)# exit                        ! Step back one mode
Router(config-if)# end                      ! Return directly to Privileged EXEC (or Ctrl+Z)
Router# write                               ! Save running-config to startup-config
Router# copy running-config startup-config  ! Save running-config to NVRAM
```
