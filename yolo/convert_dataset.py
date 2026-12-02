
from pathlib import Path
import shutil

SOURCE = Path("dataset")
DEST = Path("mosquito_one_class")

splits = ["train", "valid", "test"]

# Original classes:
# 0 = Aedes
# 1 = Anopheles
# 2 = Culex
# 3 = Non-mosquito

if DEST.exists():
    print("Destination already exists.")
    print("Rename or delete mosquito_one_class before running again.")
    raise SystemExit

for split in splits:

    image_source = SOURCE / split / "images"
    label_source = SOURCE / split / "labels"

    image_dest = DEST / split / "images"
    label_dest = DEST / split / "labels"

    image_dest.mkdir(parents=True)
    label_dest.mkdir(parents=True)

    # Copy images
    for image in image_source.iterdir():
        if image.is_file():
            shutil.copy2(image, image_dest / image.name)

    converted_boxes = 0
    removed_boxes = 0

    for label_file in label_source.glob("*.txt"):

        output_lines = []

        for line in label_file.read_text().splitlines():

            parts = line.split()

            if not parts:
                continue

            class_id = int(float(parts[0]))

            # Remove non-mosquito annotations
            if class_id == 3:
                removed_boxes += 1
                continue

            if class_id not in (0, 1, 2):
                raise ValueError(
                    f"Unknown class ID in {label_file.name}"
                )

            coordinates = [float(x) for x in parts[1:]]

            # Format A: Standard YOLO detection (5 values total)
            if len(parts) == 5:

                x_center, y_center, width, height = coordinates

            # Format B: YOLO segmentation polygon
            elif len(coordinates) >= 6 and len(coordinates) % 2 == 0:

                xs = coordinates[0::2]
                ys = coordinates[1::2]

                x_min = min(xs)
                x_max = max(xs)
                y_min = min(ys)
                y_max = max(ys)

                x_center = (x_min + x_max) / 2
                y_center = (y_min + y_max) / 2

                width = x_max - x_min
                height = y_max - y_min

            else:
                raise ValueError(
                    f"Unsupported annotation in {label_file.name}: {line}"
                )

            # Validate bounding box values
            if not all(0 <= value <= 1 for value in
                       [x_center, y_center, width, height]):
                raise ValueError(
                    f"Invalid box coordinates in {label_file.name}"
                )

            # Convert every mosquito to class 0
            output_lines.append(
                f"0 {x_center:.6f} {y_center:.6f} "
                f"{width:.6f} {height:.6f}"
            )

            converted_boxes += 1

        # Write converted labels, including empty files
        output_file = label_dest / label_file.name
        output_file.write_text("\n".join(output_lines))

    print(f"\n{split.upper()}")
    print("Converted mosquito boxes:", converted_boxes)
    print("Removed non-mosquito boxes:", removed_boxes)

# Create data.yaml
yaml_content = """path: .
train: train/images
val: valid/images
test: test/images

nc: 1
names: ['mosquito']
"""

(DEST / "data.yaml").write_text(yaml_content)

print("\nDataset conversion completed!")
print("New dataset location:", DEST.resolve())
