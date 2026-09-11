
import numpy as np

arr = np.array([1,2,3,4,5])

new_arr = np.delete(arr,2)
print(new_arr) # Output: [1 2 4 5]  # delete the element at index 2

# 2d Array

arr_2 = np.array([[1,2,3],[4,5,6]])
new_arr_2 = np.delete(arr_2,0,axis=0) # delete first row
print(new_arr_2)  # output: [[4 5 6]]