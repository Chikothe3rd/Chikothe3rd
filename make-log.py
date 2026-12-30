"""Draws the career log on my profile. Run: python3 make-log.py"""
from html import escape

LAYERS = [  # newest first, the way a drill meets the ground
    ("2026", "BSc in Computing, with Merit", "Cavendish University Zambia, October", "azurite"),
    ("2026", "IT Assistant", "Quest Financial Services, June to November", "malachite"),
    ("2026", "Usability tester, small-scale mining system", "Impact Hub Lusaka with UNDP and the Ministry of Mines, February to April", "azurite"),
    ("2025", "IT and Communications Officer", "Impact Hub Lusaka. Helped design, test and launch its learning system", "light"),
    ("2024", "Technical support, part-time", "United Nations Youth Chapter, Cavendish University", "rock"),
    ("2023", "Web developer, volunteer", "Law Bridge Zambia", "malachite"),
]
ROW, TOP, W = 58, 78, 840
H = TOP + ROW * len(LAYERS) + 16

out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Career log of Chikoma Sakala, drawn as a drill core from 2026 at the surface down to 2023</title>
<style>
text {{ font-family: system-ui, -apple-system, "Segoe UI", sans-serif; fill: #1a2230 }}
.name {{ font-size: 30px; font-weight: 700 }} .role {{ font-size: 18px; font-weight: 600 }} .small {{ font-size: 15px; fill: #4c5866 }} .rule {{ stroke: #aab3bc }}
.azurite {{ fill: #1d4fbf }} .malachite {{ fill: #178a5b }} .light {{ fill: #8fd0a8 }} .rock {{ fill: #aab3bc }}
@media (prefers-color-scheme: dark) {{ text {{ fill: #eef2f6 }} .small {{ fill: #b3bfcb }} .rule {{ stroke: #56616d }} .azurite {{ fill: #5b8cff }} .malachite {{ fill: #35b57e }} }}
</style>
<text x="0" y="32" class="name">Chikoma Sakala</text>
<text x="0" y="56" class="small">My career as a drill log, newest at the surface. Blue marks the work closest to mining and data.</text>''']
for i, (year, role, place, rock) in enumerate(LAYERS):
    y = TOP + i * ROW
    if i == 0 or LAYERS[i - 1][0] != year:
        out.append(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}" class="rule"/><text x="0" y="{y + 24}" class="role">{year}</text>')
    # Each boundary is slightly uneven, as it is in real rock.
    a, b = (4, -4) if i % 2 else (-4, 4)
    top_l, top_r = (y, y) if i == 0 else (y + a, y + b)
    base_l, base_r = (y + ROW, y + ROW) if i == len(LAYERS) - 1 else (y + ROW - a, y + ROW - b)
    out.append(f'<path class="{rock}" d="M70 {top_l}L134 {top_r}L134 {base_r}L70 {base_l}Z"/>')
    out.append(f'<text x="158" y="{y + 24}" class="role">{escape(role)}</text><text x="158" y="{y + 45}" class="small">{escape(place)}</text>')
out.append("</svg>")
open("career-log.svg", "w", encoding="utf-8").write("\n".join(out) + "\n")
