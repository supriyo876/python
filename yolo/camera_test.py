
import cv2

# Connect to USB webcam
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not camera.isOpened():
    print("ERROR: Camera not found!")
    exit()

# ==================================
# CAMERA QUALITY SETTINGS
# ==================================

# Resolution
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Image quality settings
camera.set(cv2.CAP_PROP_BRIGHTNESS, 150)
camera.set(cv2.CAP_PROP_CONTRAST, 50)
camera.set(cv2.CAP_PROP_SATURATION, 60)
camera.set(cv2.CAP_PROP_SHARPNESS, 150)

# Autofocus (if supported)
camera.set(cv2.CAP_PROP_AUTOFOCUS, 1)

print("USB Camera connected successfully!")

# Show actual camera resolution
width = camera.get(cv2.CAP_PROP_FRAME_WIDTH)
height = camera.get(cv2.CAP_PROP_FRAME_HEIGHT)

print(f"Camera Resolution: {int(width)} x {int(height)}")

while True:
    success, frame = camera.read()

    if not success:
        print("Cannot read camera")
        break

    cv2.imshow("Improved USB Webcam", frame)

    # Press Q to close
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
