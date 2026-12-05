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

total_resources = {}

def calculate_resources(coffees):
    coffee = 0
    water = 0
    milk = 0
    for i in coffees:
        total_coffee = coffees[i][0]['coffee']
        coffee += total_coffee
        total_water = coffees[i][0]['water']
        water += total_water
        total_milk = coffees[i][0]['milk']
        milk += total_milk

    total_resources['coffee'] = coffee
    total_resources['water'] = water
    total_resources['milk'] = milk

def report(total_resources):
    print('The current resource values')
    print(f"coffee: {total_resources['coffee']}")
    print(f"water: {total_resources['water']}")
    print(f"milk: {total_resources['milk']}")

def espresso():
    print("Here's your espresso")

def latte():
    print("Here's your latte")

def cappuccino():
    print("Here's your cappuccino")

def greet(total_resources):
    user_order = str(input('What would you like? (espresso/latte/cappuccino): ')).lower()
    if user_order == 'report':
        report(total_resources)
    if user_order == 'espresso':
        espresso()
    if user_order == 'latte':
        latte()
    if user_order == 'cappuccino':
        cappuccino()
    if user_order == 'off':
         return False
    return True

is_on = True
while is_on:
    calculate_resources(coffees)
    is_on = greet(total_resources)

