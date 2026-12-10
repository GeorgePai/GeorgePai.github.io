import re, html, sys
def tomd(s):
    s = re.sub(r'<span style="white-space:nowrap">(.*?)</span>', r'\1', s)
    s = re.sub(r'<a class="lk" href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f'[{m.group(2)}]({("https://potatopai.com" + m.group(1)) if m.group(1).startswith("/") else m.group(1)})', s)
    s = re.sub(r'<b>(.*?)</b>', r'**\1**', s)
    s = re.sub(r'\s*<h1>(.*?)</h1>', r'\n### \1', s)
    s = re.sub(r'\s*<h2>(.*?)</h2>', r'\n\n#### \1\n', s)
    s = re.sub(r'\s*<li>(.*?)</li>', r'\n- \1', s)
    s = re.sub(r'\s*<p class="upd">(.*?)</p>', r'\n\n\1', s)
    s = re.sub(r'\s*<p[^>]*>(.*?)</p>', r'\n\n\1', s)
    s = re.sub(r'</?(ul|section|div)[^>]*>', '', s)
    s = html.unescape(s)
    s = '\n'.join(l.strip() for l in s.split('\n'))
    s = re.sub(r'\n{3,}', '\n\n', s)
    s = re.sub(r'(\n#### [^\n]+\n)\n+(- )', r'\1\2', s)
    return s.strip() + '\n'
if __name__ == '__main__':
    n = sys.argv[1]
    print(tomd(open(f'/home/claude/legal/{n}.zh.html', encoding='utf-8').read()))
