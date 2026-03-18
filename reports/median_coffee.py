from collections import defaultdict
from statistics import median


def median_coffee(data):
    student_spending = defaultdict(list)

    for row in data:
        student = row["student"]
        coffee = float(row["coffee_spent"])
        student_spending[student].append(coffee)

    result = []
    for student, values in student_spending.items():
        result.append((student, median(values)))

    result.sort(key=lambda x: x[1], reverse=True)
    return result