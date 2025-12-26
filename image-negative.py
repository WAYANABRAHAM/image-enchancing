from PIL import Image

inp = "input.jpg"
img = Image.open(inp)

# citra negatif: s = 255 - r
neg = img.point(lambda r: 255 - r)
neg.save("output-negative.jpg", "JPEG")

# balikan citra negatif: s2 = 255 - s = r
invertneg = neg.point(lambda r: 255 - r)
invertneg.save("output-invertneg.jpg", "JPEG")

print("gambar negative dan balikan terprocess")