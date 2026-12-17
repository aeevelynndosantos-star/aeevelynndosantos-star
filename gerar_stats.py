import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USUARIO = os.environ.get("GITHUB_USER", "aeevelynndosantos-star")
NOME = os.environ.get("NOME_EXIBIDO", "Evelyn dos Santos")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SAIDA = Path(os.environ.get("SAIDA", "assets")) / "stats.svg"

FUNDO = "#0d1117"
BORDA = "#2e1a4f"
LILAS = "#C084FC"
TEXTO = "#e9ddff"
SUAVE = "#9a8fc0"
TRILHA = "#1e1535"
CORES_LING = ["#C084FC", "#7c3aed", "#ff69b4", "#a78bfa", "#4c2a85", "#f0abfc"]
FONTE_MONO = "'Cascadia Mono','SF Mono',Consolas,'DejaVu Sans Mono',monospace"

# Contornos da Silkscreen Bold (convertidos em desenho para funcionar dentro do GitHub)
GLIFOS = json.loads(r"""{"upm":1000,"g":{"A":[875,"M125 0V-500H250V-625H625V-500H750V0H500V-250H375V0ZM375 -375H500V-495H375Z"],"B":[875,"M125 0V-625H625V-500H750V-125H625V0ZM375 -375H495V-500H375ZM375 -125H495V-250H375Z"],"C":[875,"M250 0V-125H125V-500H250V-625H625V-500H750V-375H500V-500H375V-125H500V-250H750V-125H625V0Z"],"D":[875,"M125 0V-625H625V-500H750V-125H625V0ZM375 -125H495V-500H375Z"],"E":[750,"M125 0V-625H625V-500H375V-375H625V-250H375V-125H625V0Z"],"F":[750,"M125 0V-625H625V-500H375V-375H625V-250H375V0Z"],"G":[875,"M250 0V-125H125V-500H250V-625H750V-500H375V-125H500V-375H750V-125H625V0Z"],"H":[875,"M125 0V-625H375V-375H500V-625H750V0H500V-250H375V0Z"],"I":[500,"M125 0V-625H375V0Z"],"J":[875,"M250 0V-125H125V-250H375V-125H500V-625H750V-125H625V0Z"],"K":[875,"M125 0V-625H375V-500H500V-625H750V-500H625V-375H500V-250H625V-125H750V0H500V-125H375V0Z"],"L":[750,"M125 0V-625H375V-125H625V0Z"],"M":[1000,"M125 0V-625H375V-500H625V-625H875V0H625V-250H375V0Z"],"N":[1000,"M125 0V-625H375V-500H500V-375H625V-625H875V0H625V-125H500V-250H375V0Z"],"O":[875,"M250 0V-125H125V-500H250V-625H625V-500H750V-125H625V0ZM375 -130H500V-495H375Z"],"P":[875,"M125 0V-625H625V-500H750V-375H625V-250H375V0ZM375 -375H495V-500H375Z"],"Q":[875,"M500 125V0H250V-125H125V-500H250V-625H625V-500H750V-125H625V0H750V125ZM375 -125H500V-500H375Z"],"R":[875,"M125 0V-625H625V-500H750V-375H625V-125H750V0H500V-125H375V0ZM375 -375H500V-500H375Z"],"S":[875,"M125 0V-125H500V-250H250V-375H125V-500H250V-625H750V-500H375V-375H625V-250H750V-125H625V0Z"],"T":[750,"M250 0V-500H125V-625H625V-500H500V0Z"],"U":[875,"M250 0V-125H125V-625H375V-125H500V-625H750V-125H625V0Z"],"V":[1000,"M375 0V-125H250V-375H125V-625H375V-375H625V-625H875V-375H750V-125H625V0Z"],"W":[1000,"M250 0V-125H125V-625H375V-500H625V-625H875V-125H750V0Z"],"X":[1000,"M125 0V-125H250V-250H375V-375H250V-500H125V-625H375V-500H625V-625H875V-500H750V-375H625V-250H750V-125H875V0H625V-125H375V0Z"],"Y":[1000,"M375 0V-375H250V-500H125V-625H375V-500H625V-625H875V-500H750V-375H625V0Z"],"Z":[750,"M125 0V-250H250V-375H375V-500H125V-625H625V-375H500V-250H375V-125H625V0Z"],"Á":[875,"M125 0V-500H250V-625H625V-500H750V0H500V-250H375V0ZM375 -375H500V-495H375ZM250 -750V-875H375V-1000H625V-875H500V-750Z"],"É":[750,"M125 0V-625H625V-500H375V-375H625V-250H375V-125H625V0ZM250 -750V-875H375V-1000H625V-875H500V-750Z"],"Í":[500,"M125 0V-625H375V0ZM125 -750V-875H250V-1000H500V-875H375V-750Z"],"Ó":[875,"M250 0V-125H125V-500H250V-625H625V-500H750V-125H625V0ZM375 -130H500V-495H375ZM250 -750V-875H375V-1000H625V-875H500V-750Z"],"Ú":[875,"M250 0V-125H125V-625H375V-125H500V-625H750V-125H625V0ZM250 -750V-875H375V-1000H625V-875H500V-750Z"],"Â":[875,"M125 -750V-875H250V-1000H625V-875H750V-750H500V-875H375V-750ZM125 0V-500H250V-625H625V-500H750V0H500V-250H375V0ZM375 -375H500V-495H375Z"],"Ê":[750,"M125 0V-625H625V-500H375V-375H625V-250H375V-125H625V0ZM125 -750V-875H250V-1000H500V-875H625V-750Z"],"Ô":[875,"M125 -750V-875H250V-1000H625V-875H750V-750H500V-875H375V-750ZM250 0V-125H125V-500H250V-625H625V-500H750V-125H625V0ZM375 -130H500V-495H375Z"],"Ã":[875,"M125 0V-500H250V-625H625V-500H750V0H500V-250H375V0ZM375 -375H500V-495H375ZM125 -750V-875H250V-1000H750V-875H625V-750Z"],"Õ":[875,"M250 0V-125H125V-500H250V-625H625V-500H750V-125H625V0ZM375 -130H500V-495H375ZM125 -750V-875H250V-1000H750V-875H625V-750Z"],"Ç":[875,"M250 0V-125H125V-500H250V-625H625V-500H750V-375H500V-500H375V-125H500V-250H750V-125H625V0ZM125 250V125H250V0H500V125H375V250Z"],"0":[875,"M250 0V-125H125V-500H250V-625H625V-500H750V-125H625V0ZM375 -130H500V-495H375Z"],"1":[750,"M125 0V-125H250V-500H125V-625H500V-125H625V0Z"],"2":[875,"M125 0V-250H250V-375H500V-500H125V-625H625V-500H750V-375H625V-250H375V-125H750V0Z"],"3":[875,"M125 0V-125H500V-250H250V-375H500V-500H125V-625H625V-500H750V-375H625V-250H750V-125H625V0Z"],"4":[875,"M375 0V-250H125V-625H625V-375H750V-250H625V0Z"],"5":[875,"M125 0V-125H500V-250H125V-625H750V-500H375V-375H625V-250H750V-125H625V0Z"],"6":[875,"M250 0V-125H125V-500H250V-625H625V-500H375V-375H625V-250H750V-125H625V0ZM375 -125H500V-250H375Z"],"7":[875,"M250 0V-250H375V-375H500V-500H125V-625H750V-375H625V-250H500V0Z"],"8":[875,"M250 0V-125H125V-250H250V-375H125V-500H250V-625H625V-500H750V-375H625V-250H750V-125H625V0ZM375 -380H500V-495H375ZM375 -130H500V-245H375Z"],"9":[875,"M250 0V-125H500V-250H250V-375H125V-500H250V-625H625V-500H750V-125H625V0ZM375 -375H500V-500H375Z"],"+":[1000,"M375 0V-250H125V-375H375V-625H625V-375H875V-250H625V0Z"],"-":[750,"M125 -250V-375H625V-250Z"],"/":[750,"M125 0V-250H250V-375H375V-625H625V-375H500V-250H375V0Z"],".":[500,"M125 0V-125H375V0Z"]," ":[500,""]}}""")

