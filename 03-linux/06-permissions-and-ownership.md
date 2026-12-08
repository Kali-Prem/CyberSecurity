# File Permissions and Ownership

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/tcF9LVqrhj?mode=page)

---

## File Permissions (`chmod`)

Every file and directory has 3 permissions (**Read `r`**, **Write `w`**, **Execute `x`**) for 3 entities (**User/Owner `u`**, **Group `g`**, **Others `o`**):

- Check permissions: `ls -l <file>` or `ls -ld <directory>`
- Format: `- rwx r-x r--` (Type | Owner | Group | Others)

### Numeric (Octal) Permission Values

| Number | Permission | Symbolic |
| :---: | :--- | :---: |
| `0` | No permission | `---` |
| `1` | Execute | `--x` |
| `2` | Write | `-w-` |
| `3` | Write + Execute | `-wx` |
| `4` | Read | `r--` |
| `5` | Read + Execute | `r-x` |
| `6` | Read + Write | `rw-` |
| `7` | Read + Write + Execute | `rwx` |

### `chmod` Examples

```bash
# Symbolic mode
chmod u=rwx,g=rx,o=r /path/to/file
chmod g=rx,o=rx /path/to/file

# Numeric mode
chmod 755 /path/to/script.sh
chmod 644 /path/to/file.txt

# Recursive (-R)
chmod -R 775 /path/to/directory/
```

---

## File Ownership (`chown` / `chgrp`)

```bash
chown <username> <file_or_dir>              # Change owner
chgrp <groupname> <file_or_dir>             # Change group
chown <username>:<groupname> <file_or_dir>  # Change both owner and group

# Recursive (-R)
chown -R <username> <directory>
chgrp -R <groupname> <directory>
```
