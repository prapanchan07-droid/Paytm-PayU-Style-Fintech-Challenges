LIMIT = 100000  # practice value, not a real bank rule
sent = float(input("Already sent today: "))
amount = float(input("Amount to send: "))
if amount <= 0:
    print("Rejected: amount must be positive")
elif sent + amount > LIMIT:
    print(f"Rejected: only Rs {max(LIMIT - sent, 0):.2f} left today")
else:
    print("Accepted")
