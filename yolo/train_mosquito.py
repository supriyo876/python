
from ultralytics import YOLO
from pathlib import Path

# Dataset configuration
DATASET = Path("mosquito_one_class/data.yaml")

# Load a lightweight pretrained YOLO model
model = YOLO("yolo11n.pt")

# Start training
results = model.train(
    data=str(DATASET.resolve()),

    epochs=20,
    imgsz=640,
    batch=2,

    device="cpu",
    workers=0,
    cache=False,

    patience=7,

    project="runs",
    name="mosquito_cpu",

    plots=True,
    save=True
)

print("\nTraining completed!")
print("Best model: runs/detect/mosquito_cpu/weights/best.pt")
