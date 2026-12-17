# Alpha Potato 首頁精華影片 V5 錄影器：遊戲時鐘逐格推進，每個場景存 30fps JPEG。
# 用法：python3 rec5.py <場景名,...|all>   場景見 SCENES
import sys, os, json, shutil, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib5 import *
from guild5 import GUILD, ARRANGE, EMO
OUT = os.environ.get('OUT', '/home/claude/hl5/frames')
ease = lambda u: 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, u)))

def battle(pg, d, n, args, zoom=None, cast=None, bot=True):
    r = pg.evaluate(BATTLE5, args)
    for i in range(n):
        if cast is not None and i == cast: pg.evaluate(CAST)
        if zoom: pg.evaluate(f'G.Render.cam.zoom = {zoom(i / max(1, n - 1)):.4f}')
        step(pg); shot(pg, f'{d}/{i:04d}.jpg')
    return r

WARD_SEQ = [('hero', 'leafy_lg', 20), ('hero', 'necro_lg', 15), ('hero', 'cannon_gd', 15), ('hero', 'es_sv', 15),
            ('minion', 'gun_mc', 14), ('minion', 'blower_mgd', 14), ('wing', 'phoenix', 18)]
# 直式（給手機正方形版）不放翅膀頁：翅膀頁下方的清單會被正方形框切到
WARD_SEQ_P = [('hero', 'leafy_lg', 22), ('hero', 'necro_lg', 17), ('hero', 'cannon_gd', 17), ('hero', 'es_sv', 17), ('minion', 'gun_mc', 18), ('minion', 'blower_mgd', 20)]
# 英文版：傳說造型的副標（「… Exclusive Legendary Skin」）和純銀的「Silver Set · trade for keys」太長會跑馬燈，
# 看起來像字被切掉 → 英文版只拍純金英雄、小兵、翅膀（遊戲開發修好後可以換回原本的順序）
if os.environ.get('GLANG') == 'en':
    WARD_SEQ = [('hero', 'cannon_gd', 24), ('hero', 'necro_gd', 20), ('minion', 'gun_mc', 18), ('minion', 'blower_mgd', 16), ('wing', 'phoenix', 33)]
    WARD_SEQ_P = [('hero', 'cannon_gd', 28), ('hero', 'necro_gd', 24), ('minion', 'gun_mc', 30), ('minion', 'blower_mgd', 29)]
def ward(pg, d, n, seq=None):
    pg.evaluate("(() => { window.__noUI = false; G.UI.goTitle(); if (G.Menus.devAsk) G.Menus.devAsk(false); G.Menus.ui.go('team'); })()")
    i = 0
    for tab, sid, k in (seq or WARD_SEQ):
        if tab == 'wing': pg.evaluate(f"G.Cos.equip('{sid}')"); pg.evaluate("G.CosUI.openWardrobe('wing')")
        else: pg.evaluate(f"G.CosUI.openWardrobe('{tab}', '{sid}')")
        if i == 0: step(pg, 12)
        for _ in range(k): step(pg); shot(pg, f'{d}/{i:04d}.jpg'); i += 1
    return i

# 英文版：示範資料的名字遊戲會自己翻，只有「小派」沒有對照，給一個英文名
EN_NAMES = {'小派': 'Pai', '葉子王': 'Tater'}   # 頒獎台上名字太長會跑馬燈，換短名
def rank(pg, d, n, cat=1):
    pg.evaluate("""(() => { const EN_NAMES = """ + json.dumps(EN_NAMES, ensure_ascii=False) + """; window.__noUI = false; G.Rank._mock(); G.Menus.ui.go('rank'); G.RankUI.cat(""" + str(cat) + """);
      const D = G.Rank.board(); for (const k in (D && D.cats) || {}) for (const row of D.cats[k]) { if (G.LANG === 'en' && EN_NAMES[row[1]]) row[1] = EN_NAMES[row[1]]; if (String(row[1]).length > 8) row[1] = G.LANG === 'en' ? 'PeaPod' : '小豌豆'; }   // 示範資料裡的超長名字會跑馬燈，換成短名；英文版換成英文玩家名
      const cw = G.cnW; G.cnW = (s, ...a) => (typeof s === 'string' && s.indexOf(' 人・') >= 0) ? 1e4 : cw(s, ...a); })()""")
    step(pg, 40)
    for i in range(n): step(pg); shot(pg, f'{d}/{i:04d}.jpg')

