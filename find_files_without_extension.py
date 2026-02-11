import os
import csv
from pathlib import Path


def find_and_rename_files_without_extension(folder_path, output_csv='renamed_files.csv'):
    """
    Scan a folder, find all files without an extension, and append '.docx' to them.
    Save the results to a CSV file.
    
    Args:
        folder_path (str): Path to the folder to scan
        output_csv (str): Path to the output CSV file (default: 'renamed_files.csv')
    """
    renamed_files = []
    
    # Walk through all directories and subdirectories
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            # Check if file has no extension (no dot in filename)
            if '.docx' not in file:
                old_path = os.path.join(root, file)
                new_name = file + '.docx'
                new_path = os.path.join(root, new_name)
                
                try:
                    # Rename the file
                    os.rename(old_path, new_path)
                    renamed_files.append({
                        'old_name': file,
                        'new_name': new_name,
                        'directory': root,
                        'old_path': old_path,
                        'new_path': new_path,
                        'status': 'Success'
                    })
                    print(f"Renamed: {file} -> {new_name}")
                except Exception as e:
                    renamed_files.append({
                        'old_name': file,
                        'new_name': new_name,
                        'directory': root,
                        'old_path': old_path,
                        'new_path': new_path,
                        'status': f'Failed: {str(e)}'
                    })
                    print(f"Failed to rename {file}: {str(e)}")
    
    # Write to CSV file
    if renamed_files:
        with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['old_name', 'new_name', 'directory', 'old_path', 'new_path', 'status']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            writer.writerows(renamed_files)
        
        success_count = sum(1 for f in renamed_files if f['status'] == 'Success')
        print(f"\nProcessed {len(renamed_files)} files.")
        print(f"Successfully renamed: {success_count}")
        print(f"Failed: {len(renamed_files) - success_count}")
        print(f"Results saved to: {output_csv}")
        
        # Print detailed results
        print("\n" + "="*80)
        print("DETAILED RESULTS:")
        print("="*80)
        for idx, file_info in enumerate(renamed_files, 1):
            print(f"\n{idx}. {file_info['old_name']} -> {file_info['new_name']}")
            print(f"   Directory: {file_info['directory']}")
            print(f"   Status: {file_info['status']}")
    else:
        print("No files without extension found.")


if __name__ == "__main__":
    # Specify the folder to scan
    folder_to_scan = input("Enter the folder path to scan: ").strip()
    
    if not os.path.isdir(folder_to_scan):
        print(f"Error: '{folder_to_scan}' is not a valid directory.")
    else:
        output_file = input("Enter the output CSV file name (default: renamed_files.csv): ").strip()
        if not output_file:
            output_file = 'renamed_files.csv'
        
        find_and_rename_files_without_extension(folder_to_scan, output_file)
