amount = float(input("Amount: "))
if amount >= 2000:
    rate = 0.05
elif amount >= 500:
    rate = 0.02
else:
    rate = 0
print(f"Cashback: Rs {min(amount * rate, 200):.2f}")
