import random
from blackjack_model import predict_action

def always_stand(score, soft, upcard_score):
    return "Stand"

def random_decision(score, soft, upcard_score):
    return random.choice(["Hit", "Stand"])

def seventeen_stop(score, soft, upcard_score):
    if soft:
        if score > 17:
            return "Stand"
        else:
            return "Hit"
    else:
        if score > 16:
            return "Stand"
        else:
            return "Hit"

def see_upcard(score, soft, upcard_score):
    if soft:
        if upcard_score <= 6:
            if score >= 18:
                return "Stand"
            else:
                return "Hit"
        else:
            if score >= 19:
                return "Stand"
            elif score == 18:
                if upcard_score < 9:
                    return "Stand"
                else:
                    return "Hit"
            else:
                return "Hit"
    else:
        if upcard_score <= 6:
            if score >= 13:
                return "Stand"
            elif score == 12:
                if upcard_score < 4:
                    return "Hit"
                else:
                    return "Stand"
            else:
                return "Hit"
        else:
            if score >= 17:
                return "Stand"
            else:
                return "Hit"

def human_decision(score, soft, upcard_score):
    while True:
        action = input("Do you want to Hit or Stand? ")
        if action in ["Hit", "Stand"]:
            return action
        else:
            print("Invalid input. Please enter 'Hit' or 'Stand'.")

def ml_gambler(score, soft, upcard_score):
    return predict_action(score, soft, upcard_score)