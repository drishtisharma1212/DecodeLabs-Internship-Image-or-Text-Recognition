import cv2
import pytesseract

# Path of Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
image_path = input("Enter image name or path: ")
image = cv2.imread(image_path)

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply thresholding
gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

# Extract text
text = pytesseract.image_to_string(gray)

print("Extracted Text:")
print(text)

# Save extracted text
with open("output.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("\nText saved successfully in output.txt")