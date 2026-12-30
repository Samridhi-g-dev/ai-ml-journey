import numpy as np

arr = np.array([[1,2,3,4], [5,6,7,8], [9,10,11,12], [13,14,15,16]])
print(arr.ndim)
# Output was 2

# Slicing
print(arr[2])
#print(arr[start:end:step])
print(arr[::-2])
print(f"{arr[-1:-5:-1]}\n")
#Column slicing
print(arr[:,3])
#print(arr[row-handling, column-handling])
print(arr[:,::2])