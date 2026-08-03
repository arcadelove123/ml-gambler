from general_card import Deck
from blackjack_round import blackjack_one_round
import statistics
from blackjack_baselines import see_upcard

def measure_model(model, rounds, repeats):
    deck = Deck()

    average_list = []
    for run in range(repeats):
        total = 0
        for r in range(rounds):
            total += blackjack_one_round(deck, model)
        average_list.append(total / rounds)

    if repeats <= 1:
        return average_list, None
    else:
        return average_list, statistics.stdev(average_list)

#random -0.3367 with 0.0003 deviation, stand -0.1555 with 0.0003 deviation,
#seventeen -0.0592 with 0.0003 deviation, upcard -0.0223 with 0.0001 deviation
#(based on ten millions rounds)