# YOLOv8 Real-Time Object Detection

This project uses **YOLOv8 (Ultralytics)** and **OpenCV** to perform real-time object detection from a webcam or video file.

---

##  Features
- Real-time object detection using YOLOv8
- Supports webcam and video file input
- Displays bounding boxes with labels and confidence scores
- Lightweight model (`yolov8n.pt`) for fast performance

---

## Requirements

Install dependencies:

```bash
pip install ultralytics opencv-python
```

---

##  How to Run

### Webcam
```bash
python main.py
```

### Video File
Edit:
```python
run_object_detection(source="path/to/your/video.mp4")
```

Then run:
```bash
python main.py
```

---

##  Controls

Press Q to quit the application.
---

## Project Structure
project/
├── main.py
├── README.md
└── yolov8n.pt (auto-downloaded)

---

##  Model Info
- yolov8n.pt (fastest)
- yolov8s.pt (balanced)
- yolov8m.pt
- yolov8l.pt
- yolov8x.pt

---

## done by
Aya Ali
