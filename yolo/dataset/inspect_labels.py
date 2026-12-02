from pathlib import Path

folders = ["train", "valid", "test"]

for folder in folders:
    label_dir = Path(folder) / "labels"

    print(f"\n========== {folder.upper()} ==========")

    shown = 0

    for file in label_dir.glob("*.txt"):
        lines = file.read_text().splitlines()

        for line_number, line in enumerate(lines, start=1):
            parts = line.split()

            # Normal YOLO detection labels have exactly 5 values
            if len(parts) != 5:
                print(f"\nFile: {file.name}")
                print(f"Line: {line_number}")
                print(f"Number of values: {len(parts)}")
                print(f"Content: {line[:250]}")

                shown += 1

                if shown >= 5:
                    break

        if shown >= 5:
            break

    if shown == 0:
        print("No lines with an unexpected number of values found.")