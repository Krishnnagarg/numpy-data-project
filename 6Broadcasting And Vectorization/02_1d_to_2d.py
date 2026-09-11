
import numpy as np

matrix = np.array([[1,2,3],
                   [4,5,6]]) # 2X3 matrix  2D array

vector = np.array([10,20,30]) # 1D array

print(matrix + vector) # here we are adding 1D array to 2D array and it will add the vector to each row of the matrix



# incompatible shape :- 

# vector2 = np.array([10,20]) # 1D array

# result = matrix + vector2

# print(result) # this will raise a ValueError due to incompatible shapes