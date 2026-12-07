from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
while True:
    user_input = input(f"What would you like? ({menu.get_items()}): ")
    if user_input == "report":
        coffee_maker.report()
        money_machine.report()
    elif user_input == "off":
        break
    else:
        user_drink = menu.find_drink(user_input)
        print(f'cost of the drink is : {user_drink.cost}')
        isPay = money_machine.make_payment(user_drink.cost)
        if isPay:
            is_sufficient = coffee_maker.is_resource_sufficient(user_drink)
            if is_sufficient:
                coffee_maker.make_coffee(user_drink)

