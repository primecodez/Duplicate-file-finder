import os
import hashlib

SOURCE_FOLDER = "test_folder"

def get_file_hash(file_path):
    hasher = hashlib.md5()

    with open(file_path, "rb") as f:
        content = f.read()
        hasher.update(content)

    return hasher.hexdigest()


def find_duplicates():
    hashes = {}  # store file_hash → file_name

    for file in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, file)

        if os.path.isfile(file_path):
            file_hash = get_file_hash(file_path)

            if file_hash in hashes:
                print(f"Duplicate found: {file} == {hashes[file_hash]}")
            else:
                hashes[file_hash] = file

find_duplicates()
