# Remember the largest number so far and compare it with each item
def find_largest(numbers):
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
    return largest


print(find_largest([12, 45, 7, 89, 23]))   # 89
print(find_largest([-5, -2, -9]))          # -2
