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
#cards_dict= {'user': random.sample(cards, 2), 'dealer': random.sample(cards, 2)}
cards_dict = {'user': [4, 10], 'dealer': [7, 8]}

total_of_user = sum(cards_dict['user'])
total_of_dealer = sum(cards_dict['dealer'])

print(f"your cards: {cards_dict['user']}, current score: {total_of_user}")
print(f"dealer's cards: {cards_dict['dealer'][0]}")

game = input("Type 'y' to get another card or type 'n' to end: ")
if game == 'y':
    reroll = random.choice([n for n in range(1, 11) if n not in cards_dict['user']])
    cards_dict['user'].append(reroll)
total_of_user = sum(cards_dict['user'])
print(f"your cards: {cards_dict['user']}, current score: {total_of_user}")