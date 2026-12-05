import pytesseract

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def extract_text(image):
    config = "--oem 3 --psm 11"

    text = pytesseract.image_to_string(
        image,
        lang="eng",
        config=config
    )

    return text