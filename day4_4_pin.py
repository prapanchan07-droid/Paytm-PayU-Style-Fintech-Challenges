PIN = "1234"  # made-up practice PIN
for attempt in range(1, 4):
    if input(f"PIN (attempt {attempt}/3): ") == PIN:
        print("Unlocked")
        break
    print("Wrong PIN")
else:
    print("Account locked")
