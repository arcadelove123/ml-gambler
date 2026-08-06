from general_card import Deck
from blackjack_round import blackjack_one_round
import statistics
from blackjack_baselines import ml_gambler

def measure_model(model, rounds, repeats):
    deck = Deck()

    average_list = []
    decision_list = []
    for run in range(repeats):
        total = 0
        for r in range(rounds):
            result, decisions = blackjack_one_round(deck, model)
            total += result
            if decisions:
                decision_list.extend(decisions)
        average_list.append(total / rounds)

    if repeats <= 1:
        return average_list, None, decision_list
    else:
        return average_list, statistics.stdev(average_list), decision_list

average_list, deviation, decision_list = measure_model(ml_gambler, 1000, 3)

print(f"Average result: {sum(average_list) / len(average_list)} with {deviation} deviation.")

#random -0.3367 with 0.0003 deviation, stand -0.1555 with 0.0003 deviation,
#seventeen -0.0592 with 0.0003 deviation, upcard -0.0223 with 0.0001 deviation
#(based on ten millions rounds)