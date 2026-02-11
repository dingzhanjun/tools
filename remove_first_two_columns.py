import csv
import sys

def remove_first_two_columns(input_file, output_file=None):
    """
    Remove the first 2 columns from a CSV file.
    If output_file is None, overwrites the input file.
    """
    if output_file is None:
        output_file = input_file
    
    rows = []
    new_header = None
    
    # Read the CSV file
    with open(input_file, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        
        # Keep columns from index 2 onwards
        new_header = header[2:]
        
        for row in reader:
            rows.append(row[2:])
    
    # Write the filtered data
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(new_header)
        writer.writerows(rows)
    
    print(f"Removed first 2 columns: {header[0]}, {header[1]}")
    print(f"Kept columns: {', '.join(new_header)}")
    print(f"Total rows: {len(rows)}")
    print(f"Output written to: {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python remove_first_two_columns.py <input_file> [output_file]")
        print("Example: python remove_first_two_columns.py product_document.csv")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        remove_first_two_columns(input_file, output_file)
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
