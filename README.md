# FileWatch: File Integrity Monitor

Scanning or attacking systems you do not own or have written permission to test is illegal. This tool only monitors my own test folder.

## How to Run
python hash_files.py
2. Make a change inside `test_folder`, then run `python hash_files.py` again to detect it.
3. Run `python report.py` to generate the dashboard.
4. Open `dashboard.html` in a browser to see the result.
## What I Learned
SHA-256 hashing with hashlib, reading files in binary mode, and detecting file changes.

## Limitations

- It only detects file changes, it does not restore or repair files.
- The dashboard is static, so `report.py` must be run again to refresh it.
- This tool is made for my own local test folder only.
![FileWatch Dashboard](dashboard.png)