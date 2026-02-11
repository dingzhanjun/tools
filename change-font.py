import os
from docx import Document
from docx.shared import Pt
from docx.oxml.shared import qn

def modify_text_in_doc(file_path, search_text, new_font_name, new_font_size):
    """
    Modify font for specific text in a Word document and save changes
    
    Args:
        file_path (str): Path to the Word document
        search_text (str): Text to find and modify
        new_font_name (str): New font name to apply
        new_font_size (int): New font size in points
    """
    try:
        doc = Document(file_path)
        font_size = Pt(new_font_size)
        search_lower = search_text.lower()
        modified = False

        def process_runs(runs):
            nonlocal modified
            for run in runs:
                if search_lower in run.text.lower():
                    run.font.name = new_font_name
                    run.font.size = font_size
                    r = run._element
                    rPr = r.get_or_add_rPr()
                    rFonts = rPr.get_or_add_rFonts()
                    rFonts.set(qn("w:ascii"), new_font_name)
                    rFonts.set(qn("w:hAnsi"), new_font_name)
                    modified = True

        # Process regular paragraphs
        for paragraph in doc.paragraphs:
            process_runs(paragraph.runs)

        # Process tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        process_runs(paragraph.runs)

        # Process headers and footers
        for section in doc.sections:
            for paragraph in section.header.paragraphs:
                process_runs(paragraph.runs)
            for table in section.header.tables:
                for row in table.rows:
                    for cell in row.cells:
                        for paragraph in cell.paragraphs:
                            process_runs(paragraph.runs)
            
            for paragraph in section.footer.paragraphs:
                process_runs(paragraph.runs)
            for table in section.footer.tables:
                for row in table.rows:
                    for cell in row.cells:
                        for paragraph in cell.paragraphs:
                            process_runs(paragraph.runs)

        if modified:
            # Create a temporary file path
            temp_path = file_path + '.temp'
            
            # Save to temporary file first
            doc.save(temp_path)
            
            # Remove original file
            os.remove(file_path)
            
            # Rename temp file to original name
            os.rename(temp_path, file_path)
            
            print(f"Successfully modified: {file_path}")
            return True
        else:
            print(f"No matches found in: {file_path}")
            return False

    except Exception as e:
        print(f"Error processing {file_path}: {str(e)}")
        return False

def process_folder(root_folder, search_text, new_font_name, new_font_size):
    """
    Recursively process all Word files in a folder and its subfolders
    
    Args:
        root_folder (str): Root folder to scan
        search_text (str): Text to find and modify
        new_font_name (str): New font name to apply
        new_font_size (int): New font size in points
    """
    total_files = 0
    modified_files = 0

    for root, dirs, files in os.walk(root_folder):
        for file in files:
            if file.lower().endswith('.docx'):
                file_path = os.path.join(root, file)
                total_files += 1
                if modify_text_in_doc(file_path, search_text, new_font_name, new_font_size):
                    modified_files += 1

    print("\nProcessing complete!")
    print(f"Total Word files scanned: {total_files}")
    print(f"Total files modified: {modified_files}")

# Configuration
FOLDER_PATH = "/Users/johnding/Downloads/gao"  # Replace with your folder path
TEXT_TO_FIND = "H1168"                      # Text to search for (case insensitive)
NEW_FONT = "Arial"                        # New font name
NEW_SIZE = 11                             # New font size

# Run the processor
process_folder(FOLDER_PATH, TEXT_TO_FIND, NEW_FONT, NEW_SIZE)