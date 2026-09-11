import numpy as np

# 1D Array :- arr[index_value]
arr = np.array([10,20,30,40,50])

# Indexing :- index start from 0 left to right and start -1 from right to left
print(arr[0]) # access first element
print(arr[1])
print(arr[2])

print(arr[-1]) # access last element
print(arr[-2]) # access second last element

# Slicing 
print(arr[1:4])
print(arr[:4])
print(arr[::2]) # pick every 2nd element // syntax :- arr[start:stop:step]
print(arr[::-1]) # reverse the array


