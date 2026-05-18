

# 1. without vectorization --------->

# list1 = [1,2,3,4,5]
# list2 = [6,7,8,9,10]

# result = [x+y for x,y in zip(list1,list2)] # loop to add two lists element-wise
# print(result)


# 2. With Vectorization --> Vectorization allows us to perform operations 
# on entire arrays without the need for explicit loops. This can lead to more concise and efficient code.

import numpy as np

arr1 = np.array([1,2,3,4,5])
arr2 = np.array([6,7,8,9,10])

result = arr1 + arr2
print(result)

result = arr1 * arr2
print(result)