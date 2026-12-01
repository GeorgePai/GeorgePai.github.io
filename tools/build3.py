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
rep = {
    '@@WIDE@@': d['wide'], '@@STACK@@': d['stack'],
    '@@treeL@@': cls(d['tree'], 'l'), '@@treeR@@': cls(d['tree2'], 'r'),
    '@@treeBL@@': cls(d['tree2'], 'back l'), '@@treeBR@@': cls(d['tree'], 'back r'),
    '@@WINDCSS@@': d['windcss'],
    '@@LOGO@@': '<span class="lg-l">' + logo['stack'] + '</span><span class="lg-c">' + logo['stackc'] + '</span>',
    '@@phone@@': d['icons']['phone'], '@@pc@@': d['icons']['pc'], '@@tall@@': d['icons']['tall'], '@@wide_ic@@': d['icons']['wide'],
}
for k, v in rep.items():
    assert k in s, k
    s = s.replace(k, v)
assert '@@' not in s
open(sys.argv[1], 'w').write(s)
print('ok', len(s))
