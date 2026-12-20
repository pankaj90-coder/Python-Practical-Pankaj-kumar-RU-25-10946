

from collections import Counter
from datetime import datetime

logs = [
    "2026-12-01 09:00:00 INFO Server started",
    "2026-12-01 09:05:00 INFO User login",
    "2026-12-01 09:10:00 WARNING High memory usage",
    "2026-12-01 09:15:00 ERROR Database failed",
    "2026-12-01 09:20:00 INFO Request processed",
    "2026-12-01 09:25:00 INFO Cache refreshed",
    "2026-12-01 09:30:00 WARNING Slow response",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup completed",
    "2026-12-01 09:45:00 INFO User logout",
    "2026-12-01 09:50:00 WARNING CPU usage high",
    "2026-12-01 09:55:00 INFO Server checked",
    "2026-12-01 10:00:00 ERROR Payment failed",
    "2026-12-01 10:05:00 INFO Session created",
    "2026-12-01 10:10:00 INFO Request processed",
    "2026-12-01 10:15:00 WARNING Disk space low",
    "2026-12-01 10:20:00 INFO Cache refreshed",
    "2026-12-01 10:25:00 ERROR Authentication timeout",
    "2026-12-01 10:30:00 INFO Backup completed",
    "2026-12-01 10:35:00 INFO Server stopped"
]

with open("server.log", "w") as file:
    file.write("\n".join(logs))

with open("server.log", "r") as file:
    lines = file.readlines()

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

words = Counter()

for line in lines:

    for level in severity:

        if level in line:
            severity[level] += 1

    words.update(line.lower().split())

report = []

report.append("SERVER LOG ANALYSIS REPORT")
report.append("Total Lines: " + str(len(lines)))
report.append("Total Words: " + str(sum(len(x.split()) for x in lines)))
report.append("Total Characters: " + str(sum(len(x) for x in lines)))

for key, value in severity.items():
    report.append(key + ": " + str(value))

report.append("\nTop 5 Frequent Words:")

for word, count in words.most_common(5):
    report.append(word + ": " + str(count))

with open("report.txt", "w") as file:
    file.write("\n".join(report))

with open("audit.txt", "a") as file:
    file.write(
        "Executed: " +
        datetime.now().strftime("%Y-%m-%d %H:%M:%S") +
        "\n"
    )

print("\n".join(report))
print("\nFiles created successfully")