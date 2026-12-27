# Sales Data Aggregator for a Retail Chain

from functools import reduce

branch_names = ["Pune", "Mumbai", "Nashik"]
branch_sales = [
    [120000, 135000, 98000, 150000],
    [110000, 125000, 105000, 142000],
    [90000, 115000, 100000, 130000]
]

day_count = min(len(sales) for sales in branch_sales)
day_totals = list(map(sum, zip(*[sales[:day_count] for sales in branch_sales])))
monthly_total = reduce(lambda total, sale: total + sale, day_totals, 0)
maximum_day_sale = reduce(lambda a, b: a if a > b else b, day_totals)
target = float(input("Enter daily sales target (Rs.): "))

below_target_days = list(filter(lambda sale: sale < target, day_totals))
branch_totals = list(map(sum, branch_sales))
ranked_branches = sorted(
    zip(branch_names, branch_totals),
    key=lambda record: record[1],
    reverse=True
)

print("\nDAY-WISE CONSOLIDATED SALES")
for day, total in enumerate(day_totals, start=1):
    print("Day", day, "- Rs.", total)

print("\nBranch Ranking")
for rank, (name, total) in enumerate(ranked_branches, start=1):
    print(rank, name, "- Rs.", total)

print("\nMonthly Total: Rs.", monthly_total)
print("Maximum Single-Day Sale: Rs.", maximum_day_sale)
print("Days Below Target:", len(below_target_days))
print("Monthly Total in Lakhs:", round(monthly_total / 100000, 2), "lakh")
