"""KCU Bee: a bee flies over your real GitHub contribution calendar, collects pollen on the active days and takes it home to the hive.

  python bee.py USER                      writes bee-dark.svg, bee-light.svg and bee-static.svg to ./bee
  python bee.py USER -c bee.json -o DIR   with your own settings (see examples/)
  python bee.py --test                    checks everything without the network

Python 3.12+ and nothing else. No token, no tracking, no server: it only reads the public page github.com/users/USER/contributions.
If GitHub fails or the page changes, nothing is written and your last drawing stays."""
import argparse, datetime, json, math, os, re, sys, urllib.request

DEFAULTS = {
    "bee": "honey",          # honey, bumble or night
    "hive": "comb",          # comb or skep
    "speed": 1.0,            # 0.5 = calm, 2 = busy
    "bee_size": 1.0,         # 0.6 to 1.6
    "flowers": 60,           # most stops in one round trip (1 to 120)
    "pollen": True,          # grains that rise when the bee lands
    "initials": "",          # up to 3 letters inside the hive
    "months": "numbers",     # numbers, names or none
    "stats": False,          # a line with the total and the active days
    "dark": {},              # colours, see THEMES
    "light": {},
}
THEMES = {                   # cells: from an empty day to the busiest day
    "dark": {"text": "#C9CED6", "label": "#8B949E", "cells": ["#1b1b22", "#5a3f12", "#9A6516", "#E2B04A", "#FBE6A2"], "border": "#2b2b34", "hive": "#E2B04A", "hive_line": "#9A6516", "hive_inside": "#3a2a0d"},
    "light": {"text": "#3d3218", "label": "#6b6250", "cells": ["#f1ede3", "#f0d48f", "#E2B04A", "#b97d1d", "#7a4e0f"], "border": "#ddd5c3", "hive": "#E2B04A", "hive_line": "#9A6516", "hive_inside": "#fff3d0"},
}
BEES = {                     # body, stripes, head, wings (dark theme, light theme)
    "honey": {"body": "#E2B04A", "stripe": "#14110a", "head": "#FBE6A2", "wing": ("#ffffff", "#b9c6d6"), "fat": 1.0},
    "bumble": {"body": "#F2C230", "stripe": "#17130c", "head": "#2a2319", "wing": ("#e8eef5", "#aebccc"), "fat": 1.28},
    "night": {"body": "#7aa2ff", "stripe": "#10162b", "head": "#dfe8ff", "wing": ("#cfe0ff", "#8fa6cf"), "fat": 0.94},
}
COLOUR = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})")
R, PX, PY = 7.6, 14.2, 15.2          # hexagon radius, distance between columns and rows
X0, Y0, W = 26, 40, 900
COLMEIA = (846, 92)
PAUSA = 0.42


def settings(user=None):
    """Defaults plus the user's file. Anything unknown or out of range stops with a clear message: it all ends up inside an SVG."""
    c = json.loads(json.dumps(DEFAULTS))
    for k, v in (user or {}).items():
        if k not in c: raise ValueError(f"unknown setting: {k}. Known: {', '.join(c)}")
        c[k] = v
    for k, opcoes in (("bee", BEES), ("hive", ("comb", "skep")), ("months", ("numbers", "names", "none"))):
        if c[k] not in opcoes: raise ValueError(f"{k} must be one of: {', '.join(opcoes)}")
    for k, a, b in (("speed", 0.25, 4), ("bee_size", 0.6, 1.6), ("flowers", 1, 120)):
        if isinstance(c[k], bool) or not isinstance(c[k], (int, float)) or not a <= c[k] <= b: raise ValueError(f"{k} must be a number from {a} to {b}")
    for k in ("pollen", "stats"):
        if not isinstance(c[k], bool): raise ValueError(f"{k} must be true or false")
    if not isinstance(c["initials"], str) or not re.fullmatch(r"\w{0,3}", c["initials"]): raise ValueError("initials: up to 3 letters or numbers")
    for t in ("dark", "light"):
        if not isinstance(c[t], dict): raise ValueError(f"{t} must be a group of colours")
        for k, v in c[t].items():
            if k not in THEMES[t]: raise ValueError(f"{t}: unknown colour {k}. Known: {', '.join(THEMES[t])}")
            v = v if isinstance(v, list) else [v]
            if len(v) != (5 if k == "cells" else 1) or not all(isinstance(x, str) and COLOUR.fullmatch(x) for x in v): raise ValueError(f"{t}.{k}: use colours like #E2B04A" + (" (five of them)" if k == "cells" else ""))
        c[t] = {**THEMES[t], **c[t]}
    return c


