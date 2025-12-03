#Summarizes cracked.csv and users.csv to produce crack rates and per-policy stats

import csv, argparse

def load_users(users_file):
    d = {}
    with open(users_file, newline="") as f:
        for r in csv.DictReader(f):
            d[r["username"]] = r
    return d

def load_cracked(cracked_file):
    d = {}
    with open(cracked_file, newline="") as f:
        for r in csv.DictReader(f):
            d[r["username"]] = r
    return d

def summarize(users_file="users.csv", cracked_file="cracked.csv"):
    users = load_users(users_file)
    cracked = load_cracked(cracked_file)
    total = len(users)
    cracked_count = len(cracked)
    print(f"Total accounts: {total}")
    print(f"Cracked: {cracked_count} ({cracked_count/total*100:.1f}%)")
    print("\nCracked accounts detail:")
    print("username\tpassword\tguesses\ttime_sec")
    for u, info in cracked.items():
        print(f"{u}\t{info['password']}\t{info['guesses']}\t{info['time_sec']}")
    print("\nRemaining accounts:")
    for u in users:
        if u not in cracked:
            print(u)
    return

if __name__ == "__main__":
    import sys
    users = sys.argv[1] if len(sys.argv) > 1 else "users.csv"
    cracked = sys.argv[2] if len(sys.argv) > 2 else "cracked.csv"
    summarize(users,cracked)
    