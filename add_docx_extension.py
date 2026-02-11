#!/usr/bin/env python3
"""
Script to scan folders and add .docx extension to files that don't have an extension.
Recursively processes all subdirectories.
"""

import os
import sys
from pathlib import Path


def add_docx_extension(root_path):
    """
    Recursively scan folders and add .docx extension to files without extensions.
    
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
    
    # Walk through directory tree
    for dirpath, dirnames, filenames in os.walk(root_path):
        current_dir = Path(dirpath)
        
        # Process each file
        for filename in filenames:
            old_path = current_dir / filename
            
            # Check if file has an extension
            # A file has an extension if it has a suffix and doesn't start with a dot
            if not old_path.suffix and not filename.startswith('.'):
                new_filename = filename + ".docx"
                new_path = current_dir / new_filename
                
                try:
                    old_path.rename(new_path)
                    print(f"Renamed file: {filename} → {new_filename}")
                    renamed_count += 1
                except Exception as e:
                    print(f"Error renaming file '{old_path}': {e}")
    
    print(f"\nTotal files renamed: {renamed_count}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_path = sys.argv[1]
    else:
        # If no argument provided, use current directory
        target_path = "/Users/johnding/Desktop/cellbio"
    
    print(f"Starting extension addition in: {Path(target_path).resolve()}")
    print("Adding .docx extension to files without extensions...\n")
    
    add_docx_extension(target_path)
