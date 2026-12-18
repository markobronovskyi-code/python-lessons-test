numbers = [1, 3, 5, 7, 9, 11]
target = 7

left = 0
right = len(numbers) - 1

while left <= right:
    middle = (left + right) // 2
    # порівняй numbers[middle] з target
print (middle)