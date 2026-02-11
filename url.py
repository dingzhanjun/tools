import pandas as pd
import math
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
    
    # Get the column index from the letter (A=1, B=2, etc.)
    col_idx = ord(link_column.upper()) - ord('A') + 1
    
    # Prepare lists to store extracted data
    urls = []
    display_texts = []
    
    # Now load with pandas to add new columns
    df = pd.read_excel(input_file)
    df_publications = pd.read_excel('./parsed-publication.xlsx')
    df1 = df.copy()

    for idx, row in df.iterrows():
        new_row = row.copy()
        cat_no = row['cat_no'].strip()
        pdt_id = 0

        if not pd.isna(row['pdt_url']):
            pdt_id = int(row['pdt_id'])
        selected_pubs = df_publications.loc[df_publications['cat_no'].str.strip() == cat_no, ['url', 'url_text']]
        pub_idx1 = 1

        if pdt_id > 0:
            df1.loc[idx, f"Product URL"] = f'=HYPERLINK("{row["pdt_url"]}", "{row["pdt_url"]}")'
            for pub_idx, pub_row in selected_pubs.iterrows():
                print(pub_idx1, '---->')
                url = pub_row['url']
                url_text = pub_row['url_text']
                if url and url_text:
                    # row[f"url_{pub_idx1}"] = f'=HYPERLINK("{url}", "{url_text}")'
                    df1.loc[idx, f"publication {pub_idx1}"] = f'=HYPERLINK("{url}", "{url_text}")'
                pub_idx1 = pub_idx1 + 1

        # df.loc[df['total_spent'] > 1000, ['customer_type', 'discount']]

    # Save to new Excel file

    df1.to_excel(output_file, index=False)
    print(f"Processed {idx} rows. Output saved to {output_file}")

if __name__ == "__main__":
    # Example usage
    input_file = "./pdt_with_url.xlsx" # Change to your input file
    output_file = "./pdt_with_publication.xlsx"     # Change to your desired output file
    link_column = "B"                # Change to the column with links (e.g., "A", "B", etc.)
    
    parse_excel_links(input_file, output_file, link_column)