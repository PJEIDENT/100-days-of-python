# Coffee Machine Project by PJ Eident
# Simulates a coffee machine that takes orders, processes coins, and manages resources.

import data

# Load menu, coin values, and machine resources from data module
MENU = data.MENU
COINS = data.COINS
resources = data.resources

# Displays current resource levels and total profit earned by the machine.
def report(resources, profit):
    for key, value in resources.items():
        print(f"{key}: {value}")
    print(f"profit: ${profit}")


# Compares the ingredients needed for the chosen drink against what the machine has.
# Returns True if all ingredients are available, False if any are short.
def check_resources(resources, MENU, user_input):
    enough = True
    for key, value in MENU[user_input]["ingredients"].items():
        if value > resources[key]:
            print(f"Sorry there is not enough {key}")
            enough = False
    return enough


# Asks the user to insert each coin type and calculates the total amount inserted.
def add_funds(COINS, money):
    print("Please insert coins")
    for key, value in COINS.items():
        amount = int(input(f"How many {key}?: "))
        money = money + (value * amount)
    return money


def main():
    profit = 0.0
    machine_on = True
    money = 0.0

    # Main loop - keeps the machine running until user types "off"
    while machine_on == True:
        user_input = input("What would you like? (espresso/latte/cappuccino): ")

        # Turn off the machine
        if user_input == "off":
            machine_on = False

        # Print current resources and profit
        elif user_input == "report":
            report(resources, profit)

        # Handle invalid drink choices
        elif user_input not in MENU:
            print("Sorry, that's not available.")

        # Process a valid drink order
        else:
            # Step 1: Check if the machine has enough ingredients
            enough_resources = check_resources(resources, MENU, user_input)
            if enough_resources == True:
                # Step 2: Collect coins from the user
                money = add_funds(COINS, money)

                # Step 3: Check if the payment covers the drink cost
                if money >= MENU[user_input]["cost"]:
                    # Deduct ingredients from the machine's resources
                    for key in resources:
                        resources[key] = resources[key] - MENU[user_input]["ingredients"][key]
                    # Calculate change and update profit
                    money = money - MENU[user_input]["cost"]
                    print(f"Here is your {user_input}. Enjoy!")
                    print(f"Change: ${money}")
                    profit = profit + MENU[user_input]["cost"]
                    money = 0.0
                else:
                    # Refund if the user didn't insert enough money
                    print(f"Insufficient funds. Returning ${money}")
                    money = 0.0

main()
