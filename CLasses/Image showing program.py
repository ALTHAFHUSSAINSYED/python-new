# opening an image using pillow library
#PIL is a Python Image Library as it is old version it is not compatible with newer
#versions of python if we use pillow we must use PIL.
from PIL import Image

# Load the image
img = Image.open("pic.jpg")  # opens my image "pic.jpg" is an image name

# Show the image in your default viewer
img.show()