CONSULTA = """
query($login: String!, $desde: DateTime!) {
  user(login: $login) {
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    repositoriesContributedTo(first: 1, contributionTypes: [COMMIT, ISSUE, PULL_REQUEST, REPOSITORY]) { totalCount }
    contributionsCollection(from: $desde) { totalCommitContributions restrictedContributionsCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""

EXEMPLO = {
    "estrelas": 4, "commits": 120, "prs": 9, "issues": 1, "contribuiu": 3,
    "repos": 14, "seguidores": 6,
    "linguagens": {"Python": 38000, "JavaScript": 26000, "HTML": 14000, "CSS": 9000, "Java": 7000, "C++": 5000},
}


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "stats-svg", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def buscar_publico():
    """Sem token: usa so dados publicos (limite de 60 pedidos por hora)."""
    ano = datetime.now(timezone.utc).year
    u = _get(f"https://api.github.com/users/{USUARIO}")
    repos = [r for r in _get(f"https://api.github.com/users/{USUARIO}/repos?per_page=100&type=owner") if not r["fork"]]
    ling = {}
    for r in repos[:40]:
        try:
            for nome, tam in _get(r["languages_url"]).items():
                ling[nome] = ling.get(nome, 0) + tam
        except Exception as e:
            print("sem linguagens de", r["name"], e)

    def total(consulta):
        try:
            return _get("https://api.github.com/search/" + consulta)["total_count"]
        except Exception as e:
            print("busca falhou:", e)
            return 0

    return {
        "estrelas": sum(r["stargazers_count"] for r in repos),
        "commits": total(f"commits?q=author:{USUARIO}+author-date:>={ano}-01-01"),
        "prs": total(f"issues?q=author:{USUARIO}+type:pr"),
        "issues": total(f"issues?q=author:{USUARIO}+type:issue"),
        "contribuiu": 0,
        "repos": u["public_repos"],
        "seguidores": u["followers"],
        "linguagens": ling,
    }


def buscar():
    if not TOKEN:
        print("GITHUB_TOKEN nao definido: buscando dados publicos pela API comum.")
        return buscar_publico()
    ano = datetime.now(timezone.utc).year
    corpo = json.dumps({
        "query": CONSULTA,
        "variables": {"login": USUARIO, "desde": f"{ano}-01-01T00:00:00Z"},
    }).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=corpo,
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "stats-svg"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        u = json.load(r)["data"]["user"]
    ling = {}
    estrelas = 0
    for repo in u["repositories"]["nodes"]:
        estrelas += repo["stargazerCount"]
        for e in repo["languages"]["edges"]:
            ling[e["node"]["name"]] = ling.get(e["node"]["name"], 0) + e["size"]
    cc = u["contributionsCollection"]
    return {
        "estrelas": estrelas,
        "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "prs": u["pullRequests"]["totalCount"],
        "issues": u["issues"]["totalCount"],
        "contribuiu": u["repositoriesContributedTo"]["totalCount"],
        "repos": u["repositories"]["totalCount"],
        "seguidores": u["followers"]["totalCount"],
        "linguagens": ling,
    }


# Nota: formula propria e simples, nao e a mesma do github-readme-stats.
NIVEIS = [("C", 0), ("C+", 40), ("B", 100), ("B+", 200), ("A", 400), ("A+", 800), ("S", 1500)]


def nivel(d):
    pts = d["commits"] + d["prs"] * 4 + d["issues"] * 2 + d["estrelas"] * 5 + d["seguidores"] * 2 + d["repos"]
    idx = 0
    for i, (_, minimo) in enumerate(NIVEIS):
        if pts >= minimo:
            idx = i
    if idx == len(NIVEIS) - 1:
        return NIVEIS[idx][0], 1.0
    atual, prox = NIVEIS[idx][1], NIVEIS[idx + 1][1]
    return NIVEIS[idx][0], max(0.04, (pts - atual) / (prox - atual))


def texto_pixel(txt, x, y, tam, cor, espaco=0.0, ancora="start"):
    """Escreve texto com a Silkscreen (como desenho). y = linha de base."""
    esc = tam / GLIFOS["upm"]
    txt = txt.upper()
    larg = 0.0
    for ch in txt:
        larg += GLIFOS["g"].get(ch, GLIFOS["g"][" "])[0] * esc + espaco
    larg -= espaco
    if ancora == "middle":
        x -= larg / 2
    elif ancora == "end":
        x -= larg
    partes = []
    cx = x
    for ch in txt:
        adv, d = GLIFOS["g"].get(ch, GLIFOS["g"][" "])
        if d:
            partes.append(f'<path transform="translate({cx:.2f} {y:.2f}) scale({esc:.5f})" d="{d}"/>')
        cx += adv * esc + espaco
    return f'<g fill="{cor}">{"".join(partes)}</g>'


def esc_xml(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def gerar_svg(d):
    ano = datetime.now(timezone.utc).year
    larg, alt = 900, 250
    pw = 440
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{larg}" height="{alt}" viewBox="0 0 {larg} {alt}">',
        f'<title>Estatisticas do GitHub de {esc_xml(NOME)}</title>',
        f'<rect x="0.5" y="0.5" width="{pw}" height="{alt-1}" rx="10" fill="{FUNDO}" stroke="{BORDA}"/>',
        f'<rect x="{larg-pw-0.5}" y="0.5" width="{pw}" height="{alt-1}" rx="10" fill="{FUNDO}" stroke="{BORDA}"/>',
    ]

    # ---- cartao esquerdo ----
    svg.append(texto_pixel("GitHub stats", 28, 42, 14, LILAS, 3))
    svg.append(f'<text x="28" y="64" font-family="{FONTE_MONO}" font-size="12" fill="{SUAVE}">{esc_xml(NOME)}</text>')
    linhas = [
        ("Estrelas", d["estrelas"]),
        (f"Commits ({ano})", d["commits"]),
        ("Pull requests", d["prs"]),
        ("Issues", d["issues"]),
        ("Repositórios", d["repos"]),
    ]
    y = 98
    for rot, val in linhas:
        svg.append(f'<text x="28" y="{y}" font-family="{FONTE_MONO}" font-size="13" fill="{SUAVE}">{esc_xml(rot)}</text>')
        svg.append(f'<text x="250" y="{y}" text-anchor="end" font-family="{FONTE_MONO}" font-size="13" font-weight="700" fill="{TEXTO}">{val}</text>')
        y += 30

    grau, prog = nivel(d)
    cx, cy, r = 350, 132, 40
    circ = 2 * 3.14159265 * r
    svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TRILHA}" stroke-width="5"/>')
    svg.append(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LILAS}" stroke-width="5" stroke-linecap="round" '
        f'stroke-dasharray="{circ*prog:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>'
    )
    svg.append(texto_pixel(grau, cx, cy + 9, 26, TEXTO, 1, "middle"))

    # ---- cartao direito ----
    x0 = larg - pw + 28
    svg.append(texto_pixel("Linguagens", x0, 42, 14, LILAS, 3))
    ling = sorted(d["linguagens"].items(), key=lambda kv: kv[1], reverse=True)[:6]
    total = sum(v for _, v in ling) or 1
    barra_x, barra_w, barra_y = x0, pw - 56, 66
    svg.append(f'<clipPath id="b"><rect x="{barra_x}" y="{barra_y}" width="{barra_w}" height="10" rx="5"/></clipPath>')
    svg.append(f'<rect x="{barra_x}" y="{barra_y}" width="{barra_w}" height="10" rx="5" fill="{TRILHA}"/>')
    svg.append('<g clip-path="url(#b)">')
    px = barra_x
    for i, (nome, v) in enumerate(ling):
        w = barra_w * v / total
        svg.append(f'<rect x="{px:.2f}" y="{barra_y}" width="{w + 0.5:.2f}" height="10" fill="{CORES_LING[i % len(CORES_LING)]}"/>')
        px += w
    svg.append("</g>")
    for i, (nome, v) in enumerate(ling):
        col, lin = i % 2, i // 2
        lx = x0 + col * 190
        ly = 120 + lin * 34
        cor = CORES_LING[i % len(CORES_LING)]
        svg.append(f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4" fill="{cor}"/>')
        svg.append(f'<text x="{lx + 18}" y="{ly}" font-family="{FONTE_MONO}" font-size="13" fill="{TEXTO}">{esc_xml(nome)}</text>')
        svg.append(f'<text x="{lx + 170}" y="{ly}" text-anchor="end" font-family="{FONTE_MONO}" font-size="12" fill="{SUAVE}">{100*v/total:.1f}%</text>')
    svg.append("</svg>")
    return "\n".join(svg)


def main():
    dados = buscar()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(gerar_svg(dados), encoding="utf-8")
    print("Gerado:", SAIDA)


if __name__ == "__main__":
    main()
