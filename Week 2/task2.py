# Task 2 Numpy Indexing, Slicing & Reshaping 

import numpy as np
arr = np.array([1,2,3,4,5])
#access specific elements using indexing
print(arr[2])           

#extract a portion of the array using slicing
print(arr[0:3])          



#create 2d array
arr2d = np.array([[1,2,3],[4,5,6],[7,8,9]])

#access 1st and 2nd row & 2nd and 3rd column
print(arr2d[0:2,1:3])    

#reshape array into different dimension
arr3d = arr2d.reshape(1,3,3)
print(arr2d)    # original array
print(arr3d)    # reshaped array
