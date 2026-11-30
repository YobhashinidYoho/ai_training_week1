import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

#1.Bar chart
avg_salary = df.groupby("department")["salary"].mean()

plt.bar(avg_salary.index, avg_salary.values, color = "skyblue")
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

for i, value in enumerate(avg_salary.values):
    plt.text(i, value + 1000, str(round(value)), ha = "center")

plt.savefig("bar_chart.png")
plt.close()

#2.Histogram
plt.hist(df["salary"], bins = 5, color = "orange", edgecolor = "black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.savefig("histogram.png")
plt.close()

#3.Scatterplot
for dept in df["department"].unique():
    part = df[df["department"] == dept]
    plt.scatter(part["id"], part["salary"], label = dept)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter_plot.png")
plt.close()

#4.Line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker = "o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("line_chart.png")
plt.close()

print("All 4 charts saved")