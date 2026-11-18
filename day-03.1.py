def average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)


def get_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "fail"



def get_highest(marks_dict):
    best_mark = -1
    best_name =""
    for name,mark in marks_dict.items():
        if mark > best_mark:
            best_mark = mark
            best_name = name 
    return best_name 


def get_lowest(marks_dict):
    low_mark = 101
    low_name = ""
    for name,mark in marks_dict.items():
        if mark < low_mark:
            low_mark = mark
            low_name = name 
    return low_name




no_of_subject = int(input("how many subject:"))
marks_dict = {}
for i in range(no_of_subject):
    subject = input("Subject:")
    marks = int(input("marks:"))
    marks_dict[subject] = marks


print("Report ----------")
for name,mark in marks_dict.items():
    print(f"{name}:{mark}{get_grade(mark)}")

avg =average (marks_dict)
print(f"\n Average :{avg:.2f}")
print(f"Overall Grade:{get_grade(avg)}")
print(f"Best subject:{get_highest(marks_dict)}")
print(f"Weakest subject:{get_lowest(marks_dict)}")



