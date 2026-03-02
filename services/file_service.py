import os
import shutil
import hashlib
import json
import time
from config.settings import UPLOAD_DIR


def check_if_folder_exists():
    if os.path.exists(UPLOAD_DIR):
        return True
    else:
        return False


def create_folder_if_not_exists():
    exists = check_if_folder_exists()
    if exists == False:
        os.makedirs(UPLOAD_DIR)
        return True
    else:
        return False


def generate_file_hash(file_bytes):
    hash_obj = hashlib.md5()
    hash_obj.update(file_bytes)
    hash_result = hash_obj.hexdigest()
    return str(hash_result)


def get_file_size_in_kb(file_bytes):
    size_in_bytes = len(file_bytes)
    size_in_kb = size_in_bytes / 1024
    size_in_kb_rounded = round(size_in_kb, 2)
    return size_in_kb_rounded


def get_file_size_in_mb(file_bytes):
    size_in_kb = get_file_size_in_kb(file_bytes)
    size_in_mb = size_in_kb / 1024
    size_in_mb_rounded = round(size_in_mb, 2)
    return size_in_mb_rounded


def get_file_extension(filename):
    parts = filename.split(".")
    ext = parts[-1]
    return ext


def build_file_path(filename):
    path = os.path.join(UPLOAD_DIR, filename)
    return path


def check_if_file_exists(filename):
    path = build_file_path(filename)
    if os.path.exists(path):
        return True
    else:
        return False


def save_file(filename, file_bytes):
    create_folder_if_not_exists()
    path = build_file_path(filename)
    file_hash = generate_file_hash(file_bytes)
    file_size = get_file_size_in_kb(file_bytes)
    ext = get_file_extension(filename)

    with open(path, "wb") as f:
        f.write(file_bytes)

    # save metadata
    metadata = {
        "filename": filename,
        "hash": file_hash,
        "size_kb": file_size,
        "extension": ext,
        "uploaded_at": time.time(),
        "path": path
    }
    metadata_path = path + ".meta.json"
    with open(metadata_path, "w") as f:
        json.dump(metadata, f)

    return path


def get_file(filename):
    exists = check_if_file_exists(filename)
    if exists == True:
        path = build_file_path(filename)
        with open(path, "rb") as f:
            data = f.read()
        return data
    else:
        return None


def get_file_metadata(filename):
    path = build_file_path(filename)
    metadata_path = path + ".meta.json"
    if os.path.exists(metadata_path):
        with open(metadata_path, "r") as f:
            metadata = json.load(f)
        return metadata
    else:
        return None


def delete_file(filename):
    exists = check_if_file_exists(filename)
    if exists == True:
        path = build_file_path(filename)
        os.remove(path)
        # also delete metadata
        metadata_path = path + ".meta.json"
        if os.path.exists(metadata_path):
            os.remove(metadata_path)
        return True
    else:
        return False


def list_files():
    create_folder_if_not_exists()
    all_files = os.listdir(UPLOAD_DIR)
    # filter out metadata files
    actual_files = []
    for f in all_files:
        if f.endswith(".meta.json"):
            pass
        else:
            actual_files.append(f)
    return actual_files


def get_total_upload_size():
    files = list_files()
    total = 0
    for f in files:
        data = get_file(f)
        if data is not None:
            size = get_file_size_in_kb(data)
            total = total + size
    return total


def copy_file(filename, new_filename):
    src = build_file_path(filename)
    dst = build_file_path(new_filename)
    shutil.copy(src, dst)
    return dst


def rename_file(filename, new_filename):
    src = build_file_path(filename)
    dst = build_file_path(new_filename)
    os.rename(src, dst)
    return dst


def clear_all_uploads():
    files = list_files()
    for f in files:
        delete_file(f)
    return True
