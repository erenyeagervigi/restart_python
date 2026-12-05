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

def report(coffees):
    print('The current resource values')
    water = 0
    milk = 0
    coffee = 0
    for i in coffees:
        total_coffee = coffees[i][0]['coffee']
        coffee += total_coffee
        total_water = coffees[i][0]['water']
        water += total_water
        total_milk = coffees[i][0]['milk']
        milk += total_milk
    print(f"coffee: {coffee}")
    print(f"water: {water}")
    print(f"milk: {milk}")

def espresso():
    print("Here's your espresso")

def latte():
    print("Here's your latte")

def cappuccino():
    print("Here's your cappuccino")

def greet(coffees):
    user_order = str(input('What would you like? (espresso/latte/cappuccino): ')).lower()
    if user_order == 'report':
        report(coffees)
    if user_order == 'espresso':
        espresso()
    if user_order == 'latte':
        latte()
    if user_order == 'cappuccino':
        cappuccino()
    if user_order == 'off':
         return False
    return True

# is_on = True
# while is_on:
#    is_on = greet(coffees)

for i in coffees:
    if i == 'espresso':
        print(coffees[i][0]['coffee'])
        coffee = coffees[i][0]['coffee']
