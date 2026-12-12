"""Draw top holdings (left) linked by thin lines to their sectors (right), as inline SVG.
Usage: links.py data.json > links.svg
data.json: {"title_left": "...", "title_right": "...", "sum_label": "Summa",
            "holdings": [["Name", 8.6, "Industri"], ...], "sectors": [["Industri", 52.8], ...]}
"""
import json, sys
d = json.load(open(sys.argv[1]))
H, S = d["holdings"], d["sectors"]
fmt = lambda v: ("%.1f" % v).replace(".", ",") + " %"
W, LW, RX, RH, TOP = 460, 168, 292, 23, 30
n = len(H)
sy = lambda i: TOP + RH * (0.5 + i * (n - 1) / max(len(S) - 1, 1))
hy = lambda i: TOP + RH * (0.5 + i)
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Manrope, Helvetica, Arial, sans-serif" font-size="12.4" fill="#101418">' % (W, TOP + RH * (n + 1) + 4)]
o.append('<text x="0" y="14" font-size="14.6" font-weight="600">%s</text>' % d["title_left"])
o.append('<text x="%d" y="14" font-size="14.6" font-weight="600">%s</text>' % (RX, d["title_right"]))
pos = {name: sy(i) for i, (name, _) in enumerate(S)}
for i, (name, w, sec) in enumerate(H):
    y = hy(i)
    o.append('<text x="0" y="%.1f">%s</text><text x="%d" y="%.1f" text-anchor="end">%s</text>' % (y + 4.3, name, LW, y + 4.3, fmt(w)))
    o.append('<line x1="0" y1="%.1f" x2="%d" y2="%.1f" stroke="#D9DDDF" stroke-width="0.7"/>' % (y + RH / 2, LW, y + RH / 2))
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#66757B" stroke-width="0.7"/>' % (LW + 8, y, RX - 8, pos[sec]))
y = hy(n)
o.append('<text x="0" y="%.1f">%s</text><text x="%d" y="%.1f" text-anchor="end">%s</text>' % (y + 4.3, d.get("sum_label", "Summa"), LW, y + 4.3, fmt(sum(h[1] for h in H))))
for name, w in S:
    y = pos[name]
    o.append('<text x="%d" y="%.1f">%s</text><text x="%d" y="%.1f" text-anchor="end">%s</text>' % (RX, y + 4.3, name, W, y + 4.3, fmt(w)))
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#D9DDDF" stroke-width="0.7"/>' % (RX, y + RH / 2, W, y + RH / 2))
o.append('</svg>')
print('\n'.join(o))
