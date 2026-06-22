#!/usr/bin/env python3
"""
PDF Plagiarism Checker

A beginner-friendly Python application that compares the text from a user-specified
PDF file against a collection of local text documents to detect potential plagiarism.
"""

import os
import sys
import difflib
import PyPDF2

def extract_pdf_text(pdf_path: str) -> str:
    """
    Extracts text from all pages of the specified PDF file.
    
    Args:
        pdf_path (str): The absolute or relative path to the PDF file.
        
    Returns:
        str: The extracted text from the PDF.
        
    Raises:
        FileNotFoundError: If the PDF file does not exist.
        PyPDF2.errors.PdfReadError: If the file is not a valid PDF or is corrupted.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"The file '{pdf_path}' could not be found.")
        
    extracted_text = []
    
    # Open the PDF file in binary read mode
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        
        # Iterate through each page and extract text
        for page_num in range(len(reader.pages)):
            page = reader.pages[page_num]
            text = page.extract_text()
            if text:
                extracted_text.append(text)
                
    # Combine all pages' text into a single string
    full_text = "\n".join(extracted_text)
    
    if not full_text.strip():
        raise ValueError("The PDF file exists but contains no extractable text.")
        
    return full_text

def load_reference_documents(dir_path: str) -> dict[str, str]:
    """
    Loads all text documents (.txt) from the specified reference directory.
    
    Args:
        dir_path (str): Path to the directory containing reference text files.
        
    Returns:
        dict[str, str]: A dictionary mapping filenames to their text content.
        
    Raises:
        FileNotFoundError: If the directory does not exist.
    """
    if not os.path.exists(dir_path):
        raise FileNotFoundError(f"Reference directory '{dir_path}' does not exist.")
        
    reference_docs = {}
    
    # Iterate through all files in the directory
    for filename in os.listdir(dir_path):
        # We only check text files for reference
        if filename.lower().endswith('.txt'):
            file_path = os.path.join(dir_path, filename)
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                    reference_docs[filename] = file.read()
            except Exception as e:
                print(f"Warning: Could not read reference file '{filename}': {e}", file=sys.stderr)
                
    return reference_docs

def calculate_similarity(text1: str, text2: str) -> float:
    """
    Calculates the similarity percentage between two texts using SequenceMatcher.
    Normalizes the text first (lowercased, spaces cleaned) for accurate comparison.
    
    Args:
        text1 (str): First string.
        text2 (str): Second string.
        
    Returns:
        float: Similarity percentage (0.0 to 100.0).
    """
    # Normalize texts: convert to lowercase and split by whitespace to ignore formatting differences
    words1 = text1.lower().split()
    words2 = text2.lower().split()
    
    # Use difflib SequenceMatcher on the normalized word lists
    matcher = difflib.SequenceMatcher(None, words1, words2)
    similarity_ratio = matcher.ratio()
    
    # Convert ratio (0 to 1) to percentage (0 to 100)
    return round(similarity_ratio * 100, 2)

def generate_report(pdf_filename: str, results: dict[str, float], overall_score: float) -> None:
    """
    Generates and prints a clean, detailed similarity report in the console.
    
    Args:
        pdf_filename (str): Name of the analyzed PDF file.
        results (dict[str, float]): A dictionary mapping reference filenames to similarity scores.
        overall_score (float): The overall calculated plagiarism score.
    """
    border = "=" * 60
    thin_line = "-" * 60
    
    print("\n" + border)
    print("                    PLAGIARISM CHECK REPORT")
    print(border)
    print(f"Analyzed File:  {pdf_filename}")
    print(f"Reference Docs: {len(results)} file(s) compared")
    print(thin_line)
    
    # Print results for individual documents sorted by highest similarity
    sorted_results = sorted(results.items(), key=lambda item: item[1], reverse=True)
    
    print(f"{'Reference Document':<35} | {'Similarity %':<15}")
    print(thin_line)
    
    if not sorted_results:
        print("No valid reference text documents were found for comparison.")
    else:
        for doc_name, score in sorted_results:
            print(f"{doc_name:<35} | {score:>10.2f}%")
            
    print(thin_line)
    
    # Color-coded overall score indicators in terminal (using ANSI colors if supported)
    # Red for high risk, yellow for caution, green for safe
    color_start = ""
    color_end = ""
    risk_level = "LOW"
    
    if overall_score >= 50.0:
        color_start = "\033[91m"  # Red
        color_end = "\033[0m"
        risk_level = "HIGH RISK"
    elif overall_score >= 20.0:
        color_start = "\033[93m"  # Yellow
        color_end = "\033[0m"
        risk_level = "MODERATE CAUTION"
    else:
        color_start = "\033[92m"  # Green
        color_end = "\033[0m"
        risk_level = "LOW / SAFE"
        
    print(f"OVERALL PLAGIARISM SCORE: {color_start}{overall_score:.2f}% ({risk_level}){color_end}")
    print(border + "\n")

def main():
    print("==================================================")
    print("           Welcome to PDF Plagiarism Checker      ")
    print("==================================================")
    
    # 1. Locate reference documents directory
    default_ref_dir = "reference_docs"
    ref_dir = input(f"Enter path to reference documents directory (press Enter for '{default_ref_dir}'): ").strip()
    if not ref_dir:
        ref_dir = default_ref_dir
        
    # Load reference files
    try:
        reference_docs = load_reference_documents(ref_dir)
        if not reference_docs:
            print(f"Error: No text documents (.txt) found in reference directory '{ref_dir}'.")
            print("Please add reference text files and try again.")
            return
        print(f"Successfully loaded {len(reference_docs)} reference document(s) from '{ref_dir}'.")
    except Exception as e:
        print(f"Error loading reference documents: {e}")
        return
        
    # 2. Get the PDF file path
    pdf_path = input("Enter the path to the PDF file to check: ").strip()
    if not pdf_path:
        print("Error: PDF path cannot be empty.")
        return
        
    # Remove surrounding quotes that can occur if user drags-and-drops the file
    pdf_path = pdf_path.strip('\'"')
    
    # 3. Extract text from PDF
    print(f"\nExtracting text from '{pdf_path}'...")
    try:
        pdf_text = extract_pdf_text(pdf_path)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return
    except PyPDF2.errors.PdfReadError:
        print("Error: The file is not a valid PDF or is corrupted.")
        return
    except ValueError as e:
        print(f"Error: {e}")
        return
    except Exception as e:
        print(f"Unexpected error extracting PDF text: {e}")
        return
        
    # 4. Compare text and calculate similarity
    print("Comparing text against reference documents...")
    results = {}
    
    for filename, ref_text in reference_docs.items():
        try:
            score = calculate_similarity(pdf_text, ref_text)
            results[filename] = score
        except Exception as e:
            print(f"Warning: Failed to compare with '{filename}': {e}", file=sys.stderr)
            results[filename] = 0.0
            
    # Calculate overall plagiarism score (highest similarity matched)
    if results:
        overall_score = max(results.values())
    else:
        overall_score = 0.0
        
    # 5. Generate and show report
    pdf_filename = os.path.basename(pdf_path)
    generate_report(pdf_filename, results, overall_score)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting program.")
        sys.exit(0)
