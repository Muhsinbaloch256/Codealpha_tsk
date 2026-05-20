stocks = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 150,
    "AMAZON": 200,
    
    
}

total_investment = 0

print("=== Stock Portfolio Tracker ===")
print()

stock_name = input("Enter stock name: ").upper()

if stock_name in stocks:

    quantity = int(input("Enter quantity: "))

    price = stocks[stock_name]

    total_investment = price * quantity

    print("Stock:", stock_name)
    print("Price per share:", price)
    print("Quantity:", quantity)
    print("Total Investment Value:", total_investment)

else:
    print("Stock not found.")