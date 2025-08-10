import data

def print_report():
    for item in data.resources:
        print(f"{item}: {data.resources[item]}")

def check_resources(beverage):
    ingred = data.MENU[beverage]["ingredients"]
    for item in ingred:
        if data.resources[item] < ingred[item]:
            return item
    return ""

def process_coins():
    print("Please insert coins.")
    qtrs = int(input("How many quarters? "))
    dimes = int(input("How many dimes? "))
    nickles = int(input("How many nickles? "))
    pennies = int(input("How many pennies? "))
    return (qtrs*0.25) + (dimes*0.1) + (nickles*0.05) + (pennies*0.01)



def handle_order(beverage):
    if beverage in data.MENU:
        not_sufficient_item = check_resources(beverage)
        if not_sufficient_item != "":
            print(f"Sorry there is not enough {not_sufficient_item}")
        else:
            total_coins = process_coins()
            if total_coins < data.MENU[beverage]["cost"]:
                print("Sorry that's not enough money. Money refunded.")
            else:
                make_coffee(beverage, total_coins)

#Make coffee
def make_coffee(beverage, total_coins):
    # Decrease ingredients from resources
    for item in data.MENU[beverage]["ingredients"]:
        data.resources[item]-=data.MENU[beverage]["ingredients"][item]
    # Add profit to resources
    cost = data.MENU[beverage]["cost"]
    data.resources["money"]+=cost
    # Return remaining change
    remaining = total_coins - cost
    print(f"Here is ${round(remaining, 2)} dollars in change.")
    print(f"Here is your {beverage}. Enjoy!")

def handle_prompt(prompt):
    if prompt == "off":
        print("Machine will be turned off for maintenance")
        exit(0)
    elif prompt == "report":
        print_report()
    else:
        beverage = prompt
        handle_order(beverage)

def coffe_machine():
    while True:
        prmpt = input("What would you like? (espresso/latte/cappuccino): ")
        handle_prompt(prmpt)

coffe_machine()