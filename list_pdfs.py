import csv
import os
import sys

def list_pdf_files(root_path):
    """
    Find all PDF files under root_path.
    Returns a list of dicts with 'full_path' and 'file_name'.
    """
    pdfs = []

    for dirpath, _, filenames in os.walk(root_path):
        for filename in filenames:
            if filename.lower().endswith(".pdf"):
                full_path = os.path.join(dirpath, filename)
                cat_no, _ = os.path.splitext(filename)
                pdfs.append({
                    "full_path": full_path,
                    "file_name": filename,
                    "cat_no": cat_no,
                    "end": "--)",
                })

    return pdfs


def write_csv(pdfs, output_path):
    with open(output_path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=["full_path", "file_name", "cat_no", "end"],
        )
        writer.writeheader()
        writer.writerows(pdfs)


def main():
    if len(sys.argv) < 2:
        print("Usage: python list_pdfs.py <folder_path> [output_csv]")
        print("Example: python list_pdfs.py /path/to/folder pdf_list.csv")
        sys.exit(1)

    folder_path = sys.argv[1]
    output_csv = sys.argv[2] if len(sys.argv) > 2 else "pdf_list.csv"

    # folder_path = "/Users/johnding/Desktop/doc2026"

    if not os.path.exists(folder_path):
        print(f"Error: Path '{folder_path}' does not exist.")
        sys.exit(1)

    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a directory.")
        sys.exit(1)

    pdfs = list_pdf_files(folder_path)
    write_csv(pdfs, output_csv)

    print(f"Wrote CSV: {output_csv}")
    print(f"Total PDF files: {len(pdfs)}")


if __name__ == "__main__":
    main()
