# Router Password Recovery (Breaking)

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/41u87zyBJo)

---

## Cisco Router Password Recovery via ROMmon

If you forget a router password, you can recover access by interrupting the boot sequence and entering **ROMmon (ROM Monitor) mode**.

### Step-by-Step Procedure

1. **Connect via Console Cable**
   - Use PuTTY, Tera Term, or HyperTerminal (`9600 baud, 8 data bits, no parity, 1 stop bit, no flow control`).
2. **Reboot & Interrupt Boot**
   - Power cycle the router and press `Ctrl + C` (break signal) during startup.
3. **Change Configuration Register in ROMmon**
   ```ios
   rommon 1> confreg 0x2142
   ```
   *(Tells the router to ignore `startup-config` on boot.)*
4. **Restart the Router**
   ```ios
   rommon 2> reset
   ```
5. **Enter Privileged EXEC Mode (No password needed)**
   ```ios
   Router> enable
   ```
6. **Load Existing Startup Config into RAM**
   ```ios
   Router# copy startup-config running-config
   ```
7. **Set New Passwords**
   ```ios
   Router(config)# enable secret newpassword
   ```
8. **Restore Normal Boot Register**
   ```ios
   Router(config)# config-register 0x2102
   ```
9. **Save Configuration**
   ```ios
   Router# write
   ! or: Router# copy running-config startup-config
   ```
