
import numpy as np

arr = np.array([10,20,np.inf,40,-np.inf,60])

print(arr)

clean_arr = np.nan_to_num(arr,posinf=1000,neginf=-1000)
print(clean_arr)