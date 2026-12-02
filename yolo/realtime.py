
from ultralytics import YOLO
import cv2

# ==========================================
# 1. LOAD YOUR TRAINED MOSQUITO MODEL
# ==========================================

model = YOLO(
    r"D:\python\yolo\runs\detect\runs\mosquito_cpu-2\weights\best.pt"
)

print("YOLO model loaded successfully!")


# ==========================================
# 2. IP CAMERA CONNECTION
# ==========================================

ip_camera_url = (
    "rtsp://admin:a123456789@192.168.1.100:554/cam/realmonitor?channel=1&subtype=0&unicast=true&proto=Onvif"
)

camera = cv2.VideoCapture(
    ip_camera_url,
    cv2.CAP_FFMPEG
)

if not camera.isOpened():
    print("ERROR: Cannot connect to IP camera!")
    exit()

print("IP camera connected successfully!")
print("Mosquito detection started!")
print("Press Q to stop.")


# ==========================================
# 3. REAL-TIME DETECTION
# ==========================================

while True:

    # Capture a frame from IP camera
    success, frame = camera.read()

    if not success:
        print("Cannot read camera frame!")
        break

    # ======================================
    # 4. MOSQUITO DETECTION
    # ======================================

    results = model.predict(
        source=frame,
        conf=0.25, #0.40
        imgsz=320, # 4.16
        device="cpu",
        verbose=False
    )

    # Draw bounding boxes
    annotated_frame = results[0].plot()

    # Count mosquitoes in current frame
    mosquito_count = len(results[0].boxes)

    # ======================================
    # 5. DISPLAY DETECTION COUNT
    # ======================================

    cv2.putText(
        annotated_frame,
        f"Mosquitoes detected: {mosquito_count}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    # Display video
    cv2.imshow(
        "YOLO Mosquito Detection - IP Camera",
        annotated_frame
    )

    # Press Q to stop
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# ==========================================
# 6. RELEASE CAMERA
# ==========================================

camera.release()
cv2.destroyAllWindows()

print("Detection stopped!")
