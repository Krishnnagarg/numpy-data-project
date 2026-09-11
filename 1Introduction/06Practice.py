import numpy as np
# sales = np.array([10000,20000,30000,40000,50000])

# total = np.sum(sales)
# print(total)

# print(sales.sum())
# print(np.sum(sales))

# arr = np.array([10,20,30,40,50,60,70])
# print(arr)
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)

# print(arr[1:4])
# print(arr[3:6])
# print(arr[:4])
# print(arr[4:])
# print(arr[::-1])  #for reverse array values 

# arr = np.array([[10,20,30],[40,50,60],[70,80,90]])
# print(arr)
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)

# Slicing in 1d array syntax :- arr[start:stop:step]
# Slicing in 2d array syntax :- arr[row_idx,column_idx] 

# print(arr[0,0]) # 10 
# print(arr[1,1]) # 50
# print(arr[2,1]) # 80
# print(arr[0,2]) # 30
# print(arr[2,0]) # 70



arr = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
])

# 🎯 Practice Q6
# Upar wale 4×4 array par:

# First 2 rows nikalo.
# Last 2 rows nikalo.
# First 2 columns nikalo.
# Rows 1–2 aur columns 1–2 nikalo.
# Complete array ko reverse karo.

print(arr[0:2,:])
print(arr[2:,:])
print(arr[:,0:2])
print(arr[1:3,1:3])
print(arr[::-1])