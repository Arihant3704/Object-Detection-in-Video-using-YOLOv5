
import cv2
import torch
import numpy as np
import pandas as pd

# Load YOLOv5 model
model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True, device='cpu')

# Video paths
input_video_path = 'dATA.mp4'
output_video_path = 'output/object_detection_output.mp4'

# Open video capture
cap = cv2.VideoCapture(input_video_path)

if not cap.isOpened():
    print(f"Error: Could not open video {input_video_path}")
    exit()

# Get video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

# Define the codec and create VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

print("Processing video... This may take a moment.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Perform inference
    results = model(frame)

    # Render results on the frame
    # results.render() returns a list of frames with detections drawn
    rendered_frame = results.render()[0]

    # Write the frame to the output video
    out.write(rendered_frame)

    # Optionally, display the frame (can be slow)
    # cv2.imshow('YOLOv5 Detections', rendered_frame)
    # if cv2.waitKey(1) & 0xFF == ord('q'):
    #     break

# Release everything when job is finished
cap.release()
out.release()
cv2.destroyAllWindows()

print(f"Finished processing. Output video saved to {output_video_path}")

