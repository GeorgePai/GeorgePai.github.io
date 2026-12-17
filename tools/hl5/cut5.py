# V5 精華影片剪輯：各場景接成一條循環影片（最後一段淡入第一段，無縫循環），一次編碼輸出 mp4 + webm。
# 用法：python3 cut5.py wide|sq  → out/highlight-v5(.s).mp4/.webm + 每段預覽用的靜態圖
import sys, os, subprocess, math, cv2, numpy as np
FR = os.environ.get('FR', '/home/claude/hl5/frames')
FMT = sys.argv[1]
W, H = (960, 540) if FMT == 'wide' else (540, 540)
# (場景, 起, 迄, 轉場進下一段：0=硬切、N=淡入 N 格)
SEQ = [('hook', 6, 66, 0), ('snow', 4, 36, 0), ('autumn', 4, 36, 0), ('lava', 2, 40, 8),
       ('endless', 0, 88, 8), ('ward', 0, 111, 8), ('rank', 0, 96, 10), ('guild', 0, 190, 12)]
SRC = {} if os.environ.get('FR') else {'endless': '/home/claude/hl5/frames_b/endless'}
def load(scene, i):
    if FMT == 'sq':
        if scene == 'ward': p = f'{FR}/ward_p/{i:04d}.jpg'
        elif scene == 'rank': p = f'{FR}/rank_p/{i:04d}.jpg'
        else: p = f"{SRC.get(scene, f'{FR}/{scene}')}/{i:04d}.jpg"
    else: p = f"{SRC.get(scene, f'{FR}/{scene}')}/{i:04d}.jpg"
    im = cv2.imread(p)
    if FMT == 'wide':
        if scene == 'guild':
            # 公會：先看整個家（1920→960，剛好 1/2），再慢慢推近到營火（960×540 原尺寸，6 倍像素），最後停在近景
            u = min(1, max(0, (i - 55) / 90)); e = 0.5 - 0.5 * math.cos(math.pi * u)
            x0, y0, w = 480 * e, 420 * e, 1920 - 960 * e; h = w * 9 / 16
            if e >= 1: return im[420:960, 480:1440].copy()
            s = 960 / w; sm = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
            M = np.float32([[1, 0, -x0 * s], [0, 1, -y0 * s]])
            return cv2.warpAffine(sm, M, (960, 540), flags=cv2.INTER_LINEAR)
        return im
    if scene == 'ward': return im[20:560, 0:540]
    if scene == 'rank': return cv2.resize(im[78:621, 0:540], (540, 540), interpolation=cv2.INTER_AREA) if os.environ.get('FR') else im[77:617, 0:540]   # 英文版拍深淵速通：從「This week」框頂到頒獎台底框（543 高，微縮成 540）
    if scene == 'guild': return cv2.resize(im[0:1080, 420:1500], (540, 540), interpolation=cv2.INTER_AREA)
    return im[0:540, 210:750]
def frames():
    n = len(SEQ)
    for k, (s, a, b, x) in enumerate(SEQ):
        xin = SEQ[k - 1][3]                       # 上一段淡入佔掉的開頭格數
        for i in range(a + xin, b - x): yield load(s, i)
        if x:
            s2, a2 = SEQ[(k + 1) % n][0], SEQ[(k + 1) % n][1]
            for j in range(x):
                t = (j + 1) / (x + 1)
                yield cv2.addWeighted(load(s, b - x + j), 1 - t, load(s2, a2 + j), t, 0)
os.makedirs('out', exist_ok=True)
V = os.environ.get('VER', 'v6')
tag = V if FMT == 'wide' else V + 's'
fs = list(frames())
print(FMT, len(fs), 'frames', round(len(fs) / 30, 2), 's')
np.save(f'out/{tag}_len.npy', np.array([len(fs)]))
for i in (0, 30, 60, 100, 160, 230, 330, 420, 520, len(fs) - 1):
    cv2.imwrite(f'out/{tag}_f{i:04d}.jpg', fs[i], [cv2.IMWRITE_JPEG_QUALITY, 92])
raw = b''.join(f.tobytes() for f in fs)
base = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-']
crf264 = os.environ.get('CRF264', '29'); crf9 = os.environ.get('CRF9', '41')
subprocess.run(base + ['-c:v', 'libx264', '-crf', crf264, '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'out/highlight-{tag}.tmp.mp4'], input=raw, check=True)
os.replace(f'out/highlight-{tag}.tmp.mp4', f'out/highlight-{tag}.mp4')
subprocess.run(base + ['-c:v', 'libvpx-vp9', '-crf', crf9, '-b:v', '0', '-row-mt', '1', '-deadline', 'good', '-cpu-used', '2', '-pix_fmt', 'yuv420p', '-an', f'out/highlight-{tag}.tmp.webm'], input=raw, check=True)
os.replace(f'out/highlight-{tag}.tmp.webm', f'out/highlight-{tag}.webm')
print('ok', os.path.getsize(f'out/highlight-{tag}.mp4'), os.path.getsize(f'out/highlight-{tag}.webm'))
