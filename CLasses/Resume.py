
import os
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO


# Paths
current_dir = os.getcwd()
input_path = os.path.join(current_dir, "ALTHAF HUSSAIN SYED - Resume (1).pdf")
output_path = os.path.join(current_dir, "ALTHAF_HUSSAIN_SYED_Resume_Modified.pdf")

# Step 1: Extract original text
with open(input_path, "rb") as file:
    reader = PdfReader(file)
    original_text = reader.pages[0].extract_text()

# Step 2: Replace the text you want
modified_text = original_text.replace("Programming & Scripting: Java, Python, Linux, Python & Bash Scripting basics", "Programming Language : Python")

# Step 3: Create a PDF with modified text using reportlab
packet = BytesIO()
can = canvas.Canvas(packet, pagesize=letter)
can.drawString(10, 750, modified_text)  # position (x=10, y=750), adjust as needed
can.save()

packet.seek(0)

# Step 4: Merge new PDF page into writer
new_pdf = PdfReader(packet)
output = PdfWriter()

# If you want to keep original layout, more complex processing is needed.
# Here, just replacing the page with our new text page:
output.add_page(new_pdf.pages[0])

# Step 5: Save modified PDF
with open(output_path, "wb") as output_stream:
    output.write(output_stream)

print("PDF text replaced and saved at:", output_path)



