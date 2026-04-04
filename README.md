Duplicate File Finder ( using Python)

A simple yet powerful Python tool that scans a folder and detects duplicate files based on their content using hashing.

🚀 Features

✅ Detects duplicate files (not just by name, but by content)
✅ Uses hashing for accurate comparison
✅ Works on any folder
✅ Clean and easy-to-understand code
🔜 Option to delete or move duplicates (coming soon)

🧠 How It Works

Instead of comparing file names, this program:

Reads each file
Generates a unique hash (fingerprint) using MD5
Compares hashes of all files
If two files have the same hash → they are duplicates
🛠️ Tech Stack
Python 3
Built-in modules:
os
hashlib
📂 Project Structure
duplicate-file-finder/
│
├── finder.py
├── README.md
└── test_folder/