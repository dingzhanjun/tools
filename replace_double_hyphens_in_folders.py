import os
import csv


def replace_double_hyphens_in_folder_names(folder_path, output_csv='renamed_folders_hyphens.csv'):
    """
    Scan a folder and replace double hyphens (--) in subfolder names with single hyphens (-).
    Save the results to a CSV file.
    
    Args:
        folder_path (str): Path to the folder to scan
        output_csv (str): Path to the output CSV file (default: 'renamed_folders_hyphens.csv')
    """
    renamed_folders = []
    
    # Walk through all directories and subdirectories (bottom-up to avoid path issues)
    for root, dirs, files in os.walk(folder_path, topdown=False):
        for dir_name in dirs:
            # Check if folder name contains double hyphens
            if '--' in dir_name:
                old_path = os.path.join(root, dir_name)
                # Replace all occurrences of double hyphens with single hyphen
                new_name = dir_name
                while '--' in new_name:
                    new_name = new_name.replace('--', '-')
                new_path = os.path.join(root, new_name)
                
                try:
                    # Rename the folder
                    os.rename(old_path, new_path)
                    renamed_folders.append({
                        'old_name': dir_name,
                        'new_name': new_name,
                        'parent_directory': root,
                        'old_path': old_path,
                        'new_path': new_path,
                        'status': 'Success'
                    })
                    print(f"Renamed: {dir_name} -> {new_name}")
                except Exception as e:
                    renamed_folders.append({
                        'old_name': dir_name,
                        'new_name': new_name,
                        'parent_directory': root,
                        'old_path': old_path,
                        'new_path': new_path,
                        'status': f'Failed: {str(e)}'
                    })
                    print(f"Failed to rename {dir_name}: {str(e)}")
    
    # Write to CSV file
    if renamed_folders:
        with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['old_name', 'new_name', 'parent_directory', 'old_path', 'new_path', 'status']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            writer.writerows(renamed_folders)
        
        success_count = sum(1 for f in renamed_folders if f['status'] == 'Success')
        print(f"\nProcessed {len(renamed_folders)} folders.")
        print(f"Successfully renamed: {success_count}")
        print(f"Failed: {len(renamed_folders) - success_count}")
        print(f"Results saved to: {output_csv}")
        
        # Print detailed results
        print("\n" + "="*80)
        print("DETAILED RESULTS:")
        print("="*80)
        for idx, folder_info in enumerate(renamed_folders, 1):
            print(f"\n{idx}. {folder_info['old_name']} -> {folder_info['new_name']}")
            print(f"   Parent Directory: {folder_info['parent_directory']}")
            print(f"   Status: {folder_info['status']}")
    else:
        print("No folders with double hyphens in their names found.")


if __name__ == "__main__":
    # Specify the folder to scan
    folder_to_scan = input("Enter the folder path to scan: ").strip()
    
    if not os.path.isdir(folder_to_scan):
        print(f"Error: '{folder_to_scan}' is not a valid directory.")
    else:
        output_file = input("Enter the output CSV file name (default: renamed_folders_hyphens.csv): ").strip()
        if not output_file:
            output_file = 'renamed_folders_hyphens.csv'
        
        replace_double_hyphens_in_folder_names(folder_to_scan, output_file)
