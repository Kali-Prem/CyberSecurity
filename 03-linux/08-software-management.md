# Linux Software Management

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/jFw_I1L5ea?mode=page)

---

## 1. RHEL-Based (RHEL, CentOS, Fedora, Rocky, AlmaLinux)

### RPM (Red Hat Package Manager)
```bash
rpm -qa                         # List all installed RPM packages
rpm -ivh <package>.rpm          # Install an RPM package
rpm -qi <package_name>          # Show details of installed package
rpm -Uvh <package>.rpm          # Upgrade an installed package
rpm -e <package_name>           # Remove/uninstall package
```

### YUM / DNF (With Dependency Resolution)
1. Mount RHEL ISO (e.g., `/run/media/root/RHEL-9-5-0...`) and copy `AppStream` & `BaseOS` to a local folder (e.g., `/root/Documents/rhel`).
2. Create `/etc/yum.repos.d/package.repo`:
   ```ini
   [AppStream]
   name=AppStream
   baseurl=file:///root/Documents/rhel/AppStream
   enabled=1
   gpgcheck=0

   [BaseOS]
   name=BaseOS
   baseurl=file:///root/Documents/rhel/BaseOS
   enabled=1
   gpgcheck=0
   ```
3. YUM / DNF Commands:
   ```bash
   yum clean all                # Clear cache
   yum repolist                 # List configured repositories
   yum update                   # Update packages
   yum install <package>        # Install package (or: dnf install <package>)
   yum remove <package>         # Remove package
   yum search <keyword>         # Search package metadata
   yum info <package>           # Show package description
   yum history                  # View transaction history
   ```

---

## 2. Debian & Ubuntu-Based (Kali, Parrot, Ubuntu, Mint)

```bash
sudo apt update                 # Refresh package index
sudo apt install <package>      # Install package
sudo dpkg -i <package>.deb      # Install local .deb file
sudo apt --fix-broken install   # Fix missing dependencies
```

---

## 3. Arch-Based (Arch, Manjaro, EndeavourOS)

```bash
sudo pacman -Syu <package>      # Sync & install package
yay -S <package>                # Install from AUR
```

---

## 4. openSUSE

```bash
sudo zypper install <package>   # Install with Zypper
sudo rpm -ivh <package>.rpm     # Install local RPM
```
