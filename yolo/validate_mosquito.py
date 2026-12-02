from ultralytics import YOLO

# Load your trained model
model = YOLO(
    r"D:\python\yolo\runs\detect\runs\mosquito_cpu-2\weights\best.pt"
)

# Validate the model
results = model.val(
    data=r"D:\python\yolo\mosquito_one_class\data.yaml",
    split="test",
    imgsz=640,
    batch=2,
    device="cpu"
)

print("\nValidation Results:")
print("Precision:", results.box.mp)
print("Recall:", results.box.mr)
print("mAP50:", results.box.map50)
print("mAP50-95:", results.box.map)