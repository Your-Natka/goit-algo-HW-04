from task_1_sort_files.sort_files import copy_and_sort_files
import sys
import os

if __name__ == "__main__":
    # Параметри з командного рядка
    source = sys.argv[1] if len(sys.argv) > 1 else "."
    destination = sys.argv[2] if len(sys.argv) > 2 else "dist"

    # Перевіряємо, чи існує джерельна папка
    if not os.path.exists(source):
        print(f"⚠️ Джерельна папка '{source}' не знайдена")
        sys.exit(1)

    copy_and_sort_files(source, destination)