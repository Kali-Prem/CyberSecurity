# Basic Windows CMD Commands

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/VnWtEkKQhS)

---

## Basic Commands

```cmd
:: Open CMD: Win + R -> cmd -> Enter
winver                          :: Check Windows version
cd                              :: Display current directory
dir                             :: List files and folders
cd foldername                   :: Enter folder
cd ..                           :: Go back one folder
mkdir foldername                :: Create a new folder
rmdir foldername                :: Delete an empty folder
rmdir /s foldername             :: Delete folder and all contents
echo Hello > file.txt           :: Create a file with content
type nul > file.txt             :: Create an empty file
type file.txt                   :: View file contents
del file.txt                    :: Delete a file
cls                             :: Clear screen
exit                            :: Exit CMD
```

---

## System & Process Commands

```cmd
ipconfig                        :: Check IP address and network info
shutdown /s -t 0                :: Shut down PC immediately
shutdown /r                     :: Restart PC
tasklist                        :: List running processes
tasklist /svc                   :: List all running services
taskkill /IM notepad.exe /F     :: Force kill process by image name
taskkill /PID 1234 /F           :: Force kill process by PID
systeminfo                      :: Detailed system information
driverquery                     :: View installed drivers
```

---

## File & Directory Management

```cmd
ren oldname.txt newname.txt     :: Rename a file
copy file.txt D:\Backup\        :: Copy a file
move file.txt D:\Backup\        :: Move a file
xcopy C:\src D:\dst /E /I       :: Copy folder & subfolders (/E) as directory (/I)
del /S /Q C:\foldername         :: Delete all files in folder (/S subdirs, /Q quiet)
dir /s /b filename.txt          :: Find a specific file recursively
dir /s /b *.txt                 :: Find all .txt files recursively
```

---

## User & Account Commands

```cmd
net user                                    :: List local user accounts
net user username password /add             :: Create a new user
net user username /delete                   :: Delete a user
net user username newpassword               :: Change a user's password
net user administrator /active:yes          :: Enable Administrator account
net user administrator /active:no           :: Disable Administrator account
```

---

## Network & Wi-Fi Commands

```cmd
ping google.com                             :: Test connectivity
tracert google.com                          :: Trace route to destination
netstat -a                                  :: View active connections
netstat -an                                 :: View open ports and connections (numeric)
ipconfig /flushdns                          :: Flush DNS resolver cache
nslookup myip.opendns.com resolver1.opendns.com  :: Get public IP address
net session                                 :: Check who is connected via SMB/shares
netsh wlan show profiles                    :: List saved Wi-Fi profiles
netsh wlan show profile name="Wi-Fi_Name" key=clear  :: View saved Wi-Fi password
```

---

## Disk, Security & Firewall Commands

```cmd
chkdsk C:                                   :: Check disk health
fsutil volume diskfree C:                   :: Check free disk space
wmic logicaldisk get name                   :: List all drives
format D: /FS:NTFS                          :: Format drive as NTFS (erases all data!)

attrib +h +s "SecretFolder"                 :: Hide folder (hidden + system)
attrib -h -s "SecretFolder"                 :: Unhide folder

netsh advfirewall set allprofiles state on  :: Enable Windows Firewall
netsh advfirewall set allprofiles state off :: Disable Windows Firewall
```
