import numpy as np
from numpy.linalg import eig

array = np.array([[4, -2], 
                  [1, 1]])

print("Original Array:")
print(array)

eigenvalues, eigenvectors = eig(array)
print("Eigenvalues:")
print(eigenvalues)
print("Eigenvectors:")
print(eigenvectors)