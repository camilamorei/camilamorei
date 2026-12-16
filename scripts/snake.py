"""Generates profile/snake.svg: a purple snake crawling over the contribution grid."""
import json, os, sys, urllib.request

USER = os.environ.get("GH_USER", "camilamorei")
OUT = sys.argv[1] if len(sys.argv) > 1 else "profile/snake.svg"
COLORS = ["#161b22", "#450a0a", "#991b1b", "#dc2626", "#ef4444"]
SNAKE = "#fca5a5"
CS, GAP, PAD, STEP, LENGTH = 12, 3, 16, 0.07, 6

query = '{user(login:"%s"){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount weekday}}}}}}' % USER
req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": query}).encode(),
    headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"},
)
weeks = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]

def level(c):
    return 0 if c == 0 else 1 if c < 3 else 2 if c < 6 else 3 if c < 10 else 4

def pos(x, y):
    return PAD + x * (CS + GAP), PAD + y * (CS + GAP)

cells = []
for x, w in enumerate(weeks):
    for d in w["contributionDays"]:
        px, py = pos(x, d["weekday"])
        cells.append(f'<rect x="{px}" y="{py}" width="{CS}" height="{CS}" rx="2" fill="{COLORS[level(d["contributionCount"])]}"/>')

# serpentine path: down one column, up the next
path = []
for x in range(len(weeks)):
    path += [(x, y) for y in (range(7) if x % 2 == 0 else range(6, -1, -1))]
n = len(path)
dur = n * STEP
kt = ";".join(f"{i / n:.4f}" for i in range(n))

segs = []
for k in range(LENGTH):
    size = CS - k * 0.6
    off = (CS - size) / 2
    trail = ([path[0]] * k + path)[:n]
    xs = ";".join(f"{pos(*p)[0] + off:.1f}" for p in trail)
    ys = ";".join(f"{pos(*p)[1] + off:.1f}" for p in trail)
    segs.append(
        f'<rect width="{size:.1f}" height="{size:.1f}" rx="3" fill="{SNAKE}" opacity="{1 - k * 0.12:.2f}">'
        f'<animate attributeName="x" calcMode="discrete" values="{xs}" keyTimes="{kt}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
        f'<animate attributeName="y" calcMode="discrete" values="{ys}" keyTimes="{kt}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>'
    )

w, h = 2 * PAD + len(weeks) * (CS + GAP), 2 * PAD + 7 * (CS + GAP)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
       f'<rect width="100%" height="100%" rx="6" fill="#0d1117"/>{"".join(cells)}{"".join(reversed(segs))}</svg>')
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w").write(svg)
print("wrote", OUT)
