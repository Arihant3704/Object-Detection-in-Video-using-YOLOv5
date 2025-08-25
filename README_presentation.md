# Slide 1: Title Slide

---

### Object Detection in Video using YOLOv5

---

# Slide 2: Project Overview

---

*   **Goal:** To automatically detect and label objects in a given video file.
*   **Core Technology:** YOLOv5 (You Only Look Once), a state-of-the-art, real-time object detection model.
*   **Frameworks:** Python, PyTorch, and OpenCV.
*   **Input:** A standard video file (e.g., `dATA.mp4`).
*   **Output:** A new video file with bounding boxes and class labels drawn around detected objects.

---

# Slide 3: The Workflow

---

1.  **Initialization:** Load the pre-trained YOLOv5 model from PyTorch Hub.
2.  **Video Input:** Read the source video frame by frame using OpenCV.
3.  **Inference:** Pass each frame through the YOLOv5 model to get object predictions.
4.  **Rendering:** Draw the predicted bounding boxes and labels onto each frame.
5.  **Video Output:** Write the processed frames to a new output video file.

---

# Slide 4: Project Setup

---

*   **Prerequisites:** A working installation of Python 3 and the `pip` package manager.
*   **Dependencies:** All required Python libraries are listed in the `requirements.txt` file.
*   **Installation Command:**
    ```bash
    pip install -r requirements.txt
    ```

---

# Slide 5: How to Run

---

*   **Navigate to the Directory:**
    ```bash
    cd object_detection_video
    ```
*   **Execute the Script:**
    ```bash
    python detect_objects.py
    ```
*   **Monitor Progress:** The script will print a confirmation message to the console when processing is complete.

---

# Slide 6: Expected Results

---

*   A new video file named `object_detection_output.mp4` will be created in the `output` directory.
*   When played, this video will show the original footage with objects continuously identified and enclosed in labeled boxes.

---

# Slide 7: Future Work & Enhancements

---

*   **Model Upgrade:** Transition to a more recent or powerful model like YOLOv8 for improved accuracy and speed.
*   **Object Tracking:** Implement tracking algorithms (e.g., DeepSORT) to maintain a unique ID for each detected object across different frames.
*   **Real-time Webcam Feed:** Adapt the script to perform live object detection using a webcam feed instead of a static video file.
*   **Interactive GUI:** Develop a user interface to allow for easy video selection, parameter tuning, and results display.

---

# Slide 8: Q&A

---

### Thank You

