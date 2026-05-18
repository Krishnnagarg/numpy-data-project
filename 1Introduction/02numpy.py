import numpy as np

temperatures = np.array([32.5,31.8,33.0,35.2,36.6])
average = np.mean(temperatures)
print(average)

# array syntax in numpy :- np.array([ele1,ele2,ele3])

arr = np.array([1,2,3,4,5])
print(arr)

# with default Values :- np.zeros(shape)

zeros_arr = np.zeros(3)
print(zeros_arr)

ones_arr = np.ones(4)
print(ones_arr)

full_arr = np.full(5, 7) # means 5 times 7
print(full_arr)