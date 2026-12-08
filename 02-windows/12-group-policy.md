# Active Directory Group Policy (GPO)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/6fiPhdzNyV)

---

## What are Active Directory Policies?
AD Policies (GPOs) are rules and configurations enforced by a Domain Controller on users, computers, or groups within a Windows domain.

- **Local Policies (`gpedit.msc`):** Applied to standalone systems or Workgroups.
- **Domain Policies (GPMC):** Applied to domain-joined systems via **Group Policy Management Console**.

---

## Implementing Group Policies
1. Create an **Organizational Unit (OU)** (e.g., `Restricted user`) and move target user/computer accounts into it.
2. Open **Group Policy Management** (`Administrative Tools → Group Policy Management`).
3. Expand your domain → **Group Policy Objects** → create a new GPO or right-click **Default Domain Policy** → **Edit** (and link the GPO to the target OU).

---

## Common Group Policy Examples

1. **Password Policy:**  
   `Computer Configuration → Policies → Windows Settings → Security Settings → Account Policies → Password Policy`
2. **Prohibit Control Panel Access:**  
   `User Configuration → Policies → Administrative Templates → Control Panel → Prohibit access to Control Panel and PC Settings`
3. **Desktop Wallpaper Policy:**  
   `User Configuration → Policies → Administrative Templates → Desktop → Desktop Wallpaper` *(provide UNC path of shared image)*
4. **Bypass Recycle Bin on Delete:**  
   `User Configuration → Policies → Administrative Templates → Windows Components → File Explorer → Do not move deleted files to Recycle Bin`
5. **Disable Right-Click Context Menu:**  
   `User Configuration → Policies → Administrative Templates → Windows Components → File Explorer → Remove File Explorer’s default context menu`
6. **Disable Command Prompt:**  
   `User Configuration → Administrative Templates → System → Prevent access to the command prompt`
7. **Disable Task Manager:**  
   `User Configuration → Administrative Templates → System → Ctrl+Alt+Del Options → Remove Task Manager`
8. **Hide Drives in My Computer:**  
   `User Configuration → Administrative Templates → Windows Components → File Explorer → Hide these specified drives in My Computer`
9. **Restrict Software Installations:**  
   `User Configuration → Administrative Templates → Windows Components → Windows Installer → Disable Windows Installer`
10. **Disable USB / Removable Devices:**  
    `Computer Configuration → Policies → Administrative Templates → System → Device Installation → Device Installation Restrictions → Prevent installation of removable devices → Enabled`

---

## Force Apply Group Policy
Run on the target machine or DC:
```cmd
gpupdate /force
```
