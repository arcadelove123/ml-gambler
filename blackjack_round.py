from blackjack_score import calculate_score, dealer_turn, judge_winner

def vprint(output, verbose):
    if verbose:
        print(output)

def blackjack_one_round(deck, playing_model, verbose=False):

    deck.refill_deck()

    player_hand = []
    dealer_hand = []

    initial_1 = deck.draw_card()
    initial_2 = deck.draw_card()

    up_card = deck.draw_card()
    hole_card = deck.draw_card()

    player_hand.append(initial_1)
    player_hand.append(initial_2)

    dealer_hand.append(up_card)
    dealer_hand.append(hole_card)

    vprint("New round", verbose)
    vprint(f"You have {initial_1} and {initial_2}", verbose)
    vprint(f"Dealer has {up_card}.", verbose)

    player_score, soft = calculate_score(player_hand)
    dealer_score = calculate_score(dealer_hand)[0]

    if player_score == 21 and dealer_score == 21:
        vprint("It's a push.", verbose)
        return 0
    elif player_score == 21:
        vprint("Blackjack! You win.", verbose)
        return 1.5
    elif dealer_score == 21:
        vprint(f"Dealer has {hole_card} as hole card.", verbose)
        vprint("Dealer has blackjack. Dealer wins.", verbose)
        return -1

    if soft:
        vprint(f"Your current score is {player_score} or {player_score - 10}.", verbose)
    else:
        vprint(f"Your current score is {player_score}.", verbose)

    while True:
        action = playing_model(player_score, soft, up_card.value)

        if action == "Hit":
            new_card = deck.draw_card()
            vprint(f"You drew {new_card}", verbose)
            player_hand.append(new_card)
            player_score, soft = calculate_score(player_hand)

            if player_score > 21:
                vprint("You are busted!", verbose)
                vprint("Dealer wins.", verbose)
                return -1

            if soft:
                vprint(f"Your current score is {player_score} or {player_score - 10}.", verbose)
            else:
                vprint(f"Your current score is {player_score}.", verbose)

        elif action == "Stand":
            vprint(f"Your final score is {player_score}.", verbose)
            break

    vprint("Dealer's turn", verbose)
    dealer_score, dealer_hand = dealer_turn(dealer_hand, deck)

    dealer_drawn_cards = dealer_hand[2:]

    vprint(f"Dealer had {hole_card}", verbose)

    for card in dealer_drawn_cards:
        vprint(f"Dealer draw {card}.", verbose)

    if dealer_score > 21:
        vprint("Dealer is busted.", verbose)
        vprint("Player wins.", verbose)
        return 1

    vprint(f"Dealer's final score is {dealer_score}", verbose)

    winner = judge_winner(player_score, dealer_score)

    if winner == "dealer":
        vprint("Dealer wins.", verbose)
        return -1
    elif winner == "player":
        vprint("Player wins.", verbose)
        return 1
    else:
        vprint("It's a push", verbose)
        return 0
