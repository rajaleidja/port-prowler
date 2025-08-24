import os

def get_unique_filename(base_name):
    base, ext = os.path.splitext(base_name)
    counter = 1
    filename = base_name

    while os.path.exists(filename):
        filename = f"{base}{counter}{ext}"
        counter += 1
    return filename