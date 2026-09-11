
import numpy as np

arr = np.array([1,2,3,4,5])
print(arr)

new_arr = np.insert(arr,2,9)
print(new_arr) 


# insert in 2d-Array  :- syntax = np.insert(arr_2d , index , value ,axis = 0 ) 
# axis = 0 means rows wise 
# axis = 1 means columns wise 

arr_2d = np.array([[1,2],[3,4]])
print(arr_2d)

new_arr_2 = np.insert(arr_2d,1,[5,6],axis=0) # insert a new row at index 1 
print(new_arr_2)