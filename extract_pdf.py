import urllib.request
import json
import sys
import subprocess

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import pypdf
except ImportError:
    print("Installing pypdf...")
    install("pypdf")
    import pypdf

import os

if len(sys.argv) < 2:
    print("Usage: python extract_pdf.py <path_to_pdf>")
    sys.exit(1)

pdf_path = sys.argv[1]
if not os.path.isfile(pdf_path):
    print(f"Error: File '{pdf_path}' not found.")
    sys.exit(1)

reader = pypdf.PdfReader(pdf_path)
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

output_path = os.path.splitext(pdf_path)[0] + "_extracted_text.txt"

with open(output_path, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Extraction complete. Text saved to {output_path}")
