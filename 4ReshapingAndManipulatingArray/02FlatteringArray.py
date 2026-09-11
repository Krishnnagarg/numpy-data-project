
import numpy as np

arr = np.array([[1,2,3],[4,5,6]]) # 2d Array

# Flattering Array :- convert 2d array and 3d Array ---> 1d array 

print(arr.ravel()) # .ravel() --> return Views
print(arr.flatten()) # .flatten() --> return Copy