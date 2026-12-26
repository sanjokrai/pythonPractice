

def find_largest(numbers):
    
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest 

def count_even(numbers):
    even = 0
    for num in numbers :
        if num %2 == 0:
            even += 1
    return even 

def even_sum_odd_count(numbers):
    total = 0
    odd_count = 0
    for num in numbers :
        if num %2 == 0:
            total += num
        else:
            odd_count += 1
    return print(f"Total of even number={total},odd number count={odd_count}")

def second_largest(numbers):
    largest = numbers[0]
    second_largest = 0
    for num in numbers :
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num< largest:
            second_largest = num
    return second_largest

print(second_largest([4,11,2,9,7]))
    
print(find_largest([4,11,2,9,7]))
print(count_even([4,11,2,9,7]))
print(even_sum_odd_count([4,11,2,9,7]))
