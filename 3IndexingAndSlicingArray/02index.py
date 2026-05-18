import numpy as np

# 2D Array :- arr[row_index, column_index]
arr2 = np.array([[10,20,30],
                 [40,50,60]])


# indexing
print(arr2[1,1]) 
print(arr2[1,2])

# slicing

print(arr2[1,:])
print(arr2[:,1])