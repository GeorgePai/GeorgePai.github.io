# 手機正方形版：戰鬥場景從 960×540 寬版裁 540×540（各場景水平位置微調，讓英雄和目標都在框內）；
# 造型商店改用直屏錄的畫面（540×960）裁中段：預覽角色、名稱、說明文字完整，不被切。
import os, sys
from PIL import Image
X0 = {'farm': 230, 'bamboo': 210, 'endless': 210, 'storm': 260, 'abyss': 210, 'desert': 270}
out = sys.argv[1] if len(sys.argv) > 1 else 'frames_sqc'
for s, x0 in X0.items():
    d = os.path.join(out, s); os.makedirs(d, exist_ok=True)
    for f in sorted(os.listdir(f'frames/{s}')):
        Image.open(f'frames/{s}/{f}').convert('RGB').crop((x0, 0, x0 + 540, 540)).save(f'{d}/{f}')
d = os.path.join(out, 'wardrobe'); os.makedirs(d, exist_ok=True)
for f in sorted(os.listdir('frames_port/wardrobe')):
    Image.open(f'frames_port/wardrobe/{f}').convert('RGB').crop((0, 140, 540, 680)).save(f'{d}/{f}')
print('ok')
