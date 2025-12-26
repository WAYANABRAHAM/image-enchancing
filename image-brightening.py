from PIL import Image

inp = "input.jpg"
img = Image.open(inp)
a = float(input("a (contrast): ") or 1.0)
b = float(input("b (brightness): ") or 0.0)

def clip(x):
    # batasi nilai pixel jadi rangenya 0-255
    x = int(round(x))
    return 0 if x < 0 else (255 if x > 255 else x)

# penjumlahan brightness sederhana: s = r + b
out_add = img.point(lambda r: clip(r + b))
out_add.save("output-add.jpg", "JPEG")

# linear brightness + kontras: s = a*r + b
out_lin = img.point(lambda r: clip(a * r + b))
out_lin.save("output-linear.jpg", "JPEG")

print("gambar brightening terproses")