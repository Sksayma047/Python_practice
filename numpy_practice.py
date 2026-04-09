import numpy  as np

print("---- NumPy Examples ----")




# 1) Sorting
arr = np.array([3, 1, 2, 6, 2, 4, 6, 8])
print("Sorted:", np.sort(arr))

# 2) Shaping
print("Shape:", arr.shape)










# 3)Sizing
print("Size:", arr.size)

# 4)Empty
print("Zeros:\n",np.empty((2,2)) )

# 5)Zeros
print("Zeros:\n", np.zeros((2,2)) )

# 6)Random
print("Random:", np.random.rand(3))


# 7)Unique
arr2 = np.array([1,2,2,3])
print("Unique:", np.unique(arr2))

print("Reshape:\n", np.arange(6).reshape(2,3))

print("Sum:", arr.sum())

print("Min:", arr.min())

print("Max:", arr.max())