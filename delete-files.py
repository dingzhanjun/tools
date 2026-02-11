
import os

# ===== CONFIG =====
TARGET_FOLDER = "/Users/johnding/Downloads/doc2026-copy"   # Change this
DRY_RUN = False  # True = only show files, False = actually delete
# ==================

# File extensions to delete
DELETE_EXTENSIONS = {".pdf", ".doc", ".docx"}

def scan_and_delete(folder):
    for root, dirs, files in os.walk(folder):
        for file in files:
            file_path = os.path.join(root, file)
            _, ext = os.path.splitext(file)

            if ext.lower() in DELETE_EXTENSIONS:
                if DRY_RUN:
                    print(f"[DRY RUN] Would delete: {file_path}")
                else:
                    try:
                        os.remove(file_path)
                        print(f"Deleted: {file_path}")
                    except Exception as e:
                        print(f"Error deleting {file_path}: {e}")

if __name__ == "__main__":
    scan_and_delete(TARGET_FOLDER)
