import numpy as np

arr = np.array([10,20,30,40,50])
# Boolean Masking :- arr[boolean_array]
# means we can access elements of an array based on a condition by creating a boolean array that indicates which elements satisfy the condition.

# Example :- Access elements greater than 25
print(arr > 25) # this will return a boolean array
print(arr[arr > 25]) # this will return the elements that satisfy the condition
