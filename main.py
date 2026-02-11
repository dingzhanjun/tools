import os
from docx import Document

def find_word_files(directory):
    """Find all .docx files in directory and subdirectories"""
    word_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.docx'):
                word_files.append(os.path.join(root, file))
    return word_files

def replace_text_in_word(file_path, old_text, new_text):
    """Replace text in a Word document and save changes"""
    try:
        doc = Document(file_path)
        changes_made = False
        
        # Replace in paragraphs
        for paragraph in doc.paragraphs:
            if old_text in paragraph.text:
                paragraph.text = paragraph.text.replace(old_text, new_text)
                changes_made = True
        
        # Replace in tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if old_text in cell.text:
                        cell.text = cell.text.replace(old_text, new_text)
                        changes_made = True
        
        if changes_made:
            doc.save(file_path)
            print(f"Updated: {file_path}")
            return True
        else:
            print(f"No changes needed: {file_path}")
            return False
    except Exception as e:
        print(f"Error processing {file_path}: {str(e)}")
        return False

def main():
    directory = '/Users/johnding/Downloads/gao'  # Change this to your target directory
    old_text = 'M1168'
    new_text = 'H1168'
    
    if not os.path.isdir(directory):
        print("Invalid directory path.")
        return
    
    word_files = find_word_files(directory)
    
    if not word_files:
        print("No Word files found in the specified directory.")
        return
    
    print(f"Found {len(word_files)} Word files. Processing...")
    
    updated_count = 0
    for file_path in word_files:
        if replace_text_in_word(file_path, old_text, new_text):
            updated_count += 1
    
    print(f"\nProcessing complete. Updated {updated_count} out of {len(word_files)} files.")

if __name__ == "__main__":
    main()