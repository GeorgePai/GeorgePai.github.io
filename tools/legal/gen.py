# Build /privacy/, /terms/, /refund/ from tpl.html (privacy page template) + zh/en fragments.
import sys, os
D = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]
tpl = open(f'{D}/tpl.html', encoding='utf-8').read()
pages = {
  'privacy': ('隱私權政策 · Potato Pai', 'Privacy Policy · Potato Pai', 'Potato Pai 隱私權政策：我們存了什麼、存多久、怎麼刪除。'),
  'terms':   ('使用條款 · Potato Pai', 'Terms of Use · Potato Pai', 'Potato Pai 使用條款：經營者資訊、帳號、付費商品、解除與終止。'),
  'refund':  ('退款規則 · Potato Pai', 'Refund Policy · Potato Pai', 'Potato Pai 退款規則：哪些情況可以退款、怎麼申請。'),
}
for name, (tzh, ten, desc) in pages.items():
    zh = open(f'{D}/{name}.zh.html', encoding='utf-8').read().rstrip('\n')
    en = open(f'{D}/{name}.en.html', encoding='utf-8').read().rstrip('\n')
    s = tpl.replace('@@TZH@@', tzh).replace('@@TEN@@', ten).replace('@@DESC@@', desc).replace('@@CONTENT@@', zh + '\n\n' + en)
    assert '@@' not in s
    os.makedirs(f'{out}/{name}', exist_ok=True)
    open(f'{out}/{name}/index.html', 'w', encoding='utf-8').write(s)
    print(name, len(s))
