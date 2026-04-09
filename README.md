# PDF-extractor

A simple, dependency-aware python script to extract text from PDF files.

## Features
- Extracts all text from a given PDF document.
- Automatically attempts to install the required `pypdf` library if it is not currently present on your system.
- Outputs the text to a new file in the same directory, appending `_extracted_text.txt` to the original filename.

## Usage

Run the script from the command line, providing the path to the PDF file you want to extract text from:

```bash
python extract_pdf.py <path_to_pdf>
```

### Example
```bash
python extract_pdf.py sample.pdf
```
*Output*: The script will create a file named `sample_extracted_text.txt` containing the text from `sample.pdf`.

## Requirements
- Python 3.x
- `pypdf` (The script will attempt to install this automatically via `pip` if it's not found).
