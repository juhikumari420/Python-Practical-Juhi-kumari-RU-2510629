# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 4
# Question: 4.1

import os
from datetime import datetime
from collections import Counter

os.chdir(os.path.dirname(os.path.abspath(__file__)))  


file = open("server.log", "w")
for i in range(5):
    file.write("2026-12-17 10:00 INFO User login\n")
    file.write("2026-12-17 10:05 INFO File uploaded\n")
    file.write("2026-12-17 10:10 WARNING Disk low\n")
    file.write("2026-12-17 10:15 ERROR Server failed\n")
file.close()


with open("server.log", "r") as file:
    text = file.read()

words = text.split()


report = "Lines: " + str(len(text.splitlines()))
report += "\nWords: " + str(len(words))
report += "\nCharacters: " + str(len(text))
report += "\nINFO: " + str(words.count("INFO"))
report += "\nWARNING: " + str(words.count("WARNING"))
report += "\nERROR: " + str(words.count("ERROR"))
report += "\nTop 5 words: " + str(Counter(words).most_common(5))

with open("report.txt", "w") as file:
    file.write(report)


with open("audit.txt", "a") as file:
    file.write("Program run at " + str(datetime.now()) + "\n")

print(report)