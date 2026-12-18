def linear_search_count(items, target):
    count = 0
    for i in range(len(items)):
        count += 1
        if items[i] == target:
            return count
    return count

def binary_search_count(items, target):
    count = 0
    left, right = 0, len(items) - 1
    while left <= right:
        count += 1
        middle = (left + right) // 2
        if items[middle] == target:
            return count
        elif items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return count

numbers = list(range(1000))
print("Linear:", linear_search_count(numbers, 999))   
print("Binary:", binary_search_count(numbers, 999))    
print("Linear:", linear_search_count(numbers, 99))   
print("Binary:", binary_search_count(numbers, 99))