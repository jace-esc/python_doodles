from PIL import Image
import os
import numpy as np


print(os.getcwd())
# Open the image file, display the image using the system's default viewer, and access image properties

pug_img = Image.open('for-math/pug.jpeg')
mustache_img = Image.open('for-math/must.webp')
mustache_img = mustache_img.resize((400, 300))  # Resize the mustache image to fit the pug image
mustache_img = mustache_img.rotate(-17, expand=True)


#pug_img.show()
print(f"Format: {pug_img.format}, Size: {pug_img.size}, Mode: {pug_img.mode}")   
print(f"Format: {mustache_img.format}, Size: {mustache_img.size}, Mode: {mustache_img.mode}")

pug_with_mustache = pug_img.copy()
pug_with_mustache.paste(mustache_img, (170, 120), mustache_img)
pug_with_mustache.show()
pug_with_mustache.save('for-math/pug_with_mustache.png')


black_and_white_img = pug_with_mustache.convert('L')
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
reconstructed_img.save('for-math/reconstructed_img.png')