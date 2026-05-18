
import numpy as np

arr = np.array([10,20,np.nan,40,np.nan,60])

print(arr)

# syntax :- np.nan_to_num(array_name,nan=value)

clean_arr = np.nan_to_num(arr) # default replace with 0
clean_arr2 = np.nan_to_num(arr,nan=10) # missing values replace with 10
print(clean_arr)
print(clean_arr2)