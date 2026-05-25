
import cv2
from ultralytics import YOLO

def run_object_detection(source=0):
    """
    Performs object detection using YOLOv8 on a given source (webcam or video file).
    Press 'q' to quit.
    """
    # Load the YOLOv8 model
    # You can choose different models like 'yolov8n.pt' (nano), 'yolov8s.pt' (small), etc.
    # 'yolov8n.pt' is a good balance of speed and accuracy for beginners.
    model = YOLO('yolov8n.pt')

    # Open the video capture source
    # 0 for webcam, or provide a path to a video file (e.g., 'path/to/your/video.mp4')
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print(f"Error: Could not open video source {source}")
        return

    print("Starting object detection. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("End of stream or error reading frame.")
            break

        # Perform object detection on the frame
        results = model(frame, stream=True)  # stream=True for generator results

        # Iterate over results and draw bounding boxes
        for r in results:
            # Get bounding boxes, masks, and keypoints
            boxes = r.boxes  # Boxes object for bbox outputs

            for box in boxes:
                # Get box coordinates in (x1, y1, x2, y2) format
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = box.conf[0]
                class_id = int(box.cls[0])
                class_name = model.names[class_id]

                # Draw bounding box and label
                color = (0, 255, 0)  # Green color for bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                label = f'{class_name}: {confidence:.2f}'
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        # Display the frame
        cv2.imshow('YOLOv8 Object Detection', frame)

        # Break the loop if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release resources
    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    # To use webcam, set source=0
    # To use a video file, set source='path/to/your/video.mp4'
    run_object_detection(source=0)
