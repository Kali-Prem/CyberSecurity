# Linux File Compression & Archiving

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/5Hn_Nv0SzC?mode=page)

---

## Single-File Compression Tools

| Tool | Compress | Decompress | Extension |
| :--- | :--- | :--- | :--- |
| **gzip** | `gzip filename` | `gunzip filename.gz` | `.gz` |
| **bzip2** | `bzip2 filename` | `bunzip2 filename.bz2` | `.bz2` |
| **xz** | `xz filename` | `unxz filename.xz` | `.xz` |

---

## Archiving with `tar`

### Basic `tar` Operations
```bash
tar -cvf archive.tar /path/to/data      # Create .tar archive
tar -tvf archive.tar                    # List archive contents
tar -xvf archive.tar                    # Extract archive in current dir
tar -xvf archive.tar -C /target/dir     # Extract to specific directory
```

### Compressed `tar` Archives
```bash
# Create
tar -czvf archive.tar.gz directory/     # gzip (.tar.gz)
tar -cjvf archive.tar.bz2 directory/    # bzip2 (.tar.bz2)
tar -cJvf archive.tar.xz directory/     # xz (.tar.xz)

# Extract
tar -xzvf archive.tar.gz                # Extract gzip
tar -xjvf archive.tar.bz2               # Extract bzip2
tar -xJvf archive.tar.xz                # Extract xz
```

### Common `tar` Flags
| Flag | Meaning |
| :--- | :--- |
| `-c` / `-x` / `-t` | Create / Extract / List contents |
| `-f` | Specify archive filename |
| `-v` | Verbose output (`-vv` for extra detail) |
| `-z` / `-j` / `-J` | `gzip` / `bzip2` / `xz` compression |
| `-r` / `-u` | Append / Update newer files in archive |
| `--delete` | Remove files from uncompressed archive |
