import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("student_data.csv")

print("Dataset Overview")
print(df.head())

print("\nSummary Statistics")
print(df.describe())

# Average Score
avg_score = df["Final_Score"].mean()
print("\nAverage Final Score:", round(avg_score,2))

# Top Performer
top_student = df.loc[df["Final_Score"].idxmax()]
print("\nTop Performer:")
print(top_student)

# Correlation
correlation = df["Study_Hours"].corr(df["Final_Score"])
print("\nCorrelation between Study Hours and Final Score:")
print(round(correlation,2))

# Visualization 1
plt.figure(figsize=(8,5))
plt.scatter(df["Study_Hours"], df["Final_Score"])
plt.xlabel("Study Hours")
plt.ylabel("Final Score")
plt.title("Study Hours vs Final Score")
plt.savefig("study_hours_vs_score.png")
plt.show()

# Visualization 2
plt.figure(figsize=(8,5))
plt.bar(df["Student_ID"], df["Final_Score"])
plt.xlabel("Student ID")
plt.ylabel("Final Score")
plt.title("Final Scores of Students")
plt.savefig("student_scores.png")
plt.show()
