"""Potato Pai 網站 BGM「落葉午後」：D 大調、88 BPM、4/4，秋天午後的溫暖抒情（J-pop 抒情曲的編制方向）。
Pai 2026-12-18 給的參考是一首秋天午後主題的抒情歌；這裡只參考「風格」（溫暖、慢、木吉他分解和弦＋鋼琴主旋律、
主歌→導歌→副歌的結構），旋律、和弦進行、編曲全部手寫原創，沒有取用任何既有曲目。
編制：鋼弦木吉他分解和弦、鋼琴主旋律、長笛（第二輪主歌、副歌疊奏）、鐵琴（前奏／間奏小動機）、弦樂鋪底、指彈貝斯、輕鼓組（邊擊、沙鈴）。
結構（52 小節、約 142 秒，無縫循環）：前奏 4 → 主歌 8 → 導歌 4 → 副歌 8 → 間奏 4 → 主歌 8（長笛）→ 導歌 4 → 副歌 8（加厚）→ 尾奏 4
執行：python3 afternoon.py → out/afternoon.mp3（響度 −20 LUFS）"""
from lib import Song, chord, near, export, P

OUT = '/home/claude/sitebgm/out'

INTRO = ['Dmaj7', 'Gmaj7', 'Dmaj7', 'Asus4 A']
VERSE = ['D', 'A/C#', 'Bm7', 'F#m7', 'Gmaj7', 'D/F#', 'Em7', 'Asus4 A']
PRE = ['Gmaj7', 'A/G', 'F#m7 Bm7', 'Em7 A7']
CHORUS = ['Gmaj7', 'A', 'F#m7', 'Bm7', 'Em7', 'A', 'F#m7 Bm7', 'Em7 A']
FORM = [('in', INTRO), ('v1', VERSE), ('p1', PRE), ('c1', CHORUS), ('it', INTRO), ('v2', VERSE), ('p2', PRE), ('c2', CHORUS), ('out', INTRO)]

# ---- 旋律（每小節一組；強拍都落在和弦音上）----
M_IN = [[('A5', .5), ('F#5', .5), ('C#6', 1), ('A5', 1), ('E5', 1)],
        [('B5', 1), ('F#5', 1), ('D6', 1.5), ('B5', .5)],
        [('A5', .5), ('F#5', .5), ('E5', 1), ('F#5', 1), ('A5', 1)],
        [('D6', 1.5), ('C#6', .5), ('A5', 2)]]
M_V = [[('F#4', 1), ('A4', 1), ('D5', 1.5), ('C#5', .5)],
       [('C#5', 1.5), ('B4', .5), ('A4', 2)],
       [('B4', 1), ('D5', 1), ('F#5', 1.5), ('E5', .5)],
       [('C#5', 2), ('A4', 1), ('r', 1)],
       [('B4', 1), ('D5', 1), ('F#5', 1), ('E5', .5), ('D5', .5)],
       [('D5', 1.5), ('A4', .5), ('F#4', 2)],
       [('G4', 1), ('B4', 1), ('E5', 1), ('D5', 1)],
       [('D5', 2), ('C#5', 1.5), ('r', .5)]]
M_P = [[('D5', .5), ('E5', .5), ('F#5', 1), ('G5', 1), ('F#5', 1)],
       [('E5', 1.5), ('C#5', .5), ('A4', 2)],
       [('C#5', 1), ('E5', 1), ('D5', 1), ('F#5', 1)],
       [('G5', 1.5), ('F#5', .5), ('E5', 1), ('C#5', 1)]]
M_C = [[('B5', 1.5), ('A5', .5), ('F#5', 1), ('D5', 1)],
       [('E5', 1), ('C#6', 1.5), ('B5', .5), ('A5', 1)],
       [('A5', 1.5), ('F#5', .5), ('C#6', 2)],
       [('B5', 1), ('A5', 1), ('F#5', 2)],
       [('G5', 1), ('B5', 1), ('E6', 1.5), ('D6', .5)],
       [('C#6', 1.5), ('B5', .5), ('A5', 1), ('E5', 1)],
       [('A5', 1), ('C#6', 1), ('D6', 1.5), ('C#6', .5)],
       [('B5', 1), ('G5', 1), ('A5', 2)]]
M_OUT = M_IN[:3] + [[('D6', 2), ('r', 2)]]

import math, pretty_midi as pmid


