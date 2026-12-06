
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)

data = {
    "Traveler_ID": range(1, 21),
    "Destination": np.random.choice(["Paris", "Tokyo", "Rome", "Istanbul", "New York", "Dubai"], 20),
    "Days_Spent": np.random.randint(2, 14, 20),
    "Total_Cost": np.random.randint(500, 5000, 20),
    "Age": np.random.randint(18, 60, 20),
    "Travel_Type": np.random.choice(["Solo", "Family", "Friends", "Couple"], 20),
    "Transport_Mode": np.random.choice(["Plane", "Train", "Car", "Bus"], 20),
    "Satisfaction_Rating": np.random.randint(1, 6, 20)
}

df = pd.DataFrame(data)

# Part 1: Data Exploration

# 1. Display first and last 5 rows
print("1. First 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

# 2. Total number of travelers and unique destinations
print("\n2. Total travelers:", df["Traveler_ID"].count())
print("Unique destinations:", df["Destination"].nunique())

# 3. Average days spent and total cost per travel type
print("\n3. Average days and cost per travel type:")
print(df.groupby("Travel_Type")[["Days_Spent", "Total_Cost"]].mean())

# 4. Destination with highest average satisfaction rating
print("\n4. Average satisfaction by destination:")
satisfaction = df.groupby("Destination")["Satisfaction_Rating"].mean()
print(satisfaction)
print("Highest satisfaction destination:", satisfaction.idxmax())

# 5. Traveler who spent the most money
print("\n5. Traveler with the highest total cost:")
traveler = df.loc[df["Total_Cost"].idxmax()]
print(traveler)

# Part 2: Visualization Tasks

# 6. Bar chart: Average total cost by destination
average_cost = df.groupby("Destination")["Total_Cost"].mean()
average_cost.plot(kind="bar")
plt.title("Average Total Cost by Destination")
plt.xlabel("Destination")
plt.ylabel("Average Cost")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 7. Histogram: Satisfaction ratings
plt.hist(df["Satisfaction_Rating"], bins=5, edgecolor="black")
plt.title("Satisfaction Ratings Distribution")
plt.xlabel("Satisfaction Rating")
plt.ylabel("Number of Travelers")
plt.show()

# 8. Scatter plot: Days spent vs total cost
plt.scatter(df["Days_Spent"], df["Total_Cost"])
plt.title("Days Spent vs Total Cost")
plt.xlabel("Days Spent")
plt.ylabel("Total Cost")
plt.show()

# 9. Box plot: Total cost by travel type
sns.boxplot(data=df, x="Travel_Type", y="Total_Cost")
plt.title("Total Cost by Travel Type")
plt.xlabel("Travel Type")
plt.ylabel("Total Cost")
plt.show()

# 10. Correlation heatmap
numeric_data = df[["Days_Spent", "Total_Cost", "Age", "Satisfaction_Rating"]]
correlation = numeric_data.corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Part 3: Creative Tasks

# 11. Pie chart: Travelers by transport mode
transport = df["Transport_Mode"].value_counts()
plt.pie(transport, labels=transport.index, autopct="%1.1f%%")
plt.title("Travelers by Transport Mode")
plt.show()

# 12. Line plot: Total cost by traveler ID
plt.plot(df["Traveler_ID"], df["Total_Cost"], marker="o")
plt.title("Total Cost by Traveler ID")
plt.xlabel("Traveler ID")
plt.ylabel("Total Cost")
plt.show()

# 13. Pairplot: Relationships among numeric variables
sns.pairplot(df[["Days_Spent", "Total_Cost", "Age", "Satisfaction_Rating"]])
plt.show()

# 14. Count plot: Travel types per destination
sns.countplot(data=df, x="Destination", hue="Travel_Type")
plt.title("Travel Types per Destination")
plt.xlabel("Destination")
plt.ylabel("Number of Travelers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
