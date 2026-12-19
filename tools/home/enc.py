import os, subprocess, cv2, numpy as np, json, sys
P = os.environ.get('P', '/home/claude/intro/page/media')
def encode(frames, w, h, out, crf264=27, crf9=38):
    raw = b''.join(f.tobytes() for f in frames)
    base = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '30', '-i', '-']
    subprocess.run(base + ['-c:v', 'libx264', '-crf', str(crf264), '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', out + '.tmp.mp4'], input=raw, check=True)
    os.replace(out + '.tmp.mp4', out + '.mp4')
    subprocess.run(base + ['-c:v', 'libvpx-vp9', '-crf', str(crf9), '-b:v', '0', '-row-mt', '1', '-deadline', 'good', '-cpu-used', '3', '-pix_fmt', 'yuv420p', '-an', out + '.tmp.webm'], input=raw, check=True)
    os.replace(out + '.tmp.webm', out + '.webm')
    return os.path.getsize(out + '.mp4'), os.path.getsize(out + '.webm')
def cyc(frames, x):
    # 頭尾淡接，循環時看不出接縫
    n = len(frames); out = frames[x:n - x]
    for j in range(x):
        t = (j + 1) / (x + 1)
        out.append(cv2.addWeighted(frames[n - x + j], 1 - t, frames[j], t, 0))
    return out
what = sys.argv[1]
if what == 'stage':
    for sid in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'e']:
        fr = [cv2.imread(f'trailers/{sid}/{i:04d}.jpg') for i in range(480)]
        key = 'e' if sid == 'e' else f's{sid}'
        print(key, encode(fr, 640, 360, f'{P}/stage/{key}', 28, 40), flush=True)
        cv2.imwrite(f'{P}/stage/{key}.jpg', fr[150], [cv2.IMWRITE_JPEG_QUALITY, 85])
        cv2.imwrite(f'{P}/stage/{key}_t.jpg', cv2.resize(fr[150], (320, 180), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 85])
if what in ('play', 'play_en'):
    src, suf = ('play_en', '_en') if what == 'play_en' else ('play', '')
    for n, (w, h) in {'port': (540, 960), 'land': (788, 444), 'desk': (960, 540)}.items():
        fr = cyc([cv2.imread(f'{src}/{n}/{i:04d}.jpg')[:h, :w].copy() for i in range(180)], 10)
        raw = b''.join(f.tobytes() for f in fr); out = f'{P}/play/{n}{suf}'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '30', '-i', '-',
                        '-c:v', 'libx264', '-crf', '33', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', out + '.tmp.mp4'], input=raw, check=True)
        os.replace(out + '.tmp.mp4', out + '.mp4')
        cv2.imwrite(out + '.jpg', fr[0], [cv2.IMWRITE_JPEG_QUALITY, 85])
        print(n + suf, os.path.getsize(out + '.mp4'), flush=True)
if what in ('auto', 'auto_en'):   # 單手模式短片（tools/hl5/auto_rec.py 錄的，手機直向 540×960）
    suf = '_en' if what == 'auto_en' else ''
    fr = cyc([cv2.imread(f'play/auto{suf}/{i:04d}.jpg') for i in range(180)], 10)
    raw = b''.join(f.tobytes() for f in fr); out = f'{P}/play/auto{suf}'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '540x960', '-r', '30', '-i', '-',
                    '-c:v', 'libx264', '-crf', '33', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', out + '.tmp.mp4'], input=raw, check=True)
    os.replace(out + '.tmp.mp4', out + '.mp4')
    cv2.imwrite(out + '.jpg', fr[0], [cv2.IMWRITE_JPEG_QUALITY, 85])
    print('auto' + suf, os.path.getsize(out + '.mp4'), flush=True)
if what == 'guild':
    fr = [cv2.resize(cv2.imread(f'/home/claude/hl5/frames/guild/{i:04d}.jpg'), (960, 540), interpolation=cv2.INTER_AREA) for i in range(10, 170)]
    fr = cyc(fr, 12)
    print('guild', encode(fr, 960, 540, f'{P}/guild', 27, 38))
    cv2.imwrite(f'{P}/guild.jpg', fr[0], [cv2.IMWRITE_JPEG_QUALITY, 85])
if what == 'skill':
    os.makedirs(f'{P}/skill', exist_ok=True)
    tot = 0
    for d in sorted(os.listdir('skills')):
        fr = cyc([cv2.imread(f'skills/{d}/{i:04d}.jpg') for i in range(90)], 8)
        raw = b''.join(f.tobytes() for f in fr)
        out = f'{P}/skill/{d}'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '640x360', '-r', '30', '-i', '-',
                        '-c:v', 'libx264', '-crf', '30', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', out + '.tmp.mp4'], input=raw, check=True)
        os.replace(out + '.tmp.mp4', out + '.mp4')
        cv2.imwrite(out + '.jpg', cv2.imread(f'skills/{d}/0030.jpg'), [cv2.IMWRITE_JPEG_QUALITY, 80])
        tot += os.path.getsize(out + '.mp4') + os.path.getsize(out + '.jpg')
    print('skill', len(os.listdir(f'{P}/skill')), round(tot / 1e6, 2), 'MB')
