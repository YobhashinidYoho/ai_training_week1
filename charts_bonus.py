import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

fig, axs = plt.subplots(2, 2, figsize = (12, 8))

#top left - bar chart
avg_salary = df.groupby("department")["salary"].mean()
axs[0, 0].bar(avg_salary.index, avg_salary.values, color = "skyblue")
axs[0, 0].set_title("Average Salary per Department")
axs[0, 0].set_xlabel("Department")
axs[0, 0].set_ylabel("Average Salary")
for i, value in enumerate(avg_salary.values):
    axs[0, 0].text(i, value + 1000, str(round(value)), ha = "center")

#top right - histogram
axs[0, 1].hist(df["salary"], bins = 5, color = "orange", edgecolor = "black")
axs[0, 1].set_title("Salary Distribution")
axs[0, 1].set_xlabel("Salary")
axs[0, 1].set_ylabel("Number of Employees")

#bottom left - scatter plot
for dept in df["department"].unique():
    part = df[df["department"] == dept]
    axs[1, 0].scatter(part["id"], part["salary"], label = dept)
axs[1, 0].set_title("Employee ID vs Salary")
axs[1, 0].set_xlabel("Employee ID")
axs[1, 0].set_ylabel("Salary")
axs[1, 0].legend()

#bottom right - line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
axs[1, 1].plot(months, sales, marker = "o")
axs[1, 1].set_title("Monthly Sales")
axs[1, 1].set_xlabel("Month")
axs[1, 1].set_ylabel("Sales")

plt.tight_layout()
plt.savefig("all_charts.png")
plt.close()

print("All charts saved in one figure")