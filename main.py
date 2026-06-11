import cv2
from ultralytics import YOLO

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Webcam
cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        break

    # Detect and track objects
    results = model.track(
        frame,
        persist=True,
        conf=0.5
    )

    # Draw boxes and tracking IDs
    annotated_frame = results[0].plot()

    cv2.imshow(
        "Object Detection and Tracking",
        annotated_frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()