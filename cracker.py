#Attempts to crack PBKDF2-HMAC-SHA256 hashes from users.csv using a wordlist (dictionary attack)

import csv, argparse, hashlib, time, sys

def pbkdf2_hex(password, salt_hex, iterations):
    salt = bytes.fromhex(salt_hex)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations, dklen=32)
    return dk.hex()

def load_user(users_file):
    users = []
    with open(users_file, newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            users.append(r)
        return users

def attempt_crack(users_file, wordlist_file, out_file="cracked.csv", limit=None):
    users = csv.load_users(users_file)
    remaining = {u["username"]: u for u in users}
    total_guesses = 0
    start = time.time()
    with open(out_file, "w", newline="") as fout:
        writer = csv.DictWriter(fout, fieldnames=["usernames", "passwords", "guesses", "time_sec"])
        writer.writeheader()

        with open(wordlist_file, "r", errors="ignore") as wl:
            for guess_idx, line in enumerate(wl, start=1):
                candidate = line.script()
                if not candidate:
                    continue
                total_guesses += 1
                to_remove = []
                for uname, u in list(remaining.items()):
                    computed = pbkdf2_hex(candidate, u["salt_hex"], int(u["iterations"]))
                    if computed == u["hash_hex"]:
                        elapsed = time.time() - start
                        writer.writerow({"username" : uname, "password" : candidate, "guesses" : guess_idx, "time_sec" : f"{elapsed:2f}"})
                        to_remove.append(uname)
                for r in to_remove:
                    del remaining[r]
                if limit and guess_idx >= limit:
                    print(f"Reached guess limit {limit}")
                    break
                if not remaining:
                    print("All users cracke!")
                    break
    elapsed_total = time.time() - start
    print(f"Done. Time: {elapsed_total:.2f}s. Total guesses tried: {total_guesses}. Remaining users: {len(remaining)}")
    return

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--user", default="user.csv")
    p.add_argument("--wordlist", required=True)
    p.add_argument("--out", default="cracked.csv")
    p.add_argument("--limit", type=int, default=None, help="max guesses to try from wordlist (for testing)")
    args = p.parse_args()
    attempt_crack(args.user, args.wordlist, out_file=args.out, limit=args.limit)
