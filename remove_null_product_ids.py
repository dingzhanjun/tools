import csv
import sys

def remove_null_product_ids(input_file, output_file=None):
    """
    Remove all lines from the CSV where product_id is NOT NULL.
    If output_file is None, overwrites the input file.
    """
    if output_file is None:
        output_file = input_file
    
    rows_to_keep = []
    header = None
    removed_count = 0
    
    # Read the CSV file
    with open(input_file, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        header = reader.fieldnames
        
        for row in reader:
            # Keep rows where product_id IS NULL (case-insensitive check)
            if not row['product_id'] or row['product_id'].upper() == 'NULL':
                rows_to_keep.append(row)
            else:
                removed_count += 1
    
    # Write the filtered data
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows_to_keep)
    
    print(f"Removed {removed_count} rows with non-NULL product_id")
    print(f"Kept {len(rows_to_keep)} rows (NULL product_id)")
    print(f"Output written to: {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Default to product_document.csv
        input_file = "product_document.csv"
    else:
        input_file = sys.argv[1]
    
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        remove_null_product_ids(input_file, output_file)
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
