import pandas as pd  # import pandas

# Define reusable function


def calculate_bonus(deal_size, rate=0.10):
    return deal_size * rate

# Sample data


data = {
    "Rep": ["Thea", "Roger", "Patrick"],
    "Deals": [200000, 15000, 12000]
}
df = pd.DataFrame(data)  # creates table

# Apply function to dataframe
df["Bonus"] = df["Deals"].apply(calculate_bonus)  # compute for each "deal"

# conditional filtering
top_bonuses = df[df["Bonus"] > 10000]  # reps with bonud > $1000

# print

print("Sales Report:\n", df)
print("\nTop Bonuses: \n", top_bonuses)
