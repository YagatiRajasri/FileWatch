import hashlib, os, sys, time, fnmatch, logging

logging.basicConfig(filename="filewatch.log", level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s")

def load_ignore():
    try:
        with open("ignore.txt") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return ["*.tmp", ".git"]

def ignored(path, patterns):
    return any(fnmatch.fnmatch(os.path.basename(path), p) or p in path for p in patterns)

def hash_file(path):
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            while chunk := f.read(4096):
                h.update(chunk)
        return h.hexdigest()
    except (PermissionError, FileNotFoundError, OSError) as e:
        logging.error(f"Cannot read {path}: {e}")
        print(f"\033[93m[ERROR] {path}: {e}\033[0m")
        return None

def scan(folder, patterns):
    result = {}
    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if not ignored(d, patterns)]
        for name in files:
            path = os.path.join(root, name)
            if not ignored(path, patterns):
                result[path] = hash_file(path)
    return result

def watch(folder, interval):
    patterns = load_ignore()
    old = scan(folder, patterns)
    print(f"Watching {folder} every {interval} seconds. Press Ctrl+C to stop.")
    logging.info(f"Started watching {folder}")
    try:
        while True:
            time.sleep(interval)
            new = scan(folder, patterns)
            for path in new:
                if path not in old:
                    msg = f"NEW FILE: {path}"
                elif new[path] != old[path]:
                    msg = f"CHANGED: {path}"
                else:
                    continue
                print(f"\033[91m[ALERT] {msg}\033[0m")
                logging.warning(msg)
            for path in old:
                if path not in new:
                    msg = f"DELETED: {path}"
                    print(f"\033[91m[ALERT] {msg}\033[0m")
                    logging.warning(msg)
            old = new
    except KeyboardInterrupt:
        print("\nStopped cleanly.")
        logging.info("Monitor stopped")

if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "watch":
        folder = sys.argv[2] if len(sys.argv) > 2 else "test_folder"
        interval = int(sys.argv[3]) if len(sys.argv) > 3 else 5
        watch(folder, interval)
    else:
        print("Use: python monitor.py watch test_folder 5")