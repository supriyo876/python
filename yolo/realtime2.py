
import cv2
from ultralytics import YOLO
from pathlib import Path

"""This version will:
1. Connect to your USB webcam (camera index 1).
2. Detect mosquitoes in real time.
3. Display bounding boxes around detected mosquitoes.
4. Print a message when a new mosquito track is detected.
5. Count unique tracking IDs during the session."""


# ==========================================
# 1. LOAD YOUR TRAINED YOLO MODEL
# ==========================================

model_path = r"D:\python\yolo\runs\detect\runs\mosquito_cpu-2\weights\best.pt"

if not Path(model_path).exists():
    print("ERROR: Trained model not found!")
    exit()

model = YOLO(model_path)

print("YOLO model loaded successfully!")


# ==========================================
# 2. CONNECT TO USB WEBCAM
# ==========================================

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not camera.isOpened():
    print("ERROR: Cannot open USB webcam!")
    exit()

print("USB webcam connected!")


# ==========================================
# 3. CAMERA SETTINGS
# ==========================================

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("Camera resolution:",
      camera.get(cv2.CAP_PROP_FRAME_WIDTH),
      "x",
      camera.get(cv2.CAP_PROP_FRAME_HEIGHT))


# ==========================================
# 4. TRACKING VARIABLES
# ==========================================

# Store IDs of mosquitoes already detected
detected_ids = set()

# Total unique mosquitoes detected
total_mosquitoes = 0

print("\nMosquito detection started!")
print("Press Q to stop.")


# ==========================================
# 5. REAL-TIME DETECTION LOOP
# ==========================================

while True:

    # Capture camera frame
    success, frame = camera.read()

    if not success:
        print("ERROR: Cannot read camera frame!")
        break

    # ======================================
    # YOLO OBJECT TRACKING
    # ======================================

    results = model.track(
        source=frame,
        conf=0.10,
        imgsz=640,
        device="cpu",
        persist=True,
        tracker="bytetrack.yaml",
        verbose=False
    )

    # Get detection result
    result = results[0]

    # Draw bounding boxes
    annotated_frame = result.plot()

    # ======================================
    # GET TRACKING IDs
    # ======================================

    if result.boxes is not None and result.boxes.id is not None:

        track_ids = result.boxes.id.int().cpu().tolist()

        for track_id in track_ids:

            # Check whether this is a new tracking ID
            if track_id not in detected_ids:

                detected_ids.add(track_id)
                total_mosquitoes += 1

                print(
                    f"Mosquito detected! "
                    f"Mosquito #{total_mosquitoes} "
                    f"(Track ID: {track_id})"
                )

    # ======================================
    # DISPLAY INFORMATION
    # ======================================

    current_count = len(result.boxes)

    cv2.putText(
        annotated_frame,
        f"Currently detected: {current_count}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (0, 255, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"Total unique tracks: {total_mosquitoes}",
        (10, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (0, 255, 255),
        2
    )

    # Show camera window
    cv2.imshow("YOLO Mosquito Detection", annotated_frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# ==========================================
# 6. RELEASE CAMERA
# ==========================================

camera.release()
cv2.destroyAllWindows()

print("\nDetection stopped.")
print("Total unique tracking IDs:", total_mosquitoes)
