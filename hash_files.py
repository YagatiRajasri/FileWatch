import hashlib
import os

def hash_file(path):
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            while chunk := f.read(4096):
                h.update(chunk)
        return h.hexdigest()
    except OSError as e:
        print("Error:", e)
        return None

for name in sorted(os.listdir("test_folder")):
    path = os.path.join("test_folder", name)
    if os.path.isfile(path):
        print(name, ":", hash_file(path))