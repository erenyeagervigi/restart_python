# requrired resources to make coffee
coffees = {
    'espresso': [
        {
            'coffee': 18,
            'water': 50,
            'milk': 0,
        }
    ],
    'latte': [
        {
            'coffee': 24,
            'water': 200,
            'milk': 150,
        }
    ],
    'cappuccino': [
        {
            'coffee': 24,
            'water': 250,
            'milk': 100,
        }
    ]
}

#total resources of the coffee
total_resources = {
    'coffee': 100,
    'water': 500,
    'milk': 300,
    'money': 0,
}

#prices of each coffee
coffee_prices = {
    'espresso': 150,
    'latte': 100,
    'cappuccino': 130,
}

#this block calculates the total number of coffee and updates it
def calculate_resources(coffees):
    coffee = 0
    water = 0
    milk = 0

    for i in total_resources:
        coffee += total_resources[i]
        water += total_resources[i]
        milk += total_resources[i]

#this block displays the available report from total_resources
def report(total_resources):
    print('The current resource values')
    print(f"coffee: {total_resources['coffee']}g")
    print(f"water: {total_resources['water']}ml")
    print(f"milk: {total_resources['milk']}ml")
    print(f'money {total_resources["money"]}rs')

#this block calculates the resources according the user demanded coffee
def calculate(user_order,coffees,total_resources,coffee_prices):
    #the required resources and the available resources are initialized
    coffee = 0
    milk = 0
    water = 0
    required_coffee = 0
    required_milk = 0
    required_water = 0

    #the initialized resources are updated using a for loop
    for i in total_resources:
        if i == "coffee":
            coffee += total_resources[i]
            required_coffee += coffees[user_order][0][i]
        if i == 'water':
            water += total_resources[i]
            required_water += coffees[user_order][0][i]
        if i == 'milk':
            milk += total_resources[i]
            required_milk += coffees[user_order][0][i]


    #the resources are checked against available resources once all the resources are satisfied the available resources
    #are removed from the total_resources
    if coffee >= required_coffee:
        if milk >= required_milk:
            if water >= required_water:

                # implementation of transaction block
                isTrue = transaction(user_order, coffee_prices, total_resources)
                if isTrue:
                    remove_from_inventory_coffee = coffee - required_coffee
                    total_resources['coffee'] = remove_from_inventory_coffee

                    remove_from_inventory_milk = milk - required_milk
                    total_resources['milk'] = remove_from_inventory_milk

                    remove_from_inventory_water = water - required_water
                    total_resources['water'] = remove_from_inventory_water
                    order(user_order)
            else:
                print("Sorry, you don't have enough water")
        else:
            print("Sorry, you don't have enough milk")
    else:
        print("Sorry, you don't have enough coffee")


#this block takes the user ordered coffee and displays it
def order(user_order):
    print(f"Here's your {user_order}")
    print('enjoy')

#transaction block verifies whether the user has payed for the coffee and returns a boolean
def transaction(user_order, coffee_prices, total_resources):
    price = coffee_prices[user_order]
    print(f"the price of {user_order} is {price}rs")
    hundred = 100
    fifties = 50
    tens = 10
    amount_of_hundreds = int(input("How many hundreds: "))
    amount_of_fifties = int(input("How many fifties: "))
    amount_of_tens = int(input("How many tens: "))
    total_sum = (hundred * amount_of_hundreds) + (fifties * amount_of_fifties) + (tens * amount_of_tens)
    if total_sum == price:
        print("Transaction Completed")
        total_resources['money'] = total_resources['money'] + price
    elif total_sum > price:
        print("Transaction Completed")
        total_resources['money'] = total_resources['money'] + price
        change = total_sum - price
        print(f"Here's your change: {change}rs")
    else:
        print("Invalid Transaction")
        total_resources['money'] = total_resources['money'] - total_sum
        print(f"Here's your refund {total_sum}rs ")
        return False
    return True


#this block interacts with user to get the ordered coffee of user and initializes the block required to complete the task
def greet(total_resources):
    user_order = str(input('What would you like? (espresso/latte/cappuccino): ')).lower()
    if user_order == 'report':
        report(total_resources)
    if user_order == 'espresso':
        calculate(user_order,coffees,total_resources,coffee_prices)
    if user_order == 'latte':
        calculate(user_order,coffees,total_resources,coffee_prices)
    if user_order == 'cappuccino':
        calculate(user_order,coffees,total_resources,coffee_prices)
    if user_order == 'off':
        print('Thanks for your time!')
        return False
    return True

is_on = True
while is_on:
    calculate_resources(coffees)
    is_on = greet(total_resources)

# for i in coffee_prices:
#     if i == 'latte':
#         print(coffee_prices[i])

# isTrue = transaction(user_order='espresso',coffee_prices=coffee_prices,total_resources=total_resources)
# print(isTr)
