
from pathlib import Path
from collections import Counter

folders = ["train", "valid", "test"]
class_names = {
    0: "Aedes",
    1: "Anopheles",
    2: "Culex",
    3: "Non-mosquito"
}

for folder in folders:
    label_dir = Path(folder) / "labels"
    counts = Counter()
    empty_files = 0
    invalid_lines = 0

    for file in label_dir.glob("*.txt"):
        content = file.read_text().strip()

        if not content:
            empty_files += 1
            continue

        for line in content.splitlines():
            parts = line.split()

            try:
                class_id = int(parts[0])
                if len(parts) != 5 or class_id not in class_names:
                    invalid_lines += 1
                    continue
                counts[class_id] += 1
            except (ValueError, IndexError):
                invalid_lines += 1

    print(f"\n{folder.upper()}")
    for class_id, name in class_names.items():
        print(f"{name}: {counts[class_id]} boxes")

    print("Empty label files:", empty_files)
    print("Invalid lines:", invalid_lines)
