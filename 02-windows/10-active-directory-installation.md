# Installing Active Directory (ADDS Setup)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/eRR3TQmJTU)

---

## Prerequisites
1. Assign a **Static IP Address** to the server.
2. Configure **DNS Server** (or install alongside ADDS).
3. Set a strong **Administrator Password**.

---

## Step 1: Install ADDS Role
1. Open **Server Manager** → **Add Roles and Features**.
2. Select **Active Directory Domain Services** → **Add Features**.
3. Complete the wizard → **Install**.
4. **Do not close** — click **"Promote this server to a domain controller"**.

---

## Step 2: Promote to Domain Controller
1. **Deployment Configuration:** Select **Add a new forest** → enter **Root Domain Name** (e.g., `company.local`).
2. **Domain Controller Options:** Set a strong **DSRM (Directory Services Restore Mode) Password**.
3. **DNS / Additional Options / Paths:** Review defaults (`C:\Windows\NTDS\`, `SYSVOL`).
4. **Prerequisites Check:** Verify checks pass → **Install** (server reboots automatically).

---

## Step 3: Manage Users & Join a Client Machine
- Open ADUC with `dsa.msc` → right-click **Users** → **New → User** to create a domain account.
- **On the Client Machine:**
  1. Set the client's **DNS Server IP** to the Domain Controller's static IP.
  2. **This PC → Properties → Change Settings → Change**.
  3. Switch from **Workgroup** to **Domain** (enter `company.local`) → enter domain credentials → **Restart**.
