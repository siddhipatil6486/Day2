def find_missing_number(arr):
    n = len(arr) + 1  # Since one number is missing
    total_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return total_sum - actual_sum



print("Missing number:", find_missing_number([1, 2, 4, 5]))       # 3
print("Missing number:", find_missing_number([2, 3, 4, 5]))       # 1
print("Missing number:", find_missing_number([1, 2, 3, 4]))       # 5
print("Missing number:", find_missing_number([1]))                # 2
print("Missing number:", find_missing_number(list(range(1, 1000000)))) # 1000000
