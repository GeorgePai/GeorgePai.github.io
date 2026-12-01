# Assemble index.html v3 from head + style/body + script and pixgen3 output.
import json, random, sys
d = json.load(open('/home/claude/tools/pix3.json'))
logo = json.load(open('/home/claude/tools/logo.json'))
head = open('/home/claude/tools/v3_head.html').read().replace('content="#0b0a09"', 'content="#0a0a0a"').replace('/games/alphapotato/poster.jpg', '/games/alphapotato/poster-v4.jpg')
body = open('/home/claude/tools/v3_style_body.html').read()
script = open('/home/claude/tools/v3_script.html').read()
s = head + body + script
def cls(svg, c, extra=''):
    return svg.replace('class="tree"', f'class="tree {c}"').replace('class="cloud"', f'class="cloud {c}"', 1)
rnd = random.Random(3)
petals = ''.join(
    f'<i style="--x:{rnd.randint(-8,86)}%;--d:{rnd.uniform(7,13):.1f}s;--dl:{-rnd.uniform(0,13):.1f}s;--dx:{rnd.randint(80,170)}px;--wb:{rnd.choice([-1,1])*rnd.randint(6,14)}px;--tb:{rnd.uniform(.5,.9):.2f}s;'
    f'--c:{rnd.choice(["#29713c","#6fbf5a","#a6c97c","#c9eed3"])}"></i>' for _ in range(12)) + ''.join(
    f'<b style="--x:{rnd.randint(4,96)}%;--d:{rnd.uniform(9,15):.1f}s;--dl:{-rnd.uniform(0,15):.1f}s;--dx:{rnd.choice([-1,1])*rnd.randint(10,50)}px"></b>' for _ in range(8))
# 陣風葉：大陣風 7 片（約 0.9s 起）、小陣風 3 片（約 5.2s 起），每 10 秒一輪，和樹的擺動同一個週期
grnd = random.Random(11)
def gleaf(t0):
    a1 = grnd.choice([-1, 1]) * grnd.randint(2, 5)
    return (f'<i style="--y:{grnd.randint(18, 62)}%;--gd:{t0 + grnd.uniform(0, .5):.2f}s;--tb:{grnd.uniform(.35, .6):.2f}s;'
            f'--a1:{a1};--a2:{-a1 + grnd.randint(-1, 2)};--a3:{a1 + grnd.randint(0, 3)};--a4:{grnd.randint(3, 8)};'
            f'--c:{grnd.choice(["#a6c97c", "#6f9152", "#c9eed3", "#6fbf5a"])}"></i>')
gusts = ''.join(gleaf(0.9) for _ in range(7)) + ''.join(gleaf(5.2) for _ in range(3))
rep = {
    '@@WIDE@@': d['wide'], '@@STACK@@': d['stack'],
    '@@treeL@@': cls(d['tree'], 'l'), '@@treeR@@': cls(d['tree2'], 'r'),
    '@@treeBL@@': cls(d['tree2'], 'back l'), '@@treeBR@@': cls(d['tree'], 'back r'),
    '@@petals@@': petals, '@@WINDCSS@@': d['windcss'], '@@gusts@@': gusts,
    '@@LOGO@@': '<span class="lg-l">' + logo['stack'] + '</span><span class="lg-c">' + logo['stackc'] + '</span>',
    '@@phone@@': d['icons']['phone'], '@@pc@@': d['icons']['pc'], '@@tall@@': d['icons']['tall'], '@@wide_ic@@': d['icons']['wide'],
}
for k, v in rep.items():
    assert k in s, k
    s = s.replace(k, v)
assert '@@' not in s
open(sys.argv[1], 'w').write(s)
print('ok', len(s))
