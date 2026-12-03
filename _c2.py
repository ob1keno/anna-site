from PIL import Image
a = Image.open(r"C:\Users\ob1kenobi\Desktop\анна\site\_t\s1.png").convert("RGB")
b = Image.open(r"C:\Users\ob1kenobi\Desktop\анна\site\_t\nofail.png").convert("RGB")
for name, im in (("с failsafe", a), ("без failsafe", b)):
    px = im.resize((40,25)).load()
    v = sum(sum(px[x,y]) for y in range(25) for x in range(40))/(40*25)
    print(name, "яркость:", round(v))