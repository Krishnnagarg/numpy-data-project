import numpy as np

# 1D Array
arr = np.array([10,20,30,40,50])

# Fancy Indexing :- arr[[index1, index2, index3, ...]]
# means we can access multiple elements of an array at once by passing a list of indices to the array.

print(arr[[0,2,4]]) # Output: [10 30 50]