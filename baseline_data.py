import csv
import pandas as pd
from blackjack_baseline_measure import measure_model
from blackjack_baselines import always_stand, random_decision, seventeen_stop, see_upcard

def round_data_save(model, round, repeat):
    headers = ["round_id", "score", "soft", "up_card", "action", "result"]

    _, _, data = measure_model(model, round, repeat)

    with open("blackjack_data.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)

round_data_save(see_upcard, 2, 3)

df = pd.read_csv("blackjack_data.csv")
print(df["round_id"].nunique())
