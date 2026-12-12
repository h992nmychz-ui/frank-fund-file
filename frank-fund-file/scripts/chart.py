"""Draw the fund's value line as a plain SVG and print the largest fall.
Usage: chart.py series.json START END out.svg
series.json: [["YYYY-MM-DD", value], ...] where value is the fund's own published
cumulative value (any base). START and END are YYYY-MM-DD.
"""
import json, sys
from datetime import date

src, start, end, out = sys.argv[1:5]
pts = sorted((d, float(v)) for d, v in json.load(open(src)))
w = [(d, v) for d, v in pts if start <= d <= end]
base = w[0][1]
w = [(d, v / base * 100) for d, v in w]

def day(d): return date.fromisoformat(d).toordinal()
W, H, L, R, T, B = 688, 190, 34, 6, 8, 20
x0, x1 = day(w[0][0]), day(w[-1][0])
lo, hi = min(v for _, v in w), max(v for _, v in w)
step = 50 if hi - lo > 120 else 25 if hi - lo > 60 else 10
y0 = int(lo // step) * step
y1 = (int(hi // step) + 1) * step
X = lambda d: L + (day(d) - x0) / (x1 - x0) * (W - L - R)
Y = lambda v: T + (y1 - v) / (y1 - y0) * (H - T - B)

s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Manrope, Helvetica, Arial, sans-serif" font-size="9.5">' % (W, H)]
for t in range(y0, y1 + 1, step):
    s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="%s"/>' % (L, Y(t), W - R, Y(t), '#101418' if t == 100 else '#D9DDDF', '0.6'))
    s.append('<text x="%d" y="%.1f" text-anchor="end" fill="#66757B">%d</text>' % (L - 6, Y(t) + 3.3, t))
for yr in range(int(w[0][0][:4]) + 1, int(w[-1][0][:4]) + 1):
    d = '%d-01-01' % yr
    s.append('<text x="%.1f" y="%d" text-anchor="middle" fill="#66757B">%d</text>' % (X(d), H - 5, yr))
    s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#D9DDDF" stroke-width="0.6"/>' % (X(d), H - B, X(d), H - B + 3))
s.append('<polyline fill="none" stroke="#101418" stroke-width="1.1" stroke-linejoin="round" points="%s"/>' % ' '.join('%.1f,%.1f' % (X(d), Y(v)) for d, v in w))
s.append('</svg>')
open(out, 'w').write('\n'.join(s))

pk = w[0]; worst = (0, None, None)
for d, v in w:
    if v > pk[1]: pk = (d, v)
    if v / pk[1] - 1 < worst[0]: worst = (v / pk[1] - 1, pk[0], d)
print('end value (start=100): %.0f' % w[-1][1])
print('largest fall: %.1f%% from %s to %s' % (worst[0] * 100, worst[1], worst[2]))
