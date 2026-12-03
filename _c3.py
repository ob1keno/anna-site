from PIL import Image
import os
T = r"C:\Users\ob1kenobi\Desktop\анна\site\_t"
for f in ("fast-400.png","fast-6000.png","slow-6000.png","skip-2000.png"):
    im = Image.open(os.path.join(T,f)).convert("RGB")
    px = im.resize((40,25)).load()
    v = sum(sum(px[x,y]) for y in range(25) for x in range(40))/(40*25)
    print(f, "яркость:", round(v), "| заставка видна:" , v < 80)