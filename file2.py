arr = [10, 5, 20, 8, 15]

largest = second = float('-inf')

for num in arr:
    if num > largest:
        second = largest
        largest = num
    elif largest > num > second:
        second = num

print(second)