import numpy as np

arr = np.array([1,2,3,4,5,6])

# reshape syntax :- arr.reshape(rows,column) specify new shape of array 
# reshape :- change the shape of array without changing data

reshaped_arr =  arr.reshape(2,3) # means 2 rows and 3 column
print(reshaped_arr)

 