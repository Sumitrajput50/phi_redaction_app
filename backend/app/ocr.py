import pytesseract
from pdf2image import convert_from_bytes
from PIL import Image
import io

def extract_text_from_file(file_bytes, filename):
    if filename.lower().endswith(".pdf"):
        images = convert_from_bytes(file_bytes)
        text = ""
        for img in images:
            text += pytesseract.image_to_string(img)
        return text

    elif filename.lower().endswith((".png", ".jpg", ".jpeg")):
        image = Image.open(io.BytesIO(file_bytes))
        return pytesseract.image_to_string(image)

    else:
        return file_bytes.decode("utf-8")