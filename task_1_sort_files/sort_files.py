import os
import shutil

# Список папок, які ігноруємо
IGNORE_DIRS = {".venv", ".git", "__pycache__", "dist"}

def copy_and_sort_files(src_dir, dest_dir="dist"):
    """
    Копіює файли з src_dir до dest_dir, сортує по розширеннях.
    Ігнорує саму папку dest_dir, щоб уникнути рекурсивного копіювання.
    """
    try:
        src_dir = os.path.abspath(src_dir)
        dest_dir = os.path.abspath(dest_dir)
        os.makedirs(dest_dir, exist_ok=True)

        for item in os.listdir(src_dir):
            item_path = os.path.join(src_dir, item)

            # Пропускаємо папку призначення
            if os.path.abspath(item_path) == dest_dir:
                continue

            if os.path.isdir(item_path):
                copy_and_sort_files(item_path, dest_dir)
            else:
                ext = os.path.splitext(item)[1][1:] or "no_extension"
                ext_folder = os.path.join(dest_dir, ext)
                os.makedirs(ext_folder, exist_ok=True)
                shutil.copy(item_path, os.path.join(ext_folder, item))

        print(f"✅ Файли з '{src_dir}' скопійовано в '{dest_dir}'")
    except Exception as e:
        print(f"⚠️ Помилка: {e}")
