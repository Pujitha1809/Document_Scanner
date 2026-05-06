# Smart Document Scanner & Image Enhancer

A Python-based OpenCV project that scans physical documents from images, detects document boundaries automatically, corrects perspective distortion, and enhances the final scanned output.

This project was built as part of the OpenCV Fundamentals Track.

---

# Features

- Load and process document images
- Automatic document boundary detection
- Perspective correction (top-down scan effect)
- Grayscale conversion
- Gaussian blur preprocessing
- Canny edge detection
- Morphological operations
- Contour detection
- Adaptive thresholding
- CLAHE image enhancement
- Save all intermediate outputs for debugging

---

# Technologies Used

- Python 3
- OpenCV
- NumPy

---

# Project Structure

```bash
opencv_doc_scanner/
│
├── outputs/
│   ├── binary.jpg
│   ├── blurred.jpg
│   ├── clahe.jpg
│   ├── contour.jpg
│   ├── edges.jpg
│   ├── gray.jpg
│   └── warped.jpg
│
├── samples/
│   ├── page.jpg
│   ├── Notebook_page.jpg
│   └── Book_page.jpg
│
├── utils/
│   ├── detect.py
│   ├── enhance.py
│   ├── io_utils.py
│   └── preprocess.py
│
├── scan.py
├── requirements.txt
└── README.md
```

---

# Installation

## Clone the repository

```bash
git clone <your-github-link>
cd opencv_doc_scanner
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

```txt
opencv-python
numpy
```

---

# How to Run

## Basic Run

```bash
python scan.py --input samples/page.jpg
```

## Run with Debug Windows

```bash
python scan.py --input samples/page.jpg --debug
```

---

# Processing Pipeline

The application follows this pipeline:

```text
Input Image
    ↓
Resize
    ↓
Grayscale Conversion
    ↓
Gaussian Blur
    ↓
Canny Edge Detection
    ↓
Morphological Closing
    ↓
Contour Detection
    ↓
Perspective Transform
    ↓
Adaptive Thresholding
    ↓
CLAHE Enhancement
```

---

# Output Images

| Output File | Description |
|---|---|
| gray.jpg | Grayscale image |
| blurred.jpg | Noise-reduced image |
| edges.jpg | Edge detection result |
| contour.jpg | Detected document contour |
| warped.jpg | Perspective corrected scan |
| binary.jpg | Adaptive threshold output |
| clahe.jpg | CLAHE enhanced output |

---

# Sample Results

## Original Image
Document captured at an angle.

## Contour Detection
Document boundary detected using contours.

## Warped Output
Perspective corrected scanned image.

## Binary Scan
Clean black-and-white document output.

## CLAHE Output
Enhanced contrast for better readability.

---

# Key Concepts Used

- Image Processing
- Edge Detection
- Morphological Operations
- Contour Approximation
- Perspective Transformation
- Adaptive Thresholding
- Histogram Equalization
- CLAHE Enhancement

---

# Challenges Faced

- Detecting notebook edges under low contrast
- Tuning Canny edge thresholds
- Handling broken document boundaries
- Improving contour approximation accuracy

---

# Future Improvements

- GUI-based scanner
- OCR integration using Tesseract
- Real-time webcam document scanner
- Batch image processing
- PDF export support

---

# Learning Outcomes

Through this project, I learned:

- OpenCV fundamentals
- Real-world image preprocessing
- Perspective correction techniques
- Contour-based object detection
- Building modular Python applications

---

# Author

Pujitha Mamidishetty

BTech Data Science Student  
Usha Mittal Institute of Technology

---

# License

This project is for educational purposes.