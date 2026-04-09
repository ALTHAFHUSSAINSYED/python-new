"""
CONCEPT: PDF Text Replacement using PyPDF2 and ReportLab
Demonstrates reading a PDF, replacing specific text, and creating a new modified PDF.
Think of automated resume editing - changing specific sections without manual editing.

ANALOGY: Like using "Find and Replace" in Word for a PDF file - extract text, modify it,
then generate a new PDF with the updated content.

REQUIREMENTS:
- PyPDF2 library (pip install PyPDF2)
- reportlab library (pip install reportlab)
- Input PDF file in current directory

NOTE: This approach is simplified - real PDF editing requires preserving layout, fonts, images.
"""


import os  # For file path operations
from PyPDF2 import PdfReader, PdfWriter  # For reading and writing PDF files
from reportlab.pdfgen import canvas  # For creating new PDF content
from reportlab.lib.pagesizes import letter  # Standard US letter page size
from io import BytesIO  # For in-memory file-like objects


# Paths
current_dir = os.getcwd()  # Get current working directory
input_path = os.path.join(current_dir, "ALTHAF HUSSAIN SYED - Resume (1).pdf")  # Input PDF path
output_path = os.path.join(current_dir, "ALTHAF_HUSSAIN_SYED_Resume_Modified.pdf")  # Output PDF path

# Step 1: Extract original text from first page
with open(input_path, "rb") as file:  # Open PDF in binary read mode
    reader = PdfReader(file)  # Create PDF reader object
    original_text = reader.pages[0].extract_text()  # Extract text from first page (page index 0)

# Step 2: Replace the text you want
modified_text = original_text.replace("Programming & Scripting: Java, Python, Linux, Python & Bash Scripting basics", "Programming Language : Python")
# Replace specific string with shorter version

# Step 3: Create a PDF with modified text using reportlab
packet = BytesIO()  # Create in-memory binary stream (like a virtual file)
can = canvas.Canvas(packet, pagesize=letter)  # Create canvas for drawing PDF content
can.drawString(10, 750, modified_text)  # position (x=10, y=750), adjust as needed - draw text at coordinates
can.save()  # Save canvas to BytesIO buffer

packet.seek(0)  # Reset buffer pointer to beginning (like rewinding a tape)

# Step 4: Merge new PDF page into writer
new_pdf = PdfReader(packet)  # Read the newly created PDF from memory buffer
output = PdfWriter()  # Create PDF writer for output

# If you want to keep original layout, more complex processing is needed.
# Here, just replacing the page with our new text page:
output.add_page(new_pdf.pages[0])  # Add the modified page to output writer

# Step 5: Save modified PDF to file
with open(output_path, "wb") as output_stream:  # Open output file in binary write mode
    output.write(output_stream)  # Write PDF content to file

print("PDF text replaced and saved at:", output_path)  # Confirmation message



