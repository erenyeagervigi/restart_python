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

total_resources = {
    'coffee': 100,
    'water': 500,
    'milk': 300,
}

def calculate_resources(coffees):
    coffee = 0
    water = 0
    milk = 0
    # for i in coffees:
    #     total_coffee = coffees[i][0]['coffee']
    #     coffee += total_coffee
    #     total_water = coffees[i][0]['water']
    #     water += total_water
    #     total_milk = coffees[i][0]['milk']
    #     milk += total_milk

    for i in total_resources:
        coffee += total_resources[i]
        water += total_resources[i]
        milk += total_resources[i]

def report(total_resources):
    print('The current resource values')
    print(f"coffee: {total_resources['coffee']}g")
    print(f"water: {total_resources['water']}ml")
    print(f"milk: {total_resources['milk']}ml")

def espresso():
    print("Here's your espresso")

def latte():
    print("Here's your latte")

def cappuccino():
    print("Here's your cappuccino")

def calculate(user_order,coffees,total_resources):
    coffee = 0
    milk = 0
    water = 0
    required_coffee = 0
    required_milk = 0
    required_water = 0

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


    if coffee > required_coffee:
        if required_milk < milk:
            if required_water < water:
                order(user_order)
            else:
                print("Sorry, you don't have enough water")
        else:
            print("Sorry, you don't have enough milk")
    else:
        print("Sorry, you don't have enough coffee")



def order(user_order):
    print(f"Here's your {user_order}")
    print('enjoy')

def greet(total_resources):
    user_order = str(input('What would you like? (espresso/latte/cappuccino): ')).lower()
    if user_order == 'report':
        report(total_resources)
    if user_order == 'espresso':
        calculate(user_order,coffees,total_resources)
    if user_order == 'latte':
        latte()
    if user_order == 'cappuccino':
        cappuccino()
    if user_order == 'off':
        print('Thanks for your time!')
        return False
    return True

is_on = True
while is_on:
    calculate_resources(coffees)
    is_on = greet(total_resources)

# calculate_resources(coffees)
# available_inventory = 0
# inventory = 0
# for i in total_resources:
#     if i == "coffee":
#         print(total_resources[i])
#         print(coffees['espresso'][0][i])
    # inventory += coffees['espresso'][0][i]
# print(f'You have {available_inventory} espressos')
# for i in coffees:
#     if i == 'espresso':
#         print(coffees[i])