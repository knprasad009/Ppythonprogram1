def insertion_sort(arr):
    # Start from the second element (index 1)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Shift elements greater than 'key' one position to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            
        # Place 'key' into its correct sorted position
        arr[j + 1] = key
        
    return arr

# Example usage
numbers = [12, 11, 13, 5, -1]
print("Sorted array:", insertion_sort(numbers))
# Output: [-1, 5, 11, 12, 13]