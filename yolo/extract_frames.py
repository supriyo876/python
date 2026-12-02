
import cv2
import os

# 1. Input video
video_path = r"D:\python\opencv\videos\mosquito_room_test.mp4"

# 2. Create a new folder
output_folder = r"D:\python\yolo\extracted_images"

os.makedirs(output_folder, exist_ok=True)

# 3. Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Cannot open video!")
    exit()

frame_count = 0

# 4. Extract every frame
while True:

    success, frame = cap.read()

    if not success:
        break

    frame_count += 1

    filename = f"frame_{frame_count:05d}.jpg"

    output_path = os.path.join(output_folder, filename)

    cv2.imwrite(output_path, frame)

# 5. Release video
cap.release()

print("Frame extraction completed!")
print("Total frames extracted:", frame_count)
print("Images saved in:", output_folder)
