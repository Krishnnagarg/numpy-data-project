import numpy as np

# resize method is used to change the shape and size of the array.
# It can be used to increase or decrease the size of the existing array. 
# If the new size is greater than the original size, then the new elements will be filled with zeros.
# If the new size is smaller than the original size, then the extra elements will be discarded.

arr = np.array([10,20,30,40,50])

arr.resize((2,3),refcheck=False)
print(arr) # Output: [[10 20 30]
           #          [40 50  0]]

# example of data lose

arr_2 = np.array([1,2,3,4,5,6])

arr_2.resize((2,2) , refcheck=False)

print(arr_2) # Output: [[1 2]
             #          [3 4]]