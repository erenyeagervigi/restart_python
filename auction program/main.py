print('Welcome to Auction Program')
bidder_list = {}
winner = 0
while True:
    name = str(input('What is your name: '))
    bid_amount_entry = int(input('How much would you like to bid? $: '))
    if bid_amount_entry > 0 and name not in bidder_list:
        bidder_list[name] = bid_amount_entry
    else:
        print('Invalid entry/name')
        continue
    for i in bidder_list:
        highest_value = winner
        if bidder_list[i] > highest_value:
            highest_value = bidder_list[i]
        winner = highest_value
    leave = str(input('Would you like to leave? (y/n): ')).lower()
    if leave == 'y':
        break

for i in bidder_list:
    if bidder_list[i] == winner:
        print(f'{i} has won the auction!')
        break