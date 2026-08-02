import easyocr
import fitz  # PyMuPDF
from PIL import Image
import os

# Initialize the OCR reader once
reader = easyocr.Reader(['en'], gpu=False)

def extract_text(file_path):
    """
    Extract text from an image or PDF file.
    """

    extension = os.path.splitext(file_path)[1].lower()

    # Handle image files
    if extension in [".jpg", ".jpeg", ".png"]:
        result = reader.readtext(file_path, detail=0)
        return "\n".join(result)

    # Handle PDF files
    elif extension == ".pdf":
        text = ""

        pdf = fitz.open(file_path)

        for page in pdf:
            pix = page.get_pixmap(dpi=300)

            temp_image = "temp_page.png"
            pix.save(temp_image)

            result = reader.readtext(temp_image, detail=0)

            text += "\n".join(result) + "\n"

            os.remove(temp_image)

        return text

    return ""