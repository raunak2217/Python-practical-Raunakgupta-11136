import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(11)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 25
df = pd.DataFrame(np.random.randint(30, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, n + 1)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
print(df.head(), "\n")
avg = df[subjects].mean()
print("Subject averages:\n", avg.round(2), "\n")
print("Grade distribution:\n", df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4c72b0", "#dd8452", "#55a868", "#c44e52", "#8172b3"]
bars = ax.bar(avg.index, avg.values, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if i == counts.values.argmax() else 0 for i in range(len(counts))]
fig, ax = plt.subplots(figsize=(6, 6))
wedges, *_ = ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode,
                    shadow=True, startangle=90, colors=plt.cm.Set3.colors)
ax.set_title("Grade Distribution")
ax.legend(wedges, counts.index, title="Grade", loc="center left", bbox_to_anchor=(1, 0.5))
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4c9f70", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
plt.show()
