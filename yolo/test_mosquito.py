
from ultralytics import YOLO
import cv2

# Load your trained model
model = YOLO(
    r"D:\python\yolo\runs\detect\runs\mosquito_cpu-2\weights\best.pt"
)

# Change this to your own mosquito image
image_path = r"D:\python\yolo\mos_image.png"

# Perform detection
results = model.predict(
    source=image_path,
    conf=0.10, #Important: Lower confidence can increase detections, but it can also introduce false positives. We will compare the results rather than automatically choosing the lowest threshold.
    imgsz=640,
    device="cpu"
)

# Draw bounding boxes
annotated_image = results[0].plot()

# Display the result
cv2.imshow("Mosquito Detection", annotated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Print detection count
print("Mosquitoes detected:", len(results[0].boxes))
