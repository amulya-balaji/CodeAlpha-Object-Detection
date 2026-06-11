from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

img = cv2.imread("test.jpg")  # put any image here

results = model(img)

print(results)
print("YOLO working!")