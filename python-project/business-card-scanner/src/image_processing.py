import cv2

def process_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return None

    # Resize image for better OCR
    image = cv2.resize(
        image,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    # Convert to grayscale
    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    # Remove noise
    gray = cv2.medianBlur(gray, 3)

    # Improve text visibility
    processed = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return gray