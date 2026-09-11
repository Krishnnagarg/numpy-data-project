# Questions:
# Check karo kaunse elements missing hain.
# Total missing values count karo.
# Missing values ko ignore karke average nikalo.
# Missing values ko remove karke clean array banao.
# Clean array ka maximum value nikalo.

import numpy as np

arr = np.array([10, np.nan, 30, 40, np.nan, 60, 70])

missing_check = np.isnan(arr)
print(missing_check)

missing_count = np.sum(np.isnan(arr))
print(missing_count)

print(np.nanmean(arr))

clean_arr = arr[~np.isnan(arr)]
print(clean_arr)

print(np.max(clean_arr))
