from PIL import Image
import os
import numpy as np


print(os.getcwd())
# Open the image file, display the image using the system's default viewer, and access image properties
img = Image.open('pug.jpeg')
img.show()
print(f"Format: {img.format}, Size: {img.size}, Mode: {img.mode}")   

black_and_white_img = img.convert('L')
black_and_white_img.show()

pre_svd = np.asarray(black_and_white_img)
print(pre_svd.shape)
print(pre_svd.dtype)

for_svd = pre_svd.astype(np.float64)

U, S, Vh = np.linalg.svd(for_svd, full_matrices=False, compute_uv=True)

print(U.shape)
print(S.shape)
print(Vh.shape)

S_diagonal = np.diag(S)
print(S_diagonal.shape) 

matrix_reconstruct = U @ S_diagonal @ Vh
matrix_reconstruct = np.clip(matrix_reconstruct, 0, 255).astype(np.uint8)
reconstructed_img = Image.fromarray(matrix_reconstruct)
reconstructed_img.show()