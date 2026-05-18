
import numpy as np

arr = np.array([10,20,np.nan,40,np.nan,60])

print(arr)

print(np.isnan(arr)) # to check which values are nan

print(np.nan == np.nan) # nan is not equal to nan
print(np.nan != np.nan) # nan is not equal to nan
