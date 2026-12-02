from ultralytics import YOLO

# Load the last checkpoint
model = YOLO(
    "runs/detect/runs/mosquito_cpu-2/weights/last.pt"
)

# Resume training
model.train(resume=True)