
import numpy as np 

arr1 = np.array([1,2,3,4])
arr2 = np.array([5,6,7,8])

# concat syntax = np.concatenate((arr_1,arr_2) , axis = 0)

print(np.concatenate((arr1,arr2),axis=0))

# axis = 0 means rows wise 
# axis = 1 means columns wise 