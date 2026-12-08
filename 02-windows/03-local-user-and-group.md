# Local User and Group Management

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/UZjrMEN1tl)

---

## Key Concepts

1. **Local Users and Groups** (`lusrmgr.msc`)
   - Apply only to the local machine/server.
   - **Local User:** Account that can log in only to that local machine.
   - **Local Group:** Collection of local users for shared permissions (e.g., `Administrators`, `Users`).

2. **Domain Users and Groups** (`dsa.msc` — Active Directory Users and Computers)
   - Managed in Active Directory; a **Domain User** can log in to any computer in the domain.

3. **Group Types**
   - **Security Groups:** Used to assign permissions to resources.
   - **Distribution Groups:** Used primarily for email distribution lists (no security permissions).

---

## User Management Commands (`net user`)

```cmd
:: Open GUI tool
lusrmgr.msc

:: Create a new local user
net user User1 Welcome@123 /add

:: Delete an existing user
net user User1 /delete

:: Change a user's password
net user User2 NewPassW0rd

:: Display user information
net user User2

:: Enable or disable a user account
net user User3 /active:no
net user User3 /active:yes
```

---

## Group Management Commands (`net localgroup`)

```cmd
:: Create a new local group
net localgroup Developers /add

:: Add a user to a group
net localgroup Developers JohnDoe /add

:: Remove a user from a group
net localgroup Developers JohnDoe /delete

:: Display group members and info
net localgroup Developers

:: Delete a local group
net localgroup Developers /delete
```
