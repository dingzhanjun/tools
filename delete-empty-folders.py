import os

# ===== CONFIG =====
TARGET_FOLDER = "/Users/johnding/Downloads/doc2026-copy"   # Change this
DRY_RUN = False   # True = show only, False = actually delete
# ==================

def remove_empty_folders(folder):
    # Walk bottom-up so inner folders get removed first
    for root, dirs, files in os.walk(folder, topdown=False):
        for d in dirs:
            dir_path = os.path.join(root, d)

            try:
                # Check if directory is empty
                if not os.listdir(dir_path):
                    if DRY_RUN:
                        print(f"[DRY RUN] Would remove: {dir_path}")
                    else:
                        os.rmdir(dir_path)
                        print(f"Removed: {dir_path}")
            except Exception as e:
                print(f"Error processing {dir_path}: {e}")

if __name__ == "__main__":
    remove_empty_folders(TARGET_FOLDER)
