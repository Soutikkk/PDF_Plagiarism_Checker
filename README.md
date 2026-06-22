# PDF Plagiarism Checker

A beginner-friendly Command Line Interface (CLI) Python application that extracts text from a PDF file and compares it against a collection of local reference documents to detect potential plagiarism.

This tool calculates plagiarism percentage using normalized word-sequence similarity, giving you a quick analysis of matching text patterns.

## Features

- **PDF Text Extraction**: Uses `PyPDF2` to read and parse text page-by-page.
- **Local Document Corpus**: Compares your PDF against any number of text (`.txt`) files stored in a directory.
- **Sequence Matching**: Uses Python's built-in `difflib.SequenceMatcher` to calculate precise, word-based similarity scores.
- **Color-Coded Console Reports**: Generates a clean, detailed CLI report sorting matches from highest to lowest with risk indicators:
  - **High Risk** (>= 50% similarity)
  - **Moderate Caution** (20% - 50% similarity)
  - **Low / Safe** (< 20% similarity)
- **Robust Error Handling**: Gracefully handles missing files, empty directories, corrupted PDFs, and keyboard interruptions.

---

## Project Structure

```
PDF Plagiarism Checker/
│
├── plagiarism_checker.py        # Main Python script with checker logic
├── requirements.txt             # Project dependencies (PyPDF2)
├── README.md                    # Project documentation
│
├── reference_docs/              # Reference text corpus (place comparison files here)
│   ├── sample_report.txt
│   ├── sample_history.txt
│   └── sample_nature.txt
│
└── test_files/                  # Test PDFs
    └── test_plagiarism.pdf
```

---

## Installation & Setup

### Prerequisites
- Python 3.x installed. Verify your installation:
  ```bash
  python --version
  ```

### Step 1: Install Dependencies
Install the required dependencies using pip:
```bash
pip install -r requirements.txt
```

### Step 2: Prepare Reference Documents
Place any plain text documents (`.txt`) you want to compare against in the `reference_docs` folder.

---

## Usage

Run the script from your terminal:
```bash
python plagiarism_checker.py
```

### Prompt Instructions:
1. **Reference directory**: Press `Enter` to use the default `reference_docs` directory, or type a custom path.
2. **PDF file path**: Enter the path to the PDF file you want to check (e.g., `test_files/test_plagiarism.pdf`).

### Example Report Output

```text
============================================================
                    PLAGIARISM CHECK REPORT
============================================================
Analyzed File:  test_plagiarism.pdf
Reference Docs: 3 file(s) compared
------------------------------------------------------------
Reference Document                  | Similarity %   
------------------------------------------------------------
sample_report.txt                   |      78.41%
sample_nature.txt                   |       8.00%
sample_history.txt                  |       5.65%
------------------------------------------------------------
OVERALL PLAGIARISM SCORE: 78.41% (HIGH RISK)
============================================================
```

---

## How it Works (Under the Hood)

The script is cleanly organized into four simple, beginner-friendly functions:

1. **`extract_pdf_text(pdf_path)`**: Uses `PyPDF2.PdfReader` to extract and merge text from all pages of the target PDF.
2. **`load_reference_documents(dir_path)`**: Scans the reference directory and reads all `.txt` documents into memory.
3. **`calculate_similarity(text1, text2)`**: Normalizes both texts by converting to lowercase and splitting them into word lists. It then runs `difflib.SequenceMatcher` to find matching sub-sequences.
4. **`generate_report(pdf_filename, results, overall_score)`**: Displays individual matching percentages and prints the colorized overall plagiarism score (which is the maximum match found across the corpus).