def ler(pagina):
    """[(day, level 0-4)] in order, and the total of the last year, exactly as GitHub shows them."""
    dias = {}
    for td in re.findall(r"<td[^>]*data-date=[^>]*>", pagina):
        d, n = re.search(r'data-date="(\d{4}-\d\d-\d\d)"', td), re.search(r'data-level="([0-4])"', td)
        if d and n:
            dias[d.group(1)] = int(n.group(1))
    tot = re.search(r"([\d,]+)\s+contributions?\s+in the last year", pagina)
    if len(dias) < 350 or not tot:
        raise ValueError("calendar not recognised")
    return sorted(dias.items()), int(tot.group(1).replace(",", ""))


def celulas(dias):
    """[(x, y, level, day)]: one column per week (starting on Sunday); every other column sits half a step lower, like a honeycomb."""
    d0 = datetime.date.fromisoformat(dias[0][0])
    ini = d0 - datetime.timedelta(days=(d0.weekday() + 1) % 7)
    out = []
    for d, n in dias:
        k = (datetime.date.fromisoformat(d) - ini).days
        c, l = divmod(k, 7)
        out.append((X0 + c * PX, Y0 + l * PY + (PY / 2 if c % 2 else 0), n, d))
    return out


def rota(flores):
    """Leaves the hive, always flies to the nearest flower and returns. Gives the SVG path and the distance travelled at each stop."""
    falta, p, ordem = list(flores), COLMEIA, []
    while falta:
        f = min(falta, key=lambda q: math.dist(q[:2], p))
        falta.remove(f); ordem.append(f); p = f[:2]
    pts = [COLMEIA] + [f[:2] for f in ordem] + [COLMEIA]
    d, acum, tot = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}", [0.0], 0.0
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        L = math.dist(a, b) or 1
        arco = min(34, 5 + L * 0.2) * (1 if i % 2 else -1)
        c = ((a[0] + b[0]) / 2 - (b[1] - a[1]) / L * arco, max(6, min(158, (a[1] + b[1]) / 2 + (b[0] - a[0]) / L * arco)))
        d += f"Q{c[0]:.1f} {c[1]:.1f} {b[0]:.1f} {b[1]:.1f}"
        q = lambda t: tuple((1 - t) ** 2 * a[k] + 2 * t * (1 - t) * c[k] + t * t * b[k] for k in (0, 1))
        tot += sum(math.dist(q(k / 24), q((k + 1) / 24)) for k in range(24))
        acum.append(tot)
    return ordem, d, acum, pts


