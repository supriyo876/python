
from pathlib import Path

DATASET = Path("mosquito_one_class")
splits = ["train", "valid", "test"]

image_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

for split in splits:

    image_dir = DATASET / split / "images"
    label_dir = DATASET / split / "labels"

    images = {
        p.stem for p in image_dir.iterdir()
        if p.suffix.lower() in image_extensions
    }

    labels = {p.stem for p in label_dir.glob("*.txt")}

    total_boxes = 0
    empty_labels = 0
    invalid_lines = 0

    for file in label_dir.glob("*.txt"):

        lines = file.read_text().splitlines()

        if not lines:
            empty_labels += 1

        for line in lines:
            parts = line.split()

            if len(parts) != 5:
                invalid_lines += 1
                continue

            try:
                class_id = int(parts[0])
                x, y, w, h = map(float, parts[1:])

                if class_id != 0:
                    invalid_lines += 1
                    continue

                if not (0 <= x <= 1 and 0 <= y <= 1):
                    invalid_lines += 1
                    continue

                if not (0 < w <= 1 and 0 < h <= 1):
                    invalid_lines += 1
                    continue

                total_boxes += 1

            except ValueError:
                invalid_lines += 1

    missing_labels = images - labels
    missing_images = labels - images

    print(f"\n========== {split.upper()} ==========")
    print("Images:", len(images))
    print("Label files:", len(labels))
    print("Mosquito boxes:", total_boxes)
    print("Empty label files:", empty_labels)
    print("Invalid annotations:", invalid_lines)
    print("Images without labels:", len(missing_labels))
    print("Labels without images:", len(missing_images))
