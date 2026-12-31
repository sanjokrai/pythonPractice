def average(scores):
    total = 0
    for s in scores:
        total = total + s
    return total / len(scores)


def get_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "Fail"


def highest(students):
    best_name = ""
    best_avg = -1
    for name, scores in students.items():
        avg = average(scores)
        if avg > best_avg:
            best_avg = avg
            best_name = name
    return best_name


students = {}

count = int(input("How many students: "))
for i in range(count):
    name = input("Name: ")
    scores = []
    for j in range(3):
        mark = int(input("Mark: "))
        scores.append(mark)
    students[name] = scores

for name, scores in students.items():
    avg = average(scores)
    print(f"{name}: {avg:.2f} ({get_grade(avg)})")

print("Top student:", highest(students))