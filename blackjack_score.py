from general_card import Card, Deck

def calculate_hard_score(hand):
    current_score = 0
    for card in hand:
        current_score += card.value

    return current_score

def soft_check(hand):
    for card in hand:
        if card.rank == "Ace" and card.value == 11:
            return True

    return False

def calculate_score(hand):

    current_score = calculate_hard_score(hand)

    while True:
        if current_score > 21:
            for card in hand:
                if card.rank == "Ace" and card.value == 11:
                    card.value = 1
                    current_score -= 10
                    break
            if  soft_check(hand) == False:
                return current_score, False
        else:
            return current_score, soft_check(hand)

def dealer_turn(hand, deck):
    while True:
        score, soft = calculate_score(hand)
        if soft:
            if score > 17:
                return score, hand
            else:
                new_card = deck.draw_card()
                hand.append(new_card)
        else:
            if score > 16:
                return score, hand
            else:
                new_card = deck.draw_card()
                hand.append(new_card)

def judge_winner(player_score, dealer_score):
    if player_score > 21:
        return "dealer"
    elif dealer_score > 21:
        return "player"
    elif player_score > dealer_score:
        return "player"
    elif player_score < dealer_score:
        return "dealer"
    else:
        return "push"


test_deck = Deck()
for i in range(200):
    test_deck.refill_deck()
    score, hand = dealer_turn([test_deck.draw_card(), test_deck.draw_card()], test_deck)
    state = "hard"

    for card in hand:
        if card.rank == "Ace" and card.value == 11:
            state = "soft"

    if score > 21:
        state = "busted"
    
    assert (score >= 17 and score <= 21 and state == "hard") or (score >= 18 and state == "soft") or (score > 21 and state == "busted")


assert judge_winner(20, 18) == "player"
assert judge_winner(18, 20) == "dealer"
assert judge_winner(19, 19) == "push"
assert judge_winner(20, 22) == "player"
assert judge_winner(22, 18) == "dealer"

assert calculate_score([Card("hearts","Ace",11), Card("hearts","Ace",11), Card("hearts","Nine",9)]) == (21, True)
assert calculate_score([Card("hearts","Ace",11), Card("hearts","Ace",11), Card("hearts","Nine",9), Card("hearts","Five",5)]) == (16, False)
assert calculate_score([Card("hearts","Ace",11), Card("hearts","Six",6)]) == (17, True)
assert calculate_score([Card("hearts","Ace",11), Card("hearts","Six",6), Card("hearts","Ten",10)]) == (17, False)
assert calculate_score([Card("hearts","King",10), Card("hearts","Queen",10), Card("hearts","Five",5)]) == (25, False)
assert calculate_score([Card("hearts","Ace",11), Card("hearts","King",10)]) == (21, True)
