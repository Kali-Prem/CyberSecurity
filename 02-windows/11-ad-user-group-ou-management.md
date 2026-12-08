# AD User, Group & OU Management

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/ESBMZL0VEL)

---

## GUI Management (ADUC — `dsa.msc`)

### Users
- **Create:** Right-click OU → **New → User** → enter Name, Logon Name, Password.
- **Modify / Reset Password:** Right-click user → **Properties** (or **Reset Password**).
- **Delete:** Right-click user → **Delete**.

### Groups
- **Group Types:**
  - **Security Group:** Assigns permissions to resources.
  - **Distribution Group:** Email distribution lists only (no security permissions).
- **Group Scopes:**
  - **Domain Local:** Permissions for resources in the same domain.
  - **Global:** Members from same domain; usable in any trusted domain.
  - **Universal:** Members from any domain in forest; usable across all.

### Organizational Units (OUs)
- Used to logically group objects, **delegate administrative control**, and **apply Group Policies (GPOs)**.
- Right-click domain → **New → Organizational Unit**.
- Right-click OU → **Delegate Control** to grant specific admin permissions.

---

## CLI Management (`ds*` Commands)

### Distinguished Name (DN) Terms
| Abbreviation | Meaning | Example |
| :--- | :--- | :--- |
| **DN** | Distinguished Name | `"CN=John,OU=IT,DC=company,DC=local"` |
| **CN** | Common Name | `CN=John` |
| **OU** | Organizational Unit | `OU=IT` |
| **DC** | Domain Component | `DC=company,DC=local` |

### Command Reference

| Command | Purpose |
| :--- | :--- |
| `dsquery` | Query AD objects |
| `dsadd` | Add AD objects (`user`, `group`, `ou`) |
| `dsmod` | Modify existing AD objects |
| `dsmove` | Move or rename AD objects |
| `dsrm` | Delete AD objects |
| `dsget` | Display properties of an AD object |

### Examples

```cmd
:: Query all users, groups, or OUs
dsquery user *
dsquery group *
dsquery ou *

:: Add OU, Group, and User
dsadd ou "OU=OUName,DC=DCName,DC=Example"
dsadd group "CN=GroupName,DC=DCName,DC=Example"
dsadd user "CN=username,OU=OUName,DC=DCName,DC=Example" -pwd abc@123

:: Add user to group / disable or enable user
dsmod group "CN=GroupName,DC=DCName,DC=Example" -addmbr "CN=UserName,OU=OUName,DC=DCName,DC=Example"
dsmod user "CN=UserName,OU=OUName,DC=DCName,DC=Example" -disabled yes

:: Move or rename object
dsmove "CN=UserName,CN=Users,DC=DCName,DC=Example" -newparent "OU=OUName,DC=DCName,DC=Example"
dsmove "CN=UserName,OU=OUName,DC=DCName,DC=Example" -newname "NewName"

:: Get properties / Delete object
dsget user "CN=UserName,OU=OUName,DC=DCName,DC=Example"
dsrm "CN=UserName,OU=OUName,DC=DCName,DC=Example"
```
