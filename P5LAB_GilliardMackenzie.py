# Mackenzie Gilliard
# 12/04/2026
# P5LAB
# This program simulates a self-checkout machine. It generates
# a random amount owed, accepts cash from the user, calculates
# change, and displays the number of dollars, quarters, dimes,
# nickels, and pennies needed.

import random

# Function to disperse change
def disperse_change(change):

    # Convert to cents
    change = round(change * 100)

    dollars = change // 100
    change %= 100

    quarters = change // 25
    change %= 25

    dimes = change // 10
    change %= 10

    nickels = change // 5
    change %= 5

    pennies = change

    print("\nChange is:")

    if dollars > 0:
        print(dollars, "Dollar(s)")
    if quarters > 0:
        print(quarters, "Quarter(s)")
    if dimes > 0:
        print(dimes, "Dime(s)")
    if nickels > 0:
        print(nickels, "Nickel(s)")
    if pennies > 0:
        print(pennies, "Pennie(s)")

    if change == 0 and dollars == 0 and quarters == 0 and dimes == 0 and nickels == 0 and pennies == 0:
        print("No change")


# Main function
def main():

    # Generate random amount owed
    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f"You owe: ${amount_owed}")

    # Get cash amount from customer
    cash = float(input("How much cash will you put in the self-checkout? $"))

    # Calculate change
    change = cash - amount_owed

    print(f"Change owed: ${change:.2f}")

    # Display change breakdown
    disperse_change(change)


# Call main function
main()
