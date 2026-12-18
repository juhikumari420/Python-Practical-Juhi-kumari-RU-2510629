# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 5
# Question: 5.2

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))  

subjects = ["Math", "Science", "English", "Hindi", "Computer"]
np.random.seed(1)
df = pd.DataFrame(np.random.randint(25, 100, (20, 5)), columns=subjects)


avg = df.mean()
total = df.sum(axis=1)
per = total / 5

def grade(p):
    if p >= 75: return "A"
    elif p >= 65: return "B"
    elif p >= 55: return "C"
    elif p >= 45: return "D"
    else: return "F"

grades = per.apply(grade).value_counts()
print(avg)
print(total)
print(grades)


colors = ["red", "orange", "green", "blue", "purple"]
bars = plt.bar(subjects, avg, color=colors)
plt.bar_label(bars, fmt="%.1f")
plt.legend(bars, subjects, fontsize=7)
plt.title("Average Marks per Subject")
plt.grid(axis="y")
plt.savefig("bar_chart.png", dpi=300)
plt.show()


explode = [0.1] + [0] * (len(grades) - 1)
plt.pie(grades, labels=grades.index, autopct="%1.1f%%", explode=explode)
plt.legend(grades.index, title="Grade", loc="upper right")
plt.title("Grade Distribution")
plt.savefig("pie_chart.png", dpi=300)
plt.show()


plt.hist(per, bins=6, edgecolor="black", label="Students")
plt.title("Overall Percentage")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.legend()
plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()