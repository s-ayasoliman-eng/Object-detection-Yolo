# YOLOv8 Object Detection Project

## Overview

This project demonstrates real-time object detection using the powerful YOLOv8 model. It's designed to be simple, easy to understand, and a great starting point for anyone interested in computer vision, especially for students in their first year. The code is clean, well-commented, and ready to be opened and run in PyCharm.

## Features

*   **Real-time Object Detection:** Detects objects in live video streams (webcam) or from video files.
*   **YOLOv8 Integration:** Utilizes the latest YOLOv8 model for accurate and efficient detection.
*   **Simple Codebase:** Easy to read and modify, perfect for learning.
*   **PyCharm Ready:** Project structure is set up for immediate use in PyCharm.

## Getting Started

Follow these steps to set up and run the project on your local machine.

### Prerequisites

Before you begin, ensure you have the following installed:

*   **Python 3.8+:** Download from [python.org](https://www.python.org/downloads/)
*   **pip:** Python package installer (usually comes with Python)
*   **PyCharm (Community or Professional):** Download from [jetbrains.com/pycharm/download/](https://www.jetbrains.com/pycharm/download/)

### Installation

1.  **Clone the repository (or download the project files):**

    If you are using Git:
    ```bash
    git clone <repository_url>
    cd yolov8_object_detection
    ```
    If you downloaded the zip file, extract it and navigate into the `yolov8_object_detection` directory.

2.  **Create a virtual environment (recommended):**

    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**

    *   **Windows:**
        ```bash
        .\venv\Scripts\activate
        ```
    *   **macOS/Linux:**
        ```bash
        source venv/bin/activate
        ```

4.  **Install the required packages:**

    ```bash
    pip install -r requirements.txt
    ```

### Running the Project

1.  **Open the project in PyCharm:**

    *   Launch PyCharm.
    *   Click on `File` -> `Open` and select the `yolov8_object_detection` folder.
    *   PyCharm should automatically detect the virtual environment and configure the interpreter.

2.  **Run `main.py`:**

    *   Open `main.py` in PyCharm.
    *   Right-click anywhere in the `main.py` editor and select `Run 'main'`.

    The application will start, and if you have a webcam, it will begin real-time object detection. Press `q` to quit.

    **To use a video file instead of a webcam:**
    *   Modify the `run_object_detection` function call in `main.py`:
        ```python
        if __name__ == '__main__':
            run_object_detection(source='path/to/your/video.mp4') # Replace with your video file path
        ```

## How this project helps your CV

Including this project in your CV demonstrates several valuable skills:

*   **Computer Vision Fundamentals:** Shows your understanding of a core AI domain.
*   **Python Programming:** Highlights your ability to write functional Python code.
*   **Library Usage (OpenCV, Ultralytics YOLO):** Proves your capability to integrate and utilize external libraries.
*   **Problem Solving:** Demonstrates your ability to set up and run a practical application.
*   **Version Control (if you use Git):** If you host this on GitHub, it showcases your proficiency with Git.

This project serves as an excellent practical example of applying machine learning models in a real-world scenario, making your CV stand out even as a first-year student.
