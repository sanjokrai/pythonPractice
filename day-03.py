def average(mark_list):
    total = sum(mark_list)
    count = len(mark_list)
    return total / count


def get_grade(average):
    if average>= 80:
        return "A"
    elif average>=60 :
        return "B"
    elif average >=40:
        return "C"
    else:
        return "fail"

mark_list = []
subject = int(input("How many subject:"))
for i in range(subject):
    marks = int(input("Marks:"))
    mark_list.append(marks)


result = average(mark_list)
print(f"Average:{result}")

grade = get_grade(result)
print(f"garde:{grade}")
