import os
from PyPDF2 import PdfMerger
from pptxtopdf import convert

# Path to the folder with PPT/PDF files
folder_path = "./ppt"
output_file = "merged_slides.pdf"

# Convert all .ppt and .pptx to PDF in the same folder
ppt_extensions = (".ppt", ".pptx")
ppt_files = [
    f for f in os.listdir(folder_path)
    if f.lower().endswith(ppt_extensions)
]
ppt_files.sort()

for ppt in ppt_files:
    ppt_path = os.path.join(folder_path, ppt)
    pdf_name = os.path.splitext(ppt)[0] + ".pdf"
    pdf_path = os.path.join(folder_path, pdf_name)
    convert(ppt_path, output_folder_path=None)

# Find all PDF files in the folder and subfolders
pdf_files = []
for root, dirs, files in os.walk(folder_path):
    for file in files:
        if file.lower().endswith(".pdf"):
            pdf_files.append(os.path.join(root, file))
pdf_files.sort()

print(f"Found {len(pdf_files)} PDF files:")
for pdf in pdf_files:
    print(f"  - {pdf}")

# Create the merger
merger = PdfMerger()

# Append each PDF
for pdf_path in pdf_files:
    print(f"Adding: {pdf_path}")
    try:
        merger.append(pdf_path)
    except PermissionError:
        print(f"Permission denied for {pdf_path}, skipping...")
        continue
    except Exception as e:
        print(f"Error adding {pdf_path}: {e}")
        continue

# Write out the merged file
merger.write(output_file)
merger.close()

print(f"Successfully merged {len(pdf_files)} PDFs into {output_file}")