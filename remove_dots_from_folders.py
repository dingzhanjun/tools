#!/usr/bin/env python3
"""
Script to remove all dots (.) from folder names.
Recursively processes all subdirectories.
"""

import os
import sys
from pathlib import Path


def remove_dots_from_folders(root_path):
    """
    Recursively scan folder and remove all dots from folder names.
    
    Args:
        root_path (str): The root directory to start processing from
    """
    root_path = Path(root_path).resolve()
    
    if not root_path.exists():
        print(f"Error: Path '{root_path}' does not exist.")
        return
    
    if not root_path.is_dir():
        print(f"Error: Path '{root_path}' is not a directory.")
        return
    
    renamed_count = 0
    
    # Walk through directory tree from bottom to top (to handle nested renames correctly)
    for dirpath, dirnames, filenames in os.walk(root_path, topdown=False):
        current_dir = Path(dirpath)
        
        # Process each subdirectory
        for dirname in dirnames:
            old_path = current_dir / dirname
            
            # Remove all dots from the folder name
            new_dirname = dirname.replace('.', '')
            
            if new_dirname != dirname and new_dirname:  # Check name changed and not empty
                new_path = current_dir / new_dirname
                
                try:
                    old_path.rename(new_path)
                    print(f"Renamed folder: {dirname} → {new_dirname}")
                    renamed_count += 1
                except Exception as e:
                    print(f"Error renaming folder '{old_path}': {e}")
            elif not new_dirname:
                print(f"Skipped folder '{dirname}' (would result in empty name)")
    
    print(f"\nTotal folders renamed: {renamed_count}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_path = sys.argv[1]
    else:
        # If no argument provided, use current directory
        target_path = "/Users/johnding/Downloads/doc2026"
    
    print(f"Starting folder rename operation in: {Path(target_path).resolve()}")
    print("Removing dots from folder names...\n")
    
    remove_dots_from_folders(target_path)
