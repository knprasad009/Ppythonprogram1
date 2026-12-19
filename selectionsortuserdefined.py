arr = list(map(int, input("Enter numbers separated by spaces: ").split()))
n = len(arr)

for pos in range(n - 1):
    lowest = pos
    for scan in range(pos + 1, n):
        if arr[scan] < arr[lowest]:
            lowest = scan
    arr[pos], arr[lowest] = arr[lowest], arr[pos]

print("Sorted array:", arr)