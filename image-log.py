from PIL import Image
import numpy as np

inp = "input.jpg"
img = Image.open(inp).convert("RGB")
array = np.asarray(img).astype(np.float32)

# parameter transformasi log: s = c * log(1 + r * pixel)
c = float(input("c (gain): ") or 1.0)
r = float(input("r (scale): ") or 1.0)

# rumus log: s = c * log(1 + r * pixel)
s = c * np.log1p(r * array)

# batasi hasil ke range 0-255
s = np.clip(s, 0, 255).astype(np.uint8)

Image.fromarray(s).save("output-log.jpg", "JPEG")
print("gambar log terproses")