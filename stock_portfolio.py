
portfolio = []

def add_stock():
    name = input("Enter stock name: ")

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter purchase price per share: "))

        if quantity <= 0 or price <= 0:
            print("Quantity and price must be greater than zero.")
            return

        stock = {
            "name": name,
            "quantity": quantity,
            "price": price
        }

        portfolio.append(stock)
        print("Stock added successfully!")

    except ValueError:
        print("Please enter valid numbers.")


def view_portfolio():
    if len(portfolio) == 0:
        print("Your portfolio is empty.")
        return

    total_investment = 0

    print("\n----- STOCK PORTFOLIO -----")

    for stock in portfolio:
        investment = stock["quantity"] * stock["price"]
        total_investment += investment

        print("Stock Name:", stock["name"])
        print("Quantity:", stock["quantity"])
        print("Purchase Price:", stock["price"])
        print("Investment:", investment)
        print("--------------------------")

    print("Total Investment:", total_investment)


def calculate_profit_loss():
    if len(portfolio) == 0:
        print("Your portfolio is empty.")
        return

    total_investment = 0
    total_current_value = 0

    for stock in portfolio:
        investment = stock["quantity"] * stock["price"]

        try:
            current_price = float(
                input("Enter current price of " + stock["name"] + ": ")
            )

            if current_price < 0:
                print("Price cannot be negative.")
                return

        except ValueError:
            print("Please enter a valid price.")
            return

        current_value = stock["quantity"] * current_price

        total_investment += investment
        total_current_value += current_value

    profit_loss = total_current_value - total_investment

    print("\nTotal Investment:", total_investment)
    print("Current Portfolio Value:", total_current_value)

    if profit_loss > 0:
        print("Profit:", profit_loss)
    elif profit_loss < 0:
        print("Loss:", abs(profit_loss))
    else:
        print("No Profit No Loss")


while True:
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Calculate Profit or Loss")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_stock()

    elif choice == "2":
        view_portfolio()

    elif choice == "3":
        calculate_profit_loss()

    elif choice == "4":
        print("Thank you for using Stock Portfolio Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
