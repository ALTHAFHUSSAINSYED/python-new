"""
CONCEPT: Image Display using PIL/Pillow Library
Demonstrates loading and displaying an image file using Python's Pillow library.
Think of programmatically opening images like a photo viewer.

ANALOGY: Like double-clicking an image file - the program opens it in your default
image viewer application. Here, Python code does what the double-click does.

REQUIREMENTS:
- Pillow library (pip install Pillow)
- Image file "pic.jpg" in same directory

NOTE: PIL (Python Imaging Library) is the old version. Pillow is the maintained fork
that works with modern Python versions, but you still import it as "PIL".
"""

# opening an image using pillow library
#PIL is a Python Image Library as it is old version it is not compatible with newer
#versions of python if we use pillow we must use PIL.
from PIL import Image  # Import Image class from PIL (actually Pillow library)

# Load the image
img = Image.open("pic.jpg")  # opens my image "pic.jpg" is an image name
# Creates Image object in memory - doesn't display yet

# Show the image in your default viewer
img.show()  # Opens image in system's default image viewer (like Photos app on Windows)
