
# Real-time hard hat detection using a local webcam.

import cv2
from ultralytics import YOLO

# Load the trained model.
model = YOLO("best.pt")


# Open the default webcam.
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Could not open webcam.")

while True:

    success, frame = cap.read()

    if not success:
        break

    # Perform object detection.
    results = model.predict(
        frame,
        conf=0.25,
        imgsz=640,
        verbose=False
    )

    # Draw predictions.
    annotated_frame = results[0].plot()

    cv2.imshow(
        "Hard Hat Detection",
        annotated_frame
    )

    # Press Q to quit.
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
