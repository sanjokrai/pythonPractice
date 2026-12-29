# Largest of three: take three numbers and print the biggest, without using max().

def largest_three():
    num1 = 21
    num2 = 51
    num3 = 41
    largest = 0

    if num1 > num2 and num1 > num3:
        largest = num1
    elif num2 > num1 and num2 > num3:
            largest = num2
    else:
            largest = num3

    return largest

print(largest_three())
