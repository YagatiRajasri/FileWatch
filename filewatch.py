import hashlib
import json
import os
import sys

def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

def snapshot(folder):
    result = {}
    for root, dirs, files in os.walk(folder):
        for name in files:
            full = os.path.join(root, name)
            relative = os.path.relpath(full, folder)
            result[relative] = hash_file(full)
    return result

def baseline(folder):
    data = snapshot(folder)
    with open("baseline.json", "w") as f:
        json.dump(data, f, indent=2)
    print(f"Baseline saved: {len(data)} files")

def check(folder):
    with open("baseline.json") as f:
        old = json.load(f)
    new = snapshot(folder)

    added = set(new) - set(old)
    deleted = set(old) - set(new)
    modified = {p for p in set(old) & set(new) if old[p] != new[p]}

    if not added and not deleted and not modified:
        print("No changes detected.")
        return

    print("Added files:")
    for p in sorted(added):
        print(" +", p)
    print("Modified files:")
    for p in sorted(modified):
        print(" *", p)
    print("Deleted files:")
    for p in sorted(deleted):
        print(" -", p)

if __name__ == "__main__":
    command = sys.argv[1]
    folder = sys.argv[2]
    if command == "baseline":
        baseline(folder)
    elif command == "check":
        check(folder)