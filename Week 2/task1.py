#Task 1: NumPy Introduction & Arrays (10 Marks)

import numpy as np
arr = np.array([1,2,3,4,5,6,7,8,9,10])
print(arr)            #display array
print(arr.shape)      #shape of array
print(arr.size)       #display size of array
print(arr.dtype)      #display datatype

# One dimensional and two-dimensional array
arr1D = np.arange(2).reshape(2)
print(arr1D)

arr2D = np.arange(4).reshape(2,2)
print(arr2D)