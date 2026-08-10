from baseline_data import round_data_save
from blackjack_model import train_model, predict_action, decay_e, zero_e, restore_e
from blackjack_baseline_measure import measure_model
from blackjack_baselines import ml_gambler
from datetime import datetime
import pandas as pd
from pathlib import Path

def print_results(model, round):
    for score in range(4, 22):
        print(score, " ".join(predict_action(score, 0, up)[0] for up in range(2, 12)))

    average_list, deviation, _ = measure_model(model, round, 3)

    print(f"Average result: {sum(average_list) / len(average_list)} with {deviation} deviation.")


def reinforcement_learning(repeat):
    now = datetime.now()
    csv_dir = Path(__file__).resolve().parent / "csv_files"
    csv_dir.mkdir(parents=True, exist_ok=True)
    file_name = csv_dir / "blackjack_data.csv"
    for i in range(repeat):
        train_model(file_name)
        file_name = round_data_save(ml_gambler, 100000, i)
        previous_e = zero_e()
        print_results(ml_gambler, 100000)
        restore_e(previous_e)
        decay_e()

    time_elapsed = datetime.now() - now
    print(f"Time elapsed: {time_elapsed}")

reinforcement_learning(10)


print("Coverages: ")

for i in range(10):
    file_name = Path(__file__).resolve().parent / "csv_files" / f"blackjack_data_{i}.csv"
    df = pd.read_csv(file_name)
    print(f"File {i} has {df.groupby(['score','soft','up_card','action']).ngroups} unique combinations.")