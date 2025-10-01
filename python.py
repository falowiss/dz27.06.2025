# 1
def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# 2
print("17:", is_prime(17))
print("15:", is_prime(15))
print("2:", is_prime(2))
print("1:", is_prime(1))

# 3
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# 4
arr = [64, 34, 25, 12, 22, 11, 90]
print("До сортировки:", arr)
print("После сортировки:", bubble_sort(arr.copy()))