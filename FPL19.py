import numpy as np

print("Enter the number of elements:")
n = int(input())

print("Enter", n, "integers separated by spaces:")
numbers = list(map(int, input().split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))
print("Elements at odd indices:", arr[1::2])

result = arr + 5
print("Array after adding 5:", result)
