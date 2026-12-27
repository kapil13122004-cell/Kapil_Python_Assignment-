# Real-time Stock Price Alert Filter
# Sample price ticks are used; enter alert thresholds at runtime.

price_ticks = [
    ("RELIANCE", 1420.50, 3.6),
    ("TCS", 3890.00, 1.2),
    ("INFY", 1485.75, -2.4),
    ("HDFCBANK", 620.25, 4.1),
    ("ITC", 455.80, -0.8)
]

rules = []
rule_count = int(input("How many alert rules do you want to create? "))

for index in range(rule_count):
    print("\nRule", index + 1)
    rule_type = input("Rule type (change_gt / price_lt): ").strip().lower()
    threshold = float(input("Enter threshold: "))

    if rule_type == "change_gt":
        rules.append((f"Change > {threshold}%", lambda tick, t=threshold: tick[2] > t))
    elif rule_type == "price_lt":
        rules.append((f"Price < Rs. {threshold}", lambda tick, t=threshold: tick[1] < t))
    else:
        print("Unknown rule; skipped.")

for description, predicate in rules:
    matches = list(filter(predicate, price_ticks))
    print("\nALERT:", description)
    if matches:
        formatted = list(map(
            lambda tick: f"{tick[0]}: Rs. {tick[1]:.2f} ({tick[2]:+.2f}%)",
            matches
        ))
        for item in formatted:
            print(item)
    else:
        print("No stocks match this rule.")