def hexa(x, y, r):
    return " ".join(f"{x + r * math.cos(math.radians(a)):.1f},{y + r * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))


def svg(dias, total, tema, cfg, mexe=True):
    T, B, cs = cfg[tema], BEES[cfg["bee"]], celulas(dias)
    H, vel, maximo = 192 if cfg["stats"] else 170, 210 * cfg["speed"], int(cfg["flowers"])
    ativas = [c for c in cs if c[2]]
    flores = ativas if len(ativas) <= maximo else [ativas[i * len(ativas) // maximo] for i in range(maximo)]
    ordem, cam, acum, pts = rota(flores)
    tempos, t = [(0.0, 0.0)], 1.0            # (second, distance): a pause at every flower
    tempos.append((t, 0.0))
    chega = []
    for i in range(1, len(acum)):
        t += max(0.35, (acum[i] - acum[i - 1]) / vel)
        tempos.append((t, acum[i]))
        if i < len(acum) - 1:
            chega.append(t)
            t += PAUSA
            tempos.append((t, acum[i]))
    casa = t
    D = t + 3.2
    tempos.append((D, acum[-1]))
    pc = lambda s: f"{s / D * 100:.2f}%"
    css = []
    if mexe and ordem:
        css.append("@keyframes voo{" + "".join(f"{pc(s)}{{offset-distance:{x / acum[-1] * 100:.2f}%;animation-timing-function:ease-in-out}}" for s, x in tempos) + "}")
        vira, lado = [], None                 # the bee faces where it is going
        for i in range(len(pts) - 1):
            l = -1 if pts[i + 1][0] < pts[i][0] else 1
            s = 0 if i == 0 else chega[i - 1] + PAUSA
            if l != lado:
                if lado is not None:
                    vira.append((s - 0.01, lado))
                vira.append((s, l)); lado = l
        css.append("@keyframes vira{" + "".join(f"{pc(max(0, s))}{{transform:scaleX({l})}}" for s, l in vira) + f"100%{{transform:scaleX({lado})}}}}")
        css.append(f".voo{{offset-path:path('{cam}');offset-rotate:0deg;animation:voo {D:.1f}s linear infinite}}.vira{{animation:vira {D:.1f}s step-end infinite}}"
                   ".paira{animation:paira 1.1s ease-in-out infinite alternate}@keyframes paira{from{transform:translateY(-1.8px) rotate(-4deg)}to{transform:translateY(1.8px) rotate(4deg)}}"
                   ".asa{animation:asa .16s linear infinite alternate;transform-box:fill-box;transform-origin:50% 100%}@keyframes asa{from{transform:scaleY(1)}to{transform:scaleY(.45)}}"
                   "@media(prefers-reduced-motion:reduce){*{animation:none!important}.voo{offset-distance:0%}.po{opacity:0}}")
        for i, s in enumerate(chega):         # a visited day fades, and the comb resets once the bee is home
            css.append(f"@keyframes c{i}{{0%,{pc(s)}{{opacity:1}}{pc(s + .5)},{pc(casa + 1)}{{opacity:.22}}{pc(casa + 2.4)},100%{{opacity:1}}}}.c{i}{{animation:c{i} {D:.1f}s linear infinite}}"
                       f"@keyframes p{i}{{0%,{pc(s)}{{opacity:0;transform:translateY(0)}}{pc(s + .15)}{{opacity:1}}{pc(s + .9)},100%{{opacity:0;transform:translateY(-13px)}}}}.p{i}{{animation:p{i} {D:.1f}s linear infinite}}")
        css.append(f"@keyframes mel{{0%,{pc(casa)}{{opacity:.35}}{pc(casa + .6)},{pc(casa + 2)}{{opacity:1}}100%{{opacity:.35}}}}.mel{{animation:mel {D:.1f}s linear infinite}}")
    indice = {o[3]: i for i, o in enumerate(ordem)}
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
         f'<title id="t">A bee collecting pollen on my GitHub contributions</title><desc id="d">{total} contributions in the last year, on {len(ativas)} active days. Each cell is one real day.</desc>',
         f"<style>text{{font-family:'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif}}{''.join(css)}</style>"]
    mes = None
    for x, _, _, d in cs:
        if d[5:7] != mes and int(d[8:]) <= 7:
            mes = d[5:7]
            nome = {"numbers": d[5:7], "names": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(d[5:7]) - 1], "none": ""}[cfg["months"]]
            if nome: o.append(f'<text x="{x - R:.0f}" y="24" font-size="11" fill="{T["label"]}">{nome}</text>')
    for x, y, n, d in cs:
        i = indice.get(d)
        o.append(f'<polygon points="{hexa(x, y, R)}" fill="{T["cells"][0]}" stroke="{T["border"]}" stroke-width=".7"/>')
        if n:
            o.append(f'<polygon{f" class=\"c{i}\"" if i is not None else ""} points="{hexa(x, y, R)}" fill="{T["cells"][n]}"/>')
    if mexe and cfg["pollen"]:
        o += [f'<g class="po p{i}" opacity="0" fill="{T["cells"][3]}"><circle cx="{x - 3:.1f}" cy="{y - 5:.1f}" r="1.5"/><circle cx="{x + 3:.1f}" cy="{y - 7:.1f}" r="1.1"/><circle cx="{x:.1f}" cy="{y - 9:.1f}" r="1.3"/></g>'
              for i, (x, y, _, _) in enumerate(ordem)]
    hx, hy = COLMEIA
    mel = ' class="mel"' if mexe else ""
    if cfg["hive"] == "comb":                 # six cells around the entrance
        for a in range(30, 390, 60):
            o.append(f'<polygon{mel} points="{hexa(hx + 31 * math.cos(math.radians(a)), hy + 31 * math.sin(math.radians(a)), 16.5)}" fill="{T["hive"]}" stroke="{T["hive_line"]}" stroke-width="1.4"/>')
        o.append(f'<polygon points="{hexa(hx, hy, 17)}" fill="{T["hive_inside"]}" stroke="{T["hive"]}" stroke-width="1.8"/>')
    else:                                     # a straw skep: five rolls and a small door
        for k, w in enumerate((18, 31, 40, 45, 47)):
            o.append(f'<rect{mel} x="{hx - w}" y="{hy - 44 + k * 18}" width="{2 * w}" height="19" rx="9.5" fill="{T["hive"]}" stroke="{T["hive_line"]}" stroke-width="1.4"/>')
        o.append(f'<path d="M{hx - 13} {hy + 47}v-13a13 13 0 0 1 26 0v13z" fill="{T["hive_inside"]}" stroke="{T["hive_line"]}" stroke-width="1.4"/>')
    if cfg["initials"]:
        y = hy + 5 if cfg["hive"] == "comb" else hy - 2
        o.append(f'<text x="{hx}" y="{y}" text-anchor="middle" font-size="{14 if len(cfg["initials"]) < 3 else 11}" font-weight="700" fill="{T["text"] if cfg["hive"] == "comb" else T["hive_inside"]}">{cfg["initials"]}</text>')
    if cfg["stats"]:
        o.append(f'<text x="{X0 - R:.0f}" y="{H - 12}" font-size="12" fill="{T["text"]}"><tspan font-weight="600">{total} contributions</tspan> in the last year, on {len(ativas)} active days</text>')
    risca, asa, g = B["stripe"], B["wing"][tema == "light"], B["fat"]
    antena = B["body"] if tema == "dark" else risca
    ab = (f'<g transform="scale({1.35 * cfg["bee_size"]:.3f})"><g class="paira"><g class="vira"><g class="asa"><ellipse cx="-2" cy="{-9 * g:.1f}" rx="4" ry="6.5" fill="{asa}" opacity=".55" transform="rotate(-22 -2 -9)"/><ellipse cx="3" cy="{-9 * g:.1f}" rx="3.6" ry="6" fill="{asa}" opacity=".75" transform="rotate(14 3 -9)"/></g>'
          f'<path d="M-10 0l-4 1.2 4 1.4z" fill="{risca}"/><g transform="scale(1 {g})"><ellipse rx="10" ry="6.4" fill="{B["body"]}" stroke="{risca}" stroke-width="1"/><path d="M-5.6 -5.2q-2 5.2 0 10.4M-1 -6.3q-2 6.3 0 12.6M3.6 -5.9q-2 5.9 0 11.8" stroke="{risca}" stroke-width="2.1" fill="none"/></g>'
          f'<circle cx="9.6" cy="-.4" r="4.3" fill="{B["head"]}" stroke="{risca}" stroke-width="1"/><circle cx="11" cy="-1.2" r="1.1" fill="{risca if cfg["bee"] != "bumble" else "#fff"}"/><path d="M10 -4.4q.6 -4 3.6 -4.6M12 -3.8q1.6 -2.8 4 -2.4" stroke="{antena}" stroke-width="1" fill="none" stroke-linecap="round"/></g></g></g>')
    o.append(f'<g class="voo">{ab}</g>' if mexe and ordem else f'<g transform="translate({hx - 68} {hy - 44})">{ab}</g>')
    return "".join(o) + "</svg>"


def desenhar(dias, total, cfg):
    return {"dark": svg(dias, total, "dark", cfg), "light": svg(dias, total, "light", cfg), "static": svg(dias, total, "dark", cfg, mexe=False)}


def main():
    a = argparse.ArgumentParser(description="A bee that collects pollen on your GitHub contributions.")
    a.add_argument("user", nargs="?"); a.add_argument("-c", "--config"); a.add_argument("-o", "--out", default="bee"); a.add_argument("--test", action="store_true")
    a = a.parse_args()
    if a.test: return teste()
    if not a.user or not re.fullmatch(r"[A-Za-z0-9-]{1,39}", a.user): raise SystemExit("usage: python bee.py YOUR-GITHUB-USER")
    try:
        cfg = settings(json.load(open(a.config, encoding="utf-8")) if a.config else None)
    except (OSError, ValueError) as e:
        raise SystemExit(f"bee: {a.config}: {e}")
    try:
        ped = urllib.request.Request(f"https://github.com/users/{a.user}/contributions", headers={"User-Agent": "kcu-bee"})
        with urllib.request.urlopen(ped, timeout=30) as r:
            dias, total = ler(r.read().decode("utf-8", "replace"))
    except (OSError, ValueError) as e:
        raise SystemExit(f"bee: could not read the calendar of {a.user} ({e}). The last drawing was kept.")
    feitos = desenhar(dias, total, cfg)       # all three first, so a failure never leaves half an update
    os.makedirs(a.out, exist_ok=True)
    for nome, s in feitos.items():
        with open(os.path.join(a.out, f"bee-{nome}.svg"), "w", encoding="utf-8", newline="\n") as f: f.write(s)
    print(f"{total} contributions on {sum(n > 0 for _, n in dias)} active days -> {a.out}")


def teste():
    import glob, xml.dom.minidom
    d0 = datetime.date(2025, 12, 21)
    dias = [((d0 + datetime.timedelta(days=i)).isoformat(), 4 if i % 40 == 0 else 0) for i in range(365)]
    pag = "3 contributions in the last year" + "".join(f'<td data-level="{n}" data-date="{d}"></td>' for d, n in dias)
    assert ler(pag) == (dias, 3)
    cfgs = [settings()] + [settings({"bee": b, "hive": h, "stats": b == "night", "initials": "KCU", "months": m, "pollen": h == "comb"}) for b, m in zip(BEES, ("numbers", "names", "none")) for h in ("comb", "skep")]
    cfgs += [settings(json.load(open(f, encoding="utf-8"))) for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "examples", "*.json"))]
    for c in cfgs:
        for ds in (dias, [(d, 0) for d, _ in dias], [(d, 1) for d, _ in dias]):
            for s in desenhar(ds, 3, c).values():
                xml.dom.minidom.parseString(s)
                assert "<script" not in s and "http" not in s.replace("http://www.w3.org/2000/svg", "") and len(s) < 250_000
    for mau in ({"bee": "wasp"}, {"speed": 99}, {"speed": True}, {"initials": "<b>"}, {"dark": {"cells": ["red"] * 5}}, {"dark": {"hive": '#fff"/><script>'}}, {"colour": 1}, {"stats": "yes"}):
        try: settings(mau)
        except ValueError: continue
        raise AssertionError(f"accepted {mau}")
    try: ler("<html>login</html>"); raise AssertionError
    except ValueError: pass
    for ini, n in ((datetime.date(2027, 12, 26), 371), (datetime.date(2028, 2, 27), 366), (datetime.date(2026, 12, 27), 365)):   # leap year and new year
        cs = celulas([((ini + datetime.timedelta(days=i)).isoformat(), 1) for i in range(n)])
        assert len({c[:2] for c in cs}) == n and max(c[0] for c in cs) < COLMEIA[0] - 55, "days overlap or touch the hive"
    print("ok")


if __name__ == "__main__": main()
