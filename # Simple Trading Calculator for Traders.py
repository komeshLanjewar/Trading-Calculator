# Simple Trading Calculator for Traders

def trading_calculator():
    print("📊 Trading Calculator")
    print("----------------------")

    entry_price = float(input("Enter Entry Price: "))
    stop_loss = float(input("Enter Stop Loss: "))
    target_price = float(input("Enter Target Price: "))
    capital = float(input("Enter Total Capital: "))
    risk_percent = float(input("Enter Risk Percentage (e.g., 1 for 1%): "))

    # Calculations
    risk_amount = capital * (risk_percent / 100)
    risk_per_unit = abs(entry_price - stop_loss)
    quantity = risk_amount / risk_per_unit
    reward_per_unit = abs(target_price - entry_price)
    reward = reward_per_unit * quantity
    risk_reward_ratio = reward_per_unit / risk_per_unit

    print("\n📈 Calculation Results:")
    print(f"Position Size (Quantity): {quantity:.2f} units")
    print(f"Risk Amount: ₹{risk_amount:.2f}")

    print(f"Potential Reward: ₹{reward:.2f}")
    print(f"Risk/Reward Ratio: {risk_reward_ratio:.2f}")

# Run calculator
if __name__ == "__main__":
    trading_calculator()
