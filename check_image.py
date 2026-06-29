from PIL import Image
import numpy as np

img = Image.open('assets/images/hero page.jpg').convert('RGB')
data = np.array(img)

# Check the average color of the top 100 pixels, middle 100 pixels, and bottom 100 pixels
height = data.shape[0]

top = data[:100, :, :].mean(axis=(0,1))
mid = data[height//2-50:height//2+50, :, :].mean(axis=(0,1))
bottom = data[-100:, :, :].mean(axis=(0,1))

print(f"Top 100px avg color: {top}")
print(f"Middle 100px avg color: {mid}")
print(f"Bottom 100px avg color: {bottom}")
