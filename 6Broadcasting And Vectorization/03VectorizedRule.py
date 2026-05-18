
import numpy as np

arr = np.array([4,10,20,30,40,50])

print(arr + 5)
print(arr * 2)
print(arr[arr>5])

# 1. matching dimensions :- means both arrays size same example  --->

print("Matching dimensions")
arr1 = np.array([1,2,3,4])
arr2 = np.array([5,6,7,8])

print(arr1 + arr2)
print(arr1 - arr2)
print(arr1 * arr2)
print(arr1 / arr2)

# 2. expanding single array :- example

print("Expanding single array")
arr3 = np.array([1,2,3,4])
arr4 = np.array([5])

print(arr3 + arr4)
print(arr3 - arr4)
print(arr3 * arr4)

# 3. incompatible shape :-  show error bcoz shape not match in which

print("Incompatible shape")
arr5 = np.array([1,2,3,4]) 
arr6 = np.array([5,6])

print(arr5 + arr6)
print(arr5 - arr6)
print(arr5 * arr6)