import csv
from blackjack_baseline_measure import measure_model
from blackjack_baselines import always_stand, seventeen_stop, see_upcard
from pathlib import Path

def round_data_save(model, round, index, folder_path="csv_files"):
    headers = ["round_id", "score", "soft", "up_card", "action", "result"]

    _, _, data = measure_model(model, round, 3)

    target_path = Path(folder_path)

    if not target_path.is_absolute():
        output_dir = Path(__file__).resolve().parent / target_path
    else:
        output_dir = target_path

    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / f"blackjack_data_{index}.csv"

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)

    return file_path
