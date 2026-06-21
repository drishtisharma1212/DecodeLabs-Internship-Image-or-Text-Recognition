# Image/Text Recognition (OCR)

## Overview
This project implements Optical Character Recognition (OCR) using Python, OpenCV, and Tesseract OCR. The application reads an image containing text, processes the image, extracts the text, and saves the extracted content into a text file.

## Features
- Read image files from a user-provided path
- Convert images to grayscale
- Apply image thresholding for better OCR accuracy
- Extract text using Tesseract OCR
- Display extracted text in the terminal
- Save extracted text to `output.txt`

## Technologies Used
- Python
- OpenCV
- Pytesseract
- Tesseract OCR

## Installation
- Install the required Python libraries: pip install -r requirements.txt
- Install Tesseract OCR and update the executable path in `ocr.py` if necessary.

## Output
The program:
1. Reads the image.
2. Extracts the text using OCR.
3. Displays the extracted text.
4. Saves the extracted text in `output.txt`.