def phrase(s, key, bar0, bars, base, amp=10, oct=0, legato=1.0, peak=0.62, end_soft=10, rubato=True, swell=0):
    """有感情的旋律：一句（通常 4 小節）用同一個呼吸——
    力道＝句子弧線（往高點漸強、句尾漸弱）＋旋律走向（越高越亮）＋拍位（正拍稍重、反拍輕）＋一點點隨機；
    時間＝句首稍微晚一點進來、句尾放慢拖長一點、每個音前後幾毫秒的人味誤差。swell＝整句往後漸強的量（導歌用）"""
    r = s.rng; notes = []; b = bar0 * 4
    for m in bars:
        for nm, d in m:
            if nm != 'r': notes.append((b, d, P(nm) + 12 * oct))
            b += d
    if not notes: return
    t0, t1 = notes[0][0], notes[-1][0] + notes[-1][1]; span = max(1e-6, t1 - t0)
    mean = sum(n[2] for n in notes) / len(notes)
    for i, (bt, d, pitch) in enumerate(notes):
        u = (bt - t0) / span                                     # 這個音在句子裡的位置 0～1
        arch = math.sin(math.pi * min(1, u / (2 * peak))) if u < peak else math.cos(math.pi / 2 * (u - peak) / (1 - peak))
        v = base + amp * (arch - 0.5) + swell * u
        v += (pitch - mean) * 0.7                                # 旋律往上走就亮一點
        inbar = bt % 4
        v += 4 if inbar == 0 else 2 if inbar == 2 else -1 if inbar % 1 == 0 else -5   # 拍位輕重
        if d <= 0.5: v -= 3                                      # 經過音輕輕帶過
        if i == len(notes) - 1: v -= end_soft                    # 句尾收起來
        v += r.uniform(-3, 3)
        late = 0.0
        if rubato:
            if i == 0: late += 0.018                             # 句首晚一點點進來（吸一口氣）
            if u > 0.85: late += 0.025 * (u - 0.85) / 0.15        # 句尾放慢
        st = max(0, s.sec(bt) + late + r.uniform(-0.009, 0.009))
        en = s.sec(bt + d * legato) + (0.06 if i == len(notes) - 1 else 0.0)
        s.I[key].notes.append(pmid.Note(velocity=int(max(18, min(112, v))), pitch=pitch, start=st, end=max(st + 0.05, en)))


def pedal(s, key, bar0, chords):
    """延音踏板：每換一個和弦就換踏（先放開、新和弦進來後再踩），聲音連起來、比較溫柔"""
    for k, c in enumerate(chords):
        parts = c.split(); L = 4 / len(parts)
        for j in range(len(parts)):
            t = s.sec((bar0 + k) * 4 + j * L)
            cc = s.I[key].control_changes
            cc.append(pmid.ControlChange(64, 0, max(0, t - 0.015))); cc.append(pmid.ControlChange(64, 110, t + 0.06))


def softarp(s, key, bar0, chords, pat, center, base, step=0.5, cresc=0):
    """吉他分解和弦：小節第一個音最穩、正拍次之、反拍最輕；每個音一點點時間和力道的差異；cresc＝這段往後漸強"""
    r = s.rng; n = len(chords)
    for k, c in enumerate(chords):
        parts = c.split(); per = int(4 / step / len(parts))
        for j, part in enumerate(parts):
            _, pcs, _ = chord(part); notes = sorted(near(pc, center) for pc in pcs)
            for t in range(per):
                idx = pat[(j * per + t) % len(pat)]
                if idx < 0: continue
                p = notes[idx % len(notes)] + 12 * (idx // len(notes))
                bt = (bar0 + k) * 4 + (j * per + t) * step; inbar = bt % 4
                v = base + cresc * (k + t / per) / n + (6 if inbar == 0 else 2 if inbar % 1 == 0 else -3) + r.uniform(-4, 4)
                st = max(0, s.sec(bt) + r.uniform(-0.008, 0.012))
                s.I[key].notes.append(pmid.Note(velocity=int(max(15, min(100, v))), pitch=p, start=st, end=s.sec(bt + step * 1.6)))


def rollcomp(s, key, bar0, CH, beats, center, base, dur=1.8):
    """副歌鋼琴和弦：從低到高輕輕滾過去（不是三個音同時砸下去），最上面的音稍微帶出來"""
    r = s.rng
    for k, c in enumerate(CH):
        parts = c.split()
        for bt in beats:
            part = parts[min(len(parts) - 1, int(bt / (4 / len(parts))))]
            _, pcs, _ = chord(part); ps = sorted(near(pc, center) for pc in pcs[:4])
            accent = 3 if bt == 0 else -2
            for j, p in enumerate(ps):
                v = base + accent + (3 if j == len(ps) - 1 else -2 * (j == 1)) + r.uniform(-3, 3)
                st = s.sec((bar0 + k) * 4 + bt) + j * 0.022 + r.uniform(0, 0.01)
                s.I[key].notes.append(pmid.Note(velocity=int(max(15, min(100, v))), pitch=p, start=st, end=s.sec((bar0 + k) * 4 + bt + dur)))


def comp(s, key, bar0, CH, beats, center=60, vel=40, n=3, dur=0.9):
    for k, c in enumerate(CH):
        parts = c.split()
        for bt in beats:
            part = parts[min(len(parts) - 1, int(bt / (4 / len(parts))))]
            _, pcs, _ = chord(part)
            for j, pc in enumerate(pcs[:n]): s.n(key, near(pc, center), (bar0 + k) * 4 + bt + j * 0.015, dur, vel)


def song():
    s = Song(88, 918); s.bpb = 4; s.melk = ['pn', 'fl']
    s.inst('gt', 25, 70, 50, 60, 10)      # 鋼弦木吉他：分解和弦（整首）
    s.inst('pn', 0, 76, 66, 78)           # 鋼琴：主旋律（音量調低、力道用表情控制）
    s.inst('pc', 0, 56, 60, 78)           # 鋼琴：副歌和弦（滾奏、很輕）
    s.inst('fl', 73, 74, 78, 80, 10)      # 長笛：第二輪主歌、副歌疊奏
    s.inst('gl', 9, 60, 70, 90)           # 鐵琴：前奏／間奏／尾奏的小動機
    s.inst('st', 49, 56, 64, 100)         # 弦樂鋪底
    s.inst('bs', 33, 78, 64, 30)          # 指彈貝斯
    s.inst('dr', 0, 56, 64, 40, drum=True)
    CH = []
    for _, c in FORM: CH += c
    s.CH = CH
    total = len(CH)
    for rnd in (0, 1):                     # 寫兩輪，渲染後取第二輪 → 殘響接回開頭，無縫循環
        bar = rnd * total
        for name, chs in FORM:
            n = len(chs)
            calm = name in ('in', 'it', 'out')
            softarp(s, 'gt', bar, chs, [0, 2, 1, 3, 2, 1, 3, 2], 55, 44 if calm else 40, cresc=6 if name[0] == 'p' else 0)
            pedal(s, 'pn', bar, chs); pedal(s, 'pc', bar, chs)
            if calm:
                mm = M_OUT if name == 'out' else M_IN
                phrase(s, 'gl', bar, mm, 52, amp=10, end_soft=12 if name == 'out' else 6)
                s.bass('bs', bar, chs, [(0, 2, 'R'), (2, 2, '5')], 40, 56)
                if name != 'in': s.drums(bar, n, {70: [0, .5, 1, 1.5, 2, 2.5, 3, 3.5]}, 26)   # 沙鈴
                s.pad('st', bar, chs, 62, 24)
            elif name[0] == 'v':
                if name == 'v1':                                    # 第一輪主歌：鋼琴輕聲唱，兩句各自有呼吸
                    phrase(s, 'pn', bar, M_V[:4], 50, amp=12); phrase(s, 'pn', bar + 4, M_V[4:], 53, amp=12, end_soft=12)
                else:                                               # 第二輪主歌：長笛唱，鋼琴低八度很輕地陪
                    phrase(s, 'fl', bar, M_V[:4], 62, amp=12); phrase(s, 'fl', bar + 4, M_V[4:], 64, amp=12, end_soft=10)
                    phrase(s, 'pn', bar, M_V[:4], 30, amp=8, oct=-1); phrase(s, 'pn', bar + 4, M_V[4:], 32, amp=8, oct=-1)
                s.bass('bs', bar, chs, [(0, 1.5, 'R'), (1.5, .5, '5'), (2, 2, 'R')], 40, 62)
                s.drums(bar, n, {37: [1, 3], 42: [0, 1, 2, 3], 36: [0, 2.5]}, 32)
                s.pad('st', bar + 4, chs[4:], 60, 22)
            elif name[0] == 'p':                                    # 導歌：一路漸強，接到副歌
                phrase(s, 'pn', bar, M_P, 52, amp=8, swell=14, end_soft=0, peak=0.9)
                if name == 'p2': phrase(s, 'fl', bar, M_P, 46, amp=8, swell=12, end_soft=0, peak=0.9)
                s.bass('bs', bar, chs, [(0, 1, 'R'), (1.5, .5, 'R'), (2, 1, '5'), (3, 1, '8')], 40, 66)
                s.drums(bar, n, {37: [1, 3], 42: [0, .5, 1, 1.5, 2, 2.5, 3, 3.5], 36: [0, 2, 2.5]}, 34)
                s.pad('st', bar, chs, 62, 32)
            else:                                                   # 副歌：最亮但不砸，兩句一起一落
                hi = name == 'c2'
                phrase(s, 'pn', bar, M_C[:4], 62 if hi else 60, amp=14); phrase(s, 'pn', bar + 4, M_C[4:], 64 if hi else 61, amp=14, end_soft=12)
                if hi:
                    phrase(s, 'fl', bar, M_C[:4], 50, amp=10, oct=-1); phrase(s, 'fl', bar + 4, M_C[4:], 52, amp=10, oct=-1)
                rollcomp(s, 'pc', bar, chs, [0, 2], 60, 34 if not hi else 38)
                s.bass('bs', bar, chs, [(0, 1, 'R'), (1.5, .5, 'R'), (2, 1, '5'), (3, .5, '8'), (3.5, .5, '5')], 40, 70)
                s.drums(bar, n, {36: [0, 2.5], 38: [1, 3], 42: [0, .5, 1, 1.5, 2, 2.5, 3, 3.5]}, 36)
                s.n('dr', 49, bar * 4, 1.5, 46)                     # 副歌第一拍輕輕一下銅鈸
                s.pad('st', bar, chs, 64, 38 if not hi else 44)
            bar += n
    return s, total * 4


if __name__ == '__main__':
    s, beats = song()
    L, li = export('afternoon', s, beats, OUT, lufs=-20, br='112k')
    print('afternoon', round(L, 1), 's', 'raw LUFS', li)
