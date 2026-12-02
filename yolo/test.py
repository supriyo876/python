#.\.venv\Scripts\Activate.ps1
#for activating the virtual environment


from ultralytics import YOLO
import cv2

model = YOLO("yolo26n.pt")

results = model.predict(
    source=r"D:\photos\shitakundo\20250107_131242.jpg",
    show=False,
    conf=0.25
)

# Draw bounding boxes
image = results[0].plot()

# Resize to width=700, height=600
resized_image = cv2.resize(image, (800, 700))

# Display the resized image
cv2.imshow("YOLO Detection", resized_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