# V5.3.4 起翅膀 1:1、Pai 12-17「角色擠在一起」→ 只留 4 位、每人 1 隻小兵、名字藏起來，左右對稱圍營火：
# 有翅膀的兩位在前排左右（翅膀不重疊、不擋營火），沒翅膀的兩位在後排
GUILD_KEEP = {"阿哲": ["leafy", "leafy_lg", "phoenix", "leafblower"], "Mia_L": ["quickleafy", "", "seraph", "seedshooter"],
              "小魚乾": ["spearleafy", "spear_lg", "", "twinflower"], "豆花妹": ["eliteleafy", "", "", "fruitpult"]}
GUILD_CFG = {"at": [["阿哲", -47, 18, 1, 30], ["Mia_L", 44, 18, -1, 30], ["小魚乾", -18, -12, 1, 30], ["豆花妹", 18, -12, -1, 30]]}
GUILD_EMO = {24: ['阿哲', 'e_heart'], 66: ['豆花妹', 'e_note'], 108: ['Mia_L', 'e_spark'], 150: ['小魚乾', 'e_heart']}
def guild(pg, d, n):
    pg.evaluate(GUILD, [0, GUILD_KEEP]) if False else pg.evaluate(f'(() => ({GUILD})(0, {json.dumps(GUILD_KEEP, ensure_ascii=False)}))()'); step(pg, 3)
    print(json.dumps(pg.evaluate(ARRANGE, GUILD_CFG), ensure_ascii=False)[:300])
    for i in range(n):
        if i in GUILD_EMO: pg.evaluate(EMO, GUILD_EMO[i])
        step(pg); shot(pg, f'{d}/{i:04d}.jpg')

P = {"exp0": 99999, "park": True, "tp": True}
SCENES = {
  # 名稱: (viewport, 格數, 函式, 參數)
  'hook':    ((960, 540), 76, lambda pg, d, n: battle(pg, d, n, [10, 'cannonleafy', 'cannon_lg', 'seraph', 75, 1.3, dict(P, hold=True)], zoom=lambda u: 1.3 + 0.45 * ease(u * 1.35), cast=8)),
  'snow':    ((960, 540), 40, lambda pg, d, n: battle(pg, d, n, [6, 'necroleafy', 'necro_lg', 'phoenix', 70, 1.45, P])),
  'autumn':  ((960, 540), 40, lambda pg, d, n: battle(pg, d, n, [2, 'spearleafy', 'spear_sv', 'leaf', 70, 1.45, P])),
  'lava':    ((960, 540), 40, lambda pg, d, n: battle(pg, d, n, [8, 'muscleleafy', 'muscle_gd', 'diamond', 70, 1.45, P])),
  'endless': ((960, 540), 110, lambda pg, d, n: battle(pg, d, n, [11, 'eliteleafy', 'elite_lg', 'phoenix', 240, 1.0, {"eft": 5}], zoom=lambda u: 1.0 - 0.24 * ease(u))),
  'ward':    ((960, 540), 111, ward),
  'ward_p':  ((540, 960), 111, lambda pg, d, n: ward(pg, d, n, WARD_SEQ_P)),
  'rank':    ((960, 540), 96, rank),
  # 英文直式：無盡的「Wave 118」在窄的頒獎台上會擠在一起 → 改拍深淵速通（時間比較短）
  'rank_p':  ((540, 960), 96, lambda pg, d, n: rank(pg, d, n, 3 if os.environ.get('GLANG') == 'en' else 1)),
  'guild':   ((1920, 1080), 190, guild),
}

def main():
    want = sys.argv[1] if len(sys.argv) > 1 else 'all'
    names = [k for k in SCENES if want == 'all' or k in want.split(',')]
    with sync_playwright() as p:
        b = browser(p)
        for name in names:
            (vw, vh), n, fn = SCENES[name]
            d = os.path.join(OUT, name); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            pg = page(b, vw, vh); pg.evaluate(BOT5)
            r = fn(pg, d, n)
            print(name, n, r, 'PAGEERR' if pg._errs else '', pg._errs[:2], flush=True)
            pg.close()
        b.close()
main()
