count, total, largest = 0, 0.0, 0.0
while True:
    text = input("Amount (or done): ").strip().lower()
    if text == "done":
        break
    try:
        value = float(text)
    except ValueError:
        print("Enter a number or done")
        continue
    if value <= 0:
        print("Amount must be positive")
        continue
    count += 1
    total += value
    largest = max(largest, value)
print(f"Count: {count}, Total: {total:.2f}, Largest: {largest:.2f}")
