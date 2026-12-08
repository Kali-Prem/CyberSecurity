#!/usr/bin/env python3
"""Offline dictionary hash cracker and hash generator (MD5, SHA1, SHA256, SHA512)."""

import argparse
import hashlib

ALGORITHMS = {
    32: "md5",
    40: "sha1",
    64: "sha256",
    128: "sha512",
}


def hash_text(text: str, algo: str) -> str:
    """Compute hexadecimal digest of text using the specified algorithm."""
    return hashlib.new(algo, text.encode("utf-8")).hexdigest()


def crack_hash(target_hash: str, wordlist_path: str, algo: str | None) -> str | None:
    """Attempt to match target_hash against each line in wordlist_path."""
    target = target_hash.strip().lower()
    detected = algo or ALGORITHMS.get(len(target))
    if not detected:
        raise ValueError("Could not auto-detect hash type. Specify --algo (md5, sha1, sha256, sha512).")

    print(f"[*] Cracking ({detected.upper()}) against {wordlist_path}...")
    with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as fh:
        for idx, line in enumerate(fh, 1):
            word = line.rstrip("\r\n")
            if hash_text(word, detected) == target:
                print(f"[+] MATCH FOUND (line {idx}): {word}")
                return word
    print("[-] No match found in wordlist.")
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Offline Hash Generator & Dictionary Cracker")
    parser.add_argument("-H", "--hash", help="Target hex hash to crack")
    parser.add_argument("-w", "--wordlist", help="Path to wordlist file (e.g., rockyou.txt)")
    parser.add_argument("-a", "--algo", choices=["md5", "sha1", "sha256", "sha512"], help="Hash algorithm")
    parser.add_argument("-g", "--generate", help="Generate hash for a plaintext string instead of cracking")
    args = parser.parse_args()

    if args.generate:
        algo = args.algo or "sha256"
        print(f"{algo.upper()}: {hash_text(args.generate, algo)}")
    elif args.hash and args.wordlist:
        crack_hash(args.hash, args.wordlist, args.algo)
    else:
        parser.error("Provide either --generate <text> OR both --hash <hex> and --wordlist <file>.")


if __name__ == "__main__":
    main()
