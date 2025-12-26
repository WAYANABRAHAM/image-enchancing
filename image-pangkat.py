from PIL import Image
import numpy as np

inp = "input.jpg"
img = Image.open(inp)
array = np.asarray(img).astype(np.float32)
c = float(input("c (gain): ") or 1.0)
gamma = float(input("gamma: ") or 1.0)

# normalisasi ke [0,1], terapkan s = c * r^gamma, lalu balik ke [0,255]
s = c * np.power(array / 255.0, gamma) * 255.0
s = np.clip(s, 0, 255)

Image.fromarray(s).save("output-pangkat.jpg", "JPEG")
print("gambar pangkat terprocess")