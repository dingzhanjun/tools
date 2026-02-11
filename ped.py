import pandas as pd
from openpyxl import load_workbook
from urllib.parse import urlparse

def parse_excel_links(input_file, output_file, link_column):
    """
    Parse hyperlinks from an Excel column and extract URL and display text.
    
    Args:
        input_file (str): Path to input Excel file
        output_file (str): Path to output Excel file
        link_column (str): Column letter containing hyperlinks (e.g., 'A')
    """
    
    # Load the workbook using openpyxl to access hyperlinks
    wb = load_workbook(input_file)
    ws = wb.active
    
    # Get the column index from the letter (A=1, B=2, etc.)
    col_idx = ord(link_column.upper()) - ord('A') + 1
    
    # Prepare lists to store extracted data
    urls = []
    display_texts = []
    
    # Iterate through each cell in the column
    for row in range(2, ws.max_row + 1):
        cell = ws.cell(row=row, column=col_idx)
        
        # Check if cell has a hyperlink
        if cell.hyperlink:
            urls.append(cell.hyperlink.target)
            display_texts.append(cell.hyperlink.display)
        else:
            # If no hyperlink, check if it's a text URL
            if cell.value and isinstance(cell.value, str) and cell.value.startswith(('http://', 'https://')):
                urls.append(cell.value)
                display_texts.append(cell.value)
            elif cell.value is not None:
                urls.append('')
                display_texts.append('')
    
    # Now load with pandas to add new columns
    df = pd.read_excel(input_file)
    #for index, row in df.iterrows():
     #   row['url'] = urls[index]
      #  row['url_text'] = display_texts[index]

    # Add new columns
    df['URL'] = urls
    df['Display_Text'] = display_texts
    
    # Save to new Excel file
    df.to_excel(output_file, index=False)
    
    print(f"Processed {len(urls)} rows. Output saved to {output_file}")

if __name__ == "__main__":
    # Example usage
    input_file = "./publications.xlsx"       # Change to your input file
    output_file = "./parsed-publication.xlsx"     # Change to your desired output file
    link_column = "B"               # Change to the column with links (e.g., "A", "B", etc.)
    
    parse_excel_links(input_file, output_file, link_column)