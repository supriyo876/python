
from ultralytics import YOLO
import cv2
import threading

# ==========================================
# 1. LOAD TRAINED MOSQUITO MODEL
# ==========================================

model_path = (
    r"D:\python\yolo\runs\detect\runs\mosquito_cpu-2\weights\best.pt"
)

print("Loading YOLO model...")
model = YOLO(model_path)
print("Model loaded successfully!")


# ==========================================
# 2. IP CAMERA SETTINGS
# ==========================================

ip_camera_url = (
    "rtsp://admin:a123456789@192.168.1.100:554/cam/realmonitor?channel=1&subtype=0"
)


# ==========================================
# 3. CONNECT ALL CAMERAS
# ==========================================

cameras = {}

# Laptop built-in webcam
laptop_cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if laptop_cam.isOpened():
    cameras["Laptop Webcam"] = laptop_cam
    print("Laptop webcam connected!")
else:
    print("Laptop webcam not available!")


# External USB webcam
usb_cam = cv2.VideoCapture(1, cv2.CAP_DSHOW)

if usb_cam.isOpened():
    cameras["USB Webcam"] = usb_cam
    print("USB webcam connected!")
else:
    print("USB webcam not available!")


# IP camera
_3 = ip_camera_url
ip_cam = cv2.VideoCapture(_3, cv2.CAP_FFMPEG)

if ip_cam.isOpened():
    cameras["IP Camera"] = ip_cam
    print("IP camera connected!")
else:
    print("IP camera not available!")


if len(cameras) == 0:
    print("ERROR: No cameras connected!")
    exit()


print("\nTotal cameras connected:", len(cameras))
print("Mosquito detection started!")
print("Press Q to stop all cameras.")


# ==========================================
# 4. CAMERA DETECTION FUNCTION
# ==========================================

def process_camera(camera_name, camera):

    success, frame = camera.read()

    if not success:
        print(camera_name, "- Cannot read frame!")
        return

    # Run YOLO detection
    results = model.predict(
        source=frame,
        conf=0.40,
        imgsz=416,
        device="cpu",
        verbose=False
    )

    # Draw bounding boxes
    annotated_frame = results[0].plot()

    # Count mosquitoes
    mosquito_count = len(results[0].boxes)

    # Display camera name and count
    cv2.putText(
        annotated_frame,
        f"{camera_name} | Mosquitoes: {mosquito_count}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (0, 255, 0),
        2
    )

    # Display separate camera window
    cv2.imshow(camera_name, annotated_frame)


# ==========================================
# 5. RUN ALL CAMERAS
# ==========================================

try:

    while True:

        for camera_name, camera in cameras.items():

            process_camera(camera_name, camera)

        # Press Q to stop
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    # ======================================
    # 6. RELEASE ALL CAMERAS
    # ======================================

    for camera in cameras.values():
        camera.release()

    cv2.destroyAllWindows()

    print("\nAll cameras disconnected!")
    print("Detection stopped!")
