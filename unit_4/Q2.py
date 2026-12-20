
import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 88, "Pass"],
    [2, "Riya", "IT", 76, "Pass"],
    [3, "Karan", "AI", 91, "Pass"],
    [4, "Neha", "CSE", 65, "Pass"],
    [5, "Rahul", "IT", 49, "Fail"],
    [6, "Priya", "AI", 82, "Pass"],
    [7, "Rohan", "CSE", 73, "Pass"],
    [8, "Anjali", "IT", 95, "Pass"],
    [9, "Vivek", "AI", 58, "Fail"],
    [10, "Sneha", "CSE", 39, "Fail"]
]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)
    writer.writerows(students)

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)
    data = list(reader)

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

threshold = 60

filtered = [
    row for row in data
    if row["Score"] >= threshold
]

scores = [row["Score"] for row in data]

summary = {
    "count": len(scores),
    "mean": mean(scores),
    "minimum": min(scores),
    "maximum": max(scores)
}

print("Summary:", summary)

with open("students.json", "w") as file:

    json.dump({
        "summary": summary,
        "students": filtered
    }, file, indent=4)

root = ET.Element("Students")

for row in filtered:

    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

html = """
<html>
<head>
<title>Student Report</title>
<style>
body {font-family: Arial;}
table {border-collapse: collapse;}
td, th {border: 1px solid black; padding: 10px;}
th {background-color: lightblue;}
</style>
</head>
<body>
<h2>Student Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for row in filtered:

    html += "<tr>"

    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        html += f"<td>{row[key]}</td>"

    html += "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as file:
    file.write(html)

print("CSV, JSON, XML and HTML files created successfully")