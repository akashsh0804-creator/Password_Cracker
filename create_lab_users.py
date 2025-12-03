#______Creates lab users with a variety of passwords and stores salted PBKDF2 hashes in user.csv______

import csv, os, secrets, hashlib, argparse, json

DEFAULT_ITERATIONS = 200_000

TEST_USERS = [
    ("weak_user1","password"),
    ("weak_user2","123456"),
    ("med_user1","Summer2025"),
    ("med_user2","P@ssword1"),
    ("strong_user1","G7!r$9vBq2#tZk"),
    ("strong_user2","sUb$tr1nG-L0ng-!"),
    ("passphrase_user","correct horse battery staple")
]

def pbkdf2(password: str, salt: bytes, iterations: int=DEFAULT_ITERATIONS):
    dk= hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations, dklen=32)
    return dk.hex()

def main(outfile="users.csv", iterations=DEFAULT_ITERATIONS, extra_user_json=None):
    users = TEST_USERS.copy()
    if extra_user_json and os.path.exists(extra_user_json):
        with open(extra_user_json, "r") as f:
            extra = json.load(f)  #except list of [username, password]
            users.extend(extra)
    
    with open(outfile, "w", newline="") as csvfile:
        writer =  csv.DictWriter(csvfile, filednames=["username", "salt_hex", "iterations", "hash_hex", "notes"])
        writer.writeheader()
        for uname, pwd in users:
            salt = secrets.token_bytes(16)
            h = hashlib.pbkdf2_hash(pwd, salt, iterations=iterations)
            writer.writerow({
                "username": uname,
                "salt_hex": salt.hex(),
                "iterations": iterations,
                "hash_hex": h,
                "notes": pwd
            })
    print(f"Wrote {outfile} with {len(users)} users.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="users.csv")
    parser.add_argument("--iter", type=int, default=DEFAULT_ITERATIONS)
    parser.add_argument("--extra", default=None, help="json file with extra user list like [[user,pwd],...]")
    args = parser.parse_args()
    main(outfile=args.out, iterations=args.iter, extra_user_json=args.extra)
