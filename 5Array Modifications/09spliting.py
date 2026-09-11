
'''
1. np.split() :- for divide equal parts  // syntax :- np.split(arr_name, num_kitne_parts_me_divide)
2. np.hsplit() :- horizontally split 
2. np.vsplit() :- vertrically split 

'''

import numpy as np

arr = np.array([10,20,30,40,50,60])

print(np.split(arr,2)) # output: [array([10, 20, 30]), array([40, 50, 60])]
print(np.hsplit(arr,2)) # output: [array([10, 20, 30]), array([40, 50, 60])]

arr2 = np.array([[10,20,30],
                 [40,50,60]])

print("Vertical Split:") # vsplit() ke liye generally 2D array chahiye.
print(np.vsplit(arr2, 2))