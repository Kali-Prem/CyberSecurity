# Router Basic Commands

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/X_AWJe7FhQ)

---

## 1. User EXEC Mode (`Router>`)

| Command | Purpose |
| :--- | :--- |
| `enable` | Move to Privileged EXEC mode |
| `exit` | Log out of the CLI session |
| `ping <IP>` | Test connectivity (ICMP echo) |
| `traceroute <IP>` | Trace path to a destination |
| `telnet <IP/hostname>` | Open a Telnet connection |
| `ssh <IP/hostname>` | Open a secure SSH connection |
| `show clock` | Display system clock |
| `show arp` | Display ARP table |
| `show hosts` | Show domain names, name servers, host table |
| `show users` | Show active terminal lines |
| `show flash` | Show flash memory file system |
| `show version` | Show system hardware/software info |
| `show interfaces` | Display interface status and configuration |
| `show protocols` | Show active network protocols |
| `show history` | Display session command history |
| `show ip interface brief` | Summary of IP interface status |

---

## 2. Privileged EXEC Mode (`Router#`)

| Command | Purpose |
| :--- | :--- |
| `show running-config` | View current (unsaved) configuration in RAM |
| `show startup-config` | View saved configuration in NVRAM |
| `show ip interface brief` | Quick view of interface status |
| `show ip protocols` | List configured routing protocols |
| `show ip route` | Show IP routing table |
| `write` / `copy running-config startup-config` | Save current configuration |
| `reload` | Reboot the router |
| `erase startup-config` | Erase saved configuration (factory reset) |
| `dir flash` / `dir nvram` | List files on flash / NVRAM |

---

## 3. Global Configuration Mode (`Router(config)#`)

```ios
hostname <name>                        ! Set router hostname
no ip domain-lookup                    ! Disable DNS lookup for mistyped commands
enable password <password>             ! Set plaintext privileged password
enable secret <password>               ! Set encrypted privileged password
service password-encryption            ! Encrypt all plaintext passwords in config
banner motd #Your Message#             ! Set Message of the Day banner
username <user> password <password>    ! Create local user account
no username <user>                     ! Delete user account
```

---

## 4. Interface Configuration Mode (`Router(config-if)#`)

```ios
interface FastEthernet0/0              ! Select interface
ip address 192.168.1.1 255.255.255.0   ! Assign IP and subnet mask
no shutdown                            ! Enable the interface
clock rate <clock_rate>                ! Set clock rate (DCE serial)
no ip address                          ! Remove IP address
shutdown                               ! Disable the interface
no clock rate                          ! Remove clock rate
```

---

## 5. Line Configuration Mode (`Router(config-line)#`)

```ios
line console 0                         ! Access console line
line vty 0 4                           ! Access Telnet/SSH lines
password <your_password>               ! Set line password
login                                  ! Enable password checking
```

---

## 6. Routing & DHCP Modes

```ios
! Routing Configuration Mode
router rip                             ! Enter RIP/EIGRP/OSPF config
network <IP>                           ! Advertise network

! DHCP Configuration Mode
ip dhcp pool <name>                    ! Create DHCP pool
network <IP> <subnet_mask>             ! Define DHCP network
default-router <gateway_IP>            ! Set default gateway
dns-server <DNS_IP>                    ! Set DNS server
```

---

## Handy CLI Shortcuts
- `Tab` — Auto-complete command
- `?` — Context-sensitive help
- `Ctrl + Z` — Exit directly to Privileged EXEC mode
