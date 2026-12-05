import cv2
import pytesseract

from src.image_processing import process_image
from src.text_extraction import extract_text
from src.contact_extraction import extract_contact_details


def main():

    image_path = input("Enter business card image path: ")

    processed_image = process_image(image_path)

    if processed_image is None:
        return

    text = extract_text(processed_image)

    print("\nExtracted Text:")
    print(text)

    details = extract_contact_details(text)

    print("\nContact Details:")
    print(details)


if __name__ == "__main__":
    main()