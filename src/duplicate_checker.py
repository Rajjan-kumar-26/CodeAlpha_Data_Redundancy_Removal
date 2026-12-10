
import hashlib
import os

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def find_duplicates(folder_path):
    hashes = {}
    duplicates = []
    unique_files = []

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if not os.path.isfile(file_path):
            continue

        file_hash = calculate_hash(file_path)

        if file_hash in hashes:
            duplicates.append({
                "file": filename,
                "duplicate_of": hashes[file_hash]
            })
        else:
            hashes[file_hash] = filename
            unique_files.append(file_path)

    return unique_files, duplicates
