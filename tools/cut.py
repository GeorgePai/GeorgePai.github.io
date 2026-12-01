# Cyclic crossfade edit: every scene blends into the next, and the last blends into the first → seamless loop.
import os
from PIL import Image
K = 9   # 0.3 s crossfade
SEQ = [('farm', 6, 86), ('wardrobe', 0, 96), ('bamboo', 8, 90), ('endless', 4, 124), ('storm', 8, 94), ('desert', 0, 88), ('abyss', 6, 100)]
import sys
FR = sys.argv[1] if len(sys.argv) > 1 else 'frames'
out_dir = sys.argv[2] if len(sys.argv) > 2 else 'cut'
segs = [[f'{FR}/{n}/{i:04d}.png' for i in range(a, b)] for n, a, b in SEQ]
out = out_dir; os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out, f))
k = 0
def put(im):
    global k; im.save(f'{out}/{k:05d}.png'); k += 1
n = len(segs)
for i, s in enumerate(segs):
    for p in s[K:len(s) - K]: put(Image.open(p).convert('RGB'))
    nx = segs[(i + 1) % n]
    for j in range(K):
        a = Image.open(s[len(s) - K + j]).convert('RGB'); b = Image.open(nx[j]).convert('RGB')
        put(Image.blend(a, b, (j + 1) / (K + 1)))
print('frames', k, 'seconds', round(k / 30, 2))
