# Linux Terminal Commands

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/ArWa3X2UBu?mode=page)

---

## Paths in Linux
- **Absolute Path:** Full path starting from `/` (e.g., `/home/user/Documents/file.txt`).
- **Relative Path:** Path relative to current working directory (e.g., `Documents/file.txt`).

---

## System, Date & Navigation

```bash
date                                # Show current date and time
date --set="mm/dd/yy hh:mm:ss"      # Set date and time
cal                                 # Show current month calendar
cal <year>                          # Show full year calendar
pwd                                 # Print working directory
uname -a                            # Display system/kernel info
hostname                            # Show hostname
hostname <name>                     # Change hostname (temporary)
hostnamectl hostname <name>         # Change hostname (permanent)
init 6                              # Reboot machine
init 0                              # Shutdown machine
```

---

## Directory & File Operations

```bash
cd                                  # Jump to home directory
cd ..                               # Go back 1 directory
cd ../..                            # Go back 2 directories
mkdir <dir>                         # Create directory
mkdir -p /dir1/dir2/dir3            # Create nested directories
ls                                  # List files/folders
ls -l                               # Detailed listing
ls -a                               # Show hidden files (.*)
rmdir <dir>                         # Remove empty directory
rm -rf <dir_or_file>                # Recursively & forcefully delete
touch file.txt                      # Create empty file
```

### Copy (`cp`) & Move (`mv`)

```bash
cp sample.txt /root/var             # Copy file to destination
cp /root/var/sample.txt .           # Copy file to current directory (.)
cp sample.txt /root/Downloads/final.txt    # Copy and rename
cp sample.txt /root/Downloads/.final.txt   # Copy and hide (dotfile)

cp -r example /root/Downloads       # Copy directory recursively
cp -r /root/Music/* /root/Downloads # Copy contents only (not parent folder)
cp -rv . /root/Downloads            # Copy PWD with verbose output

mv sample.txt /root/var             # Move file
mv sample.txt final.txt             # Rename file
mv sample.txt .final.txt            # Hide file
mv .final.txt final.txt             # Unhide file
```

---

## Disk, Process & Search Commands

```bash
df -h                               # Disk space usage (human-readable)
du -sh *                            # Directory/file sizes
ps aux                              # List active processes
top                                 # Real-time process monitor
kill <PID>                          # Terminate process by PID
history                             # Show command history
grep "pattern" file.txt             # Search text patterns in files

# find examples
find /home/user -name "example.txt" # Find by exact name
find /home/user -iname "example.txt"# Case-insensitive find
find /var/log -type f               # Find files only
find / -type d -name "Documents"    # Find directories by name
find / -size +100M                  # Find files larger than 100 MB
```
