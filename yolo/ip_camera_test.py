
import cv2

# Replace this with your camera's actual RTSP URL
ip_camera_url = "rtsp://admin:a123456789@192.168.1.100:554/cam/realmonitor?channel=1&subtype=0&unicast=true&proto=Onvif"

# Connect to IP camera
camera = cv2.VideoCapture(ip_camera_url, cv2.CAP_FFMPEG)

if not camera.isOpened():
    print("ERROR: Cannot connect to IP camera!")
    exit()

print("IP Camera connected successfully!")
print("Press Q to exit.")

while True:

    success, frame = camera.read()

    if not success:
        print("Cannot receive video!")
        break

    cv2.imshow("IP Camera Live Video", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

print("IP Camera disconnected.")
