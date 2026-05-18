import numpy as np 

arr = np.array([1.5,2.2,3.5]) 
print(arr)
print(arr.dtype)

int_arr = arr.astype(int)
print(int_arr)
print(int_arr.dtype)
