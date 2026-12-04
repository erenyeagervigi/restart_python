import random
print("Welcome to BlackJack!")
logo = r"""
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |                
      `------'                           |__/           
"""
print(logo)
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
cards_dict= {'user': random.sample(cards, 2), 'dealer': random.sample(cards, 2)}
#cards_dict = {'user': [4, 10], 'dealer': [7, 8]}

total_of_user = sum(cards_dict['user'])
total_of_dealer = sum(cards_dict['dealer'])

print(f"your cards: {cards_dict['user']}, current score: {total_of_user}")
print(f"dealer's cards: {cards_dict['dealer'][0]}")

def winner_declaration():
    print(f"dealers hand: {cards_dict['dealer']} score:{total_of_dealer}")
    print(f"user hand: {cards_dict['user']} score:{total_of_user}")

while True:
    total_of_user = sum(cards_dict['user'])
    total_of_dealer = sum(cards_dict['dealer'])
    if total_of_user == 21:
        winner_declaration()
        print("you win")
        break
    elif total_of_dealer == 21:
        winner_declaration()
        print("you lose")
        break

    game = input("Type 'y' to get another card or type 'n' to end: ")
    if game == 'y':
        reroll = random.choice([n for n in cards])
        if reroll == 11:
            if total_of_user + reroll > 21:
                cards_dict['user'].append(1)
        else:
            cards_dict['user'].append(reroll)
    total_of_user = sum(cards_dict['user'])
    print(f"your cards: {cards_dict['user']}, current score: {total_of_user}")

    if total_of_dealer < 17:
        reroll = random.choice([n for n in cards])
        if reroll == 11:
            if total_of_dealer + reroll > 21:
                cards_dict['dealer'].append(1)
        else:
            cards_dict['dealer'].append(reroll)
    total_of_dealer = sum(cards_dict['dealer'])

    if total_of_user > 21 or total_of_dealer == 21:
        if total_of_dealer == 21:
            print("the dealer has aced")
        winner_declaration()
        print("you lose")
        break

    if total_of_dealer > 21 or total_of_user == 21:
        if total_of_user == 21:
            print("the user has aced")
        winner_declaration()
        print("you win")
        break

    if sum(cards_dict['user']) == sum(cards_dict['dealer']):
        winner_declaration()
        print("Draw")
        break
    if game == "n":
        if total_of_user < 21:
            if total_of_user > total_of_dealer:
                winner_declaration()
                print('you win')
                break
            else:
                winner_declaration()
                print('you lose')
                break
