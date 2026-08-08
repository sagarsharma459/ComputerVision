# Computer Vision Projects

A collection of **Computer Vision and Image Processing projects** developed using **Python, OpenCV, NumPy, and related AI/ML technologies**.

This repository contains practical examples and projects covering image processing, geometric transformations, object detection, OCR, industrial vision, and AI-based inspection.

---

## 🛠️ Technologies

* Python
* OpenCV
* NumPy
* Matplotlib
* Pillow
* Machine Learning
* Deep Learning
* Computer Vision

---

## 📂 Repository Structure

```text
ComputerVision/
│
├── README.md
│
└── Opencv/
    │
    ├── perspective_transform/
    │   ├── perspective.py
    │   └── test_images/
    │       └── cards.jpg
    │
    ├── image_processing/
    │
    ├── contour_detection/
    │
    ├── object_detection/
    │
    └── ...
```

---

# 📚 Projects

## 1. Perspective Transformation

Perspective transformation is used to transform an image from one perspective/view to another.

### Example

The project demonstrates how to use OpenCV's:

```python
cv2.getPerspectiveTransform()
```

and:

```python
cv2.warpPerspective()
```

to convert a perspective-distorted object into a top-down/rectified view.

### Main Functions

```python
cv2.getPerspectiveTransform()
cv2.warpPerspective()
```

### Example Workflow

```text
Original Image
      │
      ▼
Select 4 Corner Points
      │
      ▼
Calculate Perspective Matrix
      │
      ▼
Apply Warp Perspective
      │
      ▼
Rectified / Top-Down Image
```

---

## 2. Image Processing

Examples of fundamental image processing techniques:

* Image reading and writing
* Image resizing
* Image cropping
* Color conversion
* Grayscale conversion
* Thresholding
* Gaussian Blur
* Median Blur
* Canny Edge Detection
* Morphological operations

---

## 3. Contour Detection

Contour-based image processing examples including:

* Finding contours
* Drawing contours
* Contour area
* Perimeter
* Bounding rectangles
* Minimum enclosing circles
* Shape detection

---

## 4. Object Detection

Computer vision examples for detecting and locating objects using image processing and machine learning techniques.

Topics include:

* Object localization
* Shape detection
* Template matching
* Feature detection
* Bounding boxes

---

## 5. OCR and Text Detection

Computer Vision techniques for extracting text from images.

Potential applications include:

* Industrial OCR
* Product code detection
* Batch/lot number recognition
* Label inspection
* Printed text verification

---

## 6. Industrial Vision Inspection

Examples and experiments related to industrial machine vision.

Potential applications:

* Product inspection
* Defect detection
* Packaging inspection
* Blister inspection
* Print verification
* Barcode/QR/DataMatrix detection
* Camera-based quality inspection

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/sagarsharma459/ComputerVision.git
```

## 2. Navigate to the Project

```bash
cd ComputerVision
```

## 3. Create a Virtual Environment

Windows:

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

## 4. Install Dependencies

```bash
pip install opencv-python numpy matplotlib pillow
```

---

# ▶️ Running an Example

For example:

```bash
cd Opencv
python perspective.py
```

Make sure the required test images are available in the appropriate project directory.

---

# 🧠 Learning Goals

This repository is used to explore and build practical Computer Vision solutions.

The main learning areas include:

* Understanding image fundamentals
* OpenCV programming
* Image preprocessing
* Geometric transformations
* Feature extraction
* Object detection
* OCR
* Machine Vision
* AI-based visual inspection
* Real-world industrial Computer Vision

---

# 🔬 Future Projects

Planned projects include:

* [ ] Image preprocessing
* [ ] Perspective transformation
* [ ] Contour and shape detection
* [ ] Object detection
* [ ] Face detection
* [ ] OCR
* [ ] QR Code detection
* [ ] DataMatrix detection
* [ ] Industrial product inspection
* [ ] Defect detection using AI
* [ ] Blister inspection
* [ ] Deep Learning based Computer Vision
* [ ] Real-time camera inspection

---

# 📌 Applications

The concepts explored in this repository can be applied to:

* Industrial Automation
* Manufacturing
* Quality Control
* OCR Systems
* Packaging Inspection
* Pharmaceutical Inspection
* Robotics
* Document Processing
* Object Detection
* Machine Vision

---

# 👨‍💻 Author

**Sagar Sharma**

Software Developer | Computer Vision | OpenCV | Python | C++

GitHub:

https://github.com/sagarsharma459

---

## ⭐ Contributing

This repository is primarily a personal learning and development project, but suggestions, improvements, and useful Computer Vision examples are welcome.

---

## 📄 License

This project is intended for educational and development purposes.
