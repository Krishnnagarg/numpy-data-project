import numpy as np

arr_1 = np.array([10,20,30,40,50,60])

# aggregate functions

print(np.mean(arr_1))
print(np.median(arr_1))
print(np.min(arr_1))
print(np.max(arr_1))
print(np.sum(arr_1)) 
print(np.var(arr_1)) # population variance
print(np.var(arr_1,ddof=1)) # Sample variance
print(np.std(arr_1))

print(np.add(arr_1, 5)) # Add 5 to each element in the array