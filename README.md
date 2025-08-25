# Object Detection with YOLOv5

This project uses the YOLOv5 model to perform object detection on a given video file (`dATA.mp4`). It processes the video frame by frame, identifies objects, draws bounding boxes around them, and saves the result as a new video file.

<img width="478" height="850" alt="Screenshot from object_detection_output mp4 - 1" src="https://github.com/user-attachments/assets/a0c86580-5587-495d-8f66-aadb495a21af" />

<img width="478" height="850" alt="Screenshot from object_detection_output mp4" src="https://github.com/user-attachments/assets/2bd85ad9-f57a-4c90-b744-4d6a2a670da7" />


## Project Structure

```
object_detection_video/
├── dATA.mp4                # Input video file
├── detect_objects.py       # Main Python script for detection
├── requirements.txt        # Required Python libraries
└── output/
    └── object_detection_output.mp4 # The processed output video
```

## How to Run the Project

1.  **Navigate to the project directory:**
    ```bash
    cd object_detection_video
    ```

2.  **Install the required libraries:**
    Make sure you have Python and pip installed. Then, run the following command to install the necessary libraries.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the object detection script:**
    This will start the detection process. The script will load the YOLOv5 model, read the `dATA.mp4` video, and process it frame by frame. The console will indicate when the process is complete.
    ```bash
    python detect_objects.py
    ```

4.  **Check the output:**
    Once the script has finished, you can find the resulting video with the object detections in the `output` directory, named `object_detection_output.mp4`.
