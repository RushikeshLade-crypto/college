n = int(input("Enter N: "))

cards = list(map(int, input("Enter remaining card numbers: ").split()))

expected_sum = n * (n + 1) // 2
actual_sum = sum(cards)

missing_card = expected_sum - actual_sum

print(f"Missing card = {missing_card}")