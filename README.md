# MergePPT Utility

A Python-based utility for automating the conversion and merging of Microsoft PowerPoint presentations into a single, consolidated PDF document.

## Overview
This tool scans a designated directory for .ppt and .pptx files, converts them into PDF format, and merges the resulting pages into a single output file. It is designed for researchers, students, and professionals who need to combine multiple lecture slides or presentation decks into a unified document for easier reading and annotation.

## Features
- Automated Batch Conversion: Converts all PowerPoint files in a source folder to PDF.
- PDF Merging: Combines multiple PDF files into a single document while preserving the original order.
- Error Handling: Includes basic exception handling for file permissions and processing errors.
- Clean Output: Generates a single 'merged_slides.pdf' in the root directory.

## Technical Requirements
- Python 3.8+
- PyPDF2: For merging PDF files.
- pptxtopdf: For the conversion logic.

## Installation
1. Clone the repository.
2. Install the required dependencies:
   ```bash
   pip install PyPDF2 pptxtopdf
   ```

## Usage
1. Place your .ppt or .pptx files into a folder named `ppt` in the project root.
2. Execute the script:
   ```bash
   python merge.py
   ```
3. The consolidated file `merged_slides.pdf` will be created in the root directory.

## Limitations
- Requires a local environment capable of running the `pptxtopdf` conversion (typically requires Microsoft Office or compatible libraries installed on the host system).
