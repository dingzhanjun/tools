#!/usr/bin/env python3
"""
Script to replace spaces and commas in folder and file names with hyphens.
Recursively processes all subdirectories and files in the specified folder.
"""

import os
import sys
from pathlib import Path


def rename_items(root_path):
    """
    Recursively rename all folders and files by replacing spaces and commas with hyphens.
    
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
        
        # Rename files first
        for filename in filenames:
            old_path = current_dir / filename
            new_filename = filename.replace(' ', '-').replace(',', '-')
            
            if new_filename != filename:
                new_path = current_dir / new_filename
                try:
                    old_path.rename(new_path)
                    print(f"Renamed file: {old_path.name} → {new_filename}")
                    renamed_count += 1
                except Exception as e:
                    print(f"Error renaming file '{old_path}': {e}")
        
        # Rename directories
        for dirname in dirnames:
            old_path = current_dir / dirname
            new_dirname = dirname.replace(' ', '-').replace(',', '-')
            
            if new_dirname != dirname:
                new_path = current_dir / new_dirname
                try:
                    old_path.rename(new_path)
                    print(f"Renamed folder: {old_path.name} → {new_dirname}")
                    renamed_count += 1
                except Exception as e:
                    print(f"Error renaming folder '{old_path}': {e}")
    
    print(f"\nTotal items renamed: {renamed_count}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_path = sys.argv[1]
    else:
        # If no argument provided, use current directory
        target_path = "/Users/johnding/Desktop/cellbio"
    
    print(f"Starting batch rename operation in: {Path(target_path).resolve()}")
    print("Replacing spaces and commas with hyphens in folder and file names...\n")
    
    rename_items(target_path)
