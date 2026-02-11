import os
import sys

def replace_double_dash_in_folders(root_path):
    """
    Scan a folder and replace '--' with '-' in all subfolder names.
    Processes folders from deepest to shallowest to avoid path issues.
    """
    if not os.path.exists(root_path):
        print(f"Error: Path '{root_path}' does not exist.")
        return
    
    if not os.path.isdir(root_path):
        print(f"Error: '{root_path}' is not a directory.")
        return
    
    # Collect all directories with their depth
    dirs_with_depth = []
    for dirpath, dirnames, _ in os.walk(root_path):
        for dirname in dirnames:
            full_path = os.path.join(dirpath, dirname)
            depth = full_path.count(os.sep)
            dirs_with_depth.append((depth, full_path, dirname))
    
    # Sort by depth (deepest first) to avoid renaming parent before children
    dirs_with_depth.sort(reverse=True)
    
    renamed_count = 0
    
    for depth, full_path, dirname in dirs_with_depth:
        if '--' in dirname:
            new_dirname = dirname.replace('--', '-')
            parent_dir = os.path.dirname(full_path)
            new_full_path = os.path.join(parent_dir, new_dirname)
            
            try:
                os.rename(full_path, new_full_path)
                print(f"Renamed: '{dirname}' -> '{new_dirname}'")
                renamed_count += 1
            except Exception as e:
                print(f"Error renaming '{full_path}': {e}")
    
    print(f"\nTotal folders renamed: {renamed_count}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python replace_double_dash.py <folder_path>")
        print("Example: python replace_double_dash.py /path/to/folder")
        sys.exit(1)
    
    folder_path = sys.argv[1]
    replace_double_dash_in_folders('/Users/johnding/Desktop/doc2026')
