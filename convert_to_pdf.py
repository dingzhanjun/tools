#!/usr/bin/env python3
"""
Script to convert all .doc and .docx files to PDF.
Uses LibreOffice for conversion and keeps original files.
Recursively processes all subdirectories.
"""

import os
import sys
import subprocess
import tempfile
from pathlib import Path


def get_libreoffice_command():
    """Get the LibreOffice command path based on the operating system."""
    macos_path = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    if os.path.exists(macos_path):
        return macos_path
    return "libreoffice"


def check_libreoffice():
    """Check if LibreOffice is installed."""
    libreoffice_cmd = get_libreoffice_command()
    try:
        subprocess.run(
            [libreoffice_cmd, "--version"],
            capture_output=True,
            check=True,
            timeout=5
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        return False


def convert_doc_to_pdf(file_path):
    """
    Convert a .doc or .docx file to PDF using LibreOffice.

    Args:
        file_path (Path): Path to the document file

    Returns:
        tuple[bool, str, str, str | None]: (success, stdout, stderr, output_pdf)
    """
    libreoffice_cmd = get_libreoffice_command()
    try:
        user_profile_dir = Path(tempfile.mkdtemp(prefix="lo_profile_"))
        user_profile_uri = user_profile_dir.as_uri()
        result = subprocess.run(
            [
                libreoffice_cmd,
                "--headless",
                f"-env:UserInstallation={user_profile_uri}",
                "--convert-to", "pdf:writer_pdf_Export",
                "--outdir", str(file_path.parent),
                str(file_path)
            ],
            capture_output=True,
            check=True,
            timeout=180
        )
        stdout = result.stdout.decode(errors="ignore") if result.stdout else ""
        stderr = result.stderr.decode(errors="ignore") if result.stderr else ""
        output_pdf = None
        if "->" in stdout:
            try:
                arrow_part = stdout.split("->", 1)[1]
                output_pdf = arrow_part.split("using filter", 1)[0].strip()
            except Exception:
                output_pdf = None
        return True, stdout, stderr, output_pdf
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired) as e:
        stdout = ""
        stderr = ""
        if isinstance(e, subprocess.CalledProcessError):
            stdout = e.stdout.decode(errors="ignore") if e.stdout else ""
            stderr = e.stderr.decode(errors="ignore") if e.stderr else ""
        print(f"Error converting '{file_path.name}': {e}")
        if stderr:
            print(f"LibreOffice stderr: {stderr.strip()}")
        if stdout:
            print(f"LibreOffice stdout: {stdout.strip()}")
        return False, stdout, stderr, None


def convert_docs_in_folder(root_path):
    """
    Recursively scan folder and convert all .doc and .docx files to PDF.
    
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
    
    # Check if LibreOffice is available
    if not check_libreoffice():
        print("Error: LibreOffice is not installed or not found in PATH.")
        print("Please install LibreOffice to use this script.")
        print("macOS: brew install libreoffice")
        print("Or open LibreOffice once after install to complete setup.")
        return
    
    processed_count = 0
    converted_count = 0
    failed_count = 0
    
    # Walk through directory tree
    for dirpath, dirnames, filenames in os.walk(root_path):
        current_dir = Path(dirpath)
        
        # Process each file
        for filename in filenames:
            file_path = current_dir / filename
            file_suffix = file_path.suffix.lower()
            
            # Check if file is .doc or .docx
            if file_suffix in ['.doc', '.docx']:
                processed_count += 1
                pdf_name = file_path.stem + ".pdf"
                pdf_path = current_dir / pdf_name
                
                # Delete existing PDF if it exists
                if pdf_path.exists():
                    try:
                        pdf_path.unlink()
                        print(f"Deleted existing PDF: {pdf_name}")
                    except Exception as e:
                        print(f"Error deleting existing PDF '{pdf_path}': {e}")
                
                print(f"File: {file_path}")
                print(f"Processed so far: {processed_count}")
                print(f"Converting: {filename}...", end=" ", flush=True)
                
                success, stdout, stderr, output_pdf = convert_doc_to_pdf(file_path)
                if success:
                    resolved_pdf = Path(output_pdf) if output_pdf else pdf_path
                    if resolved_pdf.exists():
                        print("✓ Done")
                        converted_count += 1
                    else:
                        print("✗ Failed (no PDF produced)")
                        print(f"Expected PDF: {pdf_path}")
                        if output_pdf:
                            print(f"LibreOffice reported output: {output_pdf}")
                        if stderr:
                            print(f"LibreOffice stderr: {stderr.strip()}")
                        if stdout:
                            print(f"LibreOffice stdout: {stdout.strip()}")
                        failed_count += 1
                else:
                    print("✗ Failed")
                    failed_count += 1
    
    print(f"\nConversion complete!")
    print(f"Files processed: {processed_count}")
    print(f"Files converted: {converted_count}")
    if failed_count > 0:
        print(f"Files failed: {failed_count}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_path = sys.argv[1]
    else:
        # If no argument provided, use current directory
        target_path = "/Users/johnding/Downloads/doc2026"
    
    print(f"Starting document conversion in: {Path(target_path).resolve()}")
    print("Converting .doc and .docx files to PDF...\n")
    
    convert_docs_in_folder(target_path)
