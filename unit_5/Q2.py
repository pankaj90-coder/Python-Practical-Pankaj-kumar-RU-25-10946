
import pandas as pd
import matplotlib.pyplot as plt

names = [
    "Aman", "Riya", "Karan", "Neha",
    "Rahul", "Priya", "Rohan", "Anjali",
    "Vivek", "Sneha", "Arjun", "Tara",
    "Dev", "Isha", "Yash", "Meera",
    "Kabir", "Aisha", "Om", "Zoya"
]

data = []

for i, name in enumerate(names):

    marks = [
        (i * 7 + j * 13) % 51 + 45
        for j in range(5)
    ]

    data.append([name] + marks)

df = pd.DataFrame(
    data,
    columns=[
        "Name",
        "Python",
        "Maths",
        "Science",
        "English",
        "Computer"
    ]
)

subjects = [
    "Python",
    "Maths",
    "Science",
    "English",
    "Computer"
]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = (
    df["Total"] / 500
) * 100

# Grade calculation
def grade(p):

    if p >= 90:
        return "A"

    elif p >= 80:
        return "B"

    elif p >= 70:
        return "C"

    elif p >= 60:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(grade)

print("\nStudent Performance:")
print(df)

# Subject averages
average = df[subjects].mean()

print("\nSubject Averages:")
print(average)

# CHART 1: BAR CHART

plt.figure(figsize=(9, 5))

bars = plt.bar(
    subjects,
    average,
    label="Average Marks"
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.grid(axis="y")
plt.legend()

for bar in bars:

    value = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        f"{value:.1f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.show()

# CHART 2: PIE CHART

grade_count = df["Grade"].value_counts().sort_index()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[
        0.1 if x == grade_count.max() else 0
        for x in grade_count
    ]
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# CHART 3: HISTOGRAM

plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black",
    label="Students"
)

plt.title("Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y")
plt.legend()

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Save student data
df.to_csv("student_performance.csv", index=False)

print("\nAll three charts saved successfully!")