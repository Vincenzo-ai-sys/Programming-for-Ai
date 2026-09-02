usd = float(input("Enter amount in USD: "))
exchange_rate = float(input("Enter exchange rate (local currency per USD): "))

local_amount = usd * exchange_rate

print(f"Converted amount: {local_amount:.2f}")