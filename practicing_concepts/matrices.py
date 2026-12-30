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

# Aggregate functions:
print(np.sum(arr, axis=0))

# broadcasting conditions (the r & c of both arrya should either match or one of them should be one)

#for random:
rng = np.random.default_rng() # can use seed=1 to produce the random set again and again
print(rng.integers(low=4, high=80, size=(4,3)))
arr2 = np.array(["lmao","lol", "xd", "haha"])
rng.shuffle(arr2)
print(arr2)
print(rng.choice(arr2))

# Next up: More Linear Algebra