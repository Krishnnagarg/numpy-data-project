# Task:
# 30 ko 100 se replace karo.
# 10 aur 20 ko 100 aur 200 se replace karo.
# 40 aur 50 ko 0 se replace karo using a condition.
# Array ke end mein 60 add karo.
# Index 2 par 999 insert karo.
# Index 1 wala element delete karo.

import numpy as np

arr = np.array([10,20,30,40,50])
print(arr)

arr[2]=100
print(arr)

arr[:2] = [100,200]
print(arr)

arr[arr > 30] = 0
print(arr)

new_arr = np.append(arr,60)
print(new_arr)

new_arr2 = np.insert(arr,2,999)
print(new_arr2)

new_arr3 = np.delete(arr,1)
print(new_arr3)