import numpy as np

# arr = np.array([[1,2,3],[4,5,6]])
arr = np.array([1,2,3,4,5,6])

print(arr.shape) # find the shape of the array 
print(arr.ndim)  # find the number of dimensions of the array
print(arr.size)  # find the total number of elements in the array
print(arr.dtype) # find the data type of the elements in the array

arr_1 = np.array([1,2,3,4,5]) # 5 elements :- 1d array
arr_2 = np.array([[1,2,3],[4,5,6]]) # 2 rows 3 column :- 2d array
arr_3 = np.array([[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]]) # means 1 block 4 rows 3 column :- 3d array

print(arr_1.shape)
print(arr_2.shape)
print(arr_3.shape) 

print(arr_1.ndim)
print(arr_2.ndim)
print(arr_3.ndim)

print(arr_1.size)
print(arr_2.size)
print(arr_3.size) 