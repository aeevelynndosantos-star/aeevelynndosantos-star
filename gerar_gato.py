import base64
import json
import os
import random
import urllib.request
from pathlib import Path

USUARIO = os.environ.get("GITHUB_USER", "aeevelynndosantos-star")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SAIDA = Path(os.environ.get("SAIDA", "dist")) / "github-contribution-cat-dark.svg"

CELULA = 15
QUADRADO = 12
MARGEM_X = 20
TOPO = 46
MAX_NOVELOS = 110
NIVEIS = 5
TEMPO_BASE = 0.15
FATOR_NIVEL = 0.78
PAUSA_FINAL = 3.0

FUNDO = "#0d1117"
CORES_NIVEL = ["#161b22", "#2e1a4f", "#4c2a85", "#7c3aed", "#c084fc"]
TEXTO = "#c9b6ff"

# Gatinho correndo (visto de lado, 2 quadros de animacao)
GATO_QUADRO_0 = [
    "..............................",
    "..............................",
    ".OO..................OO....OO.",
    "OWWO................OPPO..OPPO",
    "OWWO................OPWOOOOWPO",
    ".OWWO...............OWWWWWWWWO",
    "..OWWO..OOOOOOOOOOOOOWEWWWWEWO",
    "...OWWOOWWWWWWWWWWWWOWEWWWWEWO",
    "....OOOWWSWWWWWWWWWWOWWWWNWWWO",
    "......OWWWWWWWWWWWWWOWPWWWWPWO",
    "......OSSWWWWWWWWWWWWOWWWWWWO.",
    "......OOWWOWWWWWWWOWWOOOOOOO..",
    "...OOWWWOOOZZOOZZOOOOWWWOO....",
    ".OWWWOO...OZZOOZZO....OOWWWO..",
    ".OOOO.....OOOOOOOO......OOOO..",
    "..............................",
]

GATO_QUADRO_1 = [
    "..............................",
    "OO...................OO....OO.",
    "OWWO................OPPO..OPPO",
    ".OWWO...............OPWOOOOWPO",
    "..OWWO..............OWWWWWWWWO",
    "...OWWO.OOOOOOOOOOOOOWEWWWWEWO",
    "....OWWOWWWWWWWWWWWWOWEWWWWEWO",
    ".....OOWWSWWWWWWWWWWOWWWWNWWWO",
    "......OWWWWWWWWWWWWWOWPWWWWPWO",
    "......OSSWWWWWWWWWWWWOWWWWWWO.",
    ".......OSSWWWWWWWWWWO.OOOOOO..",
    ".......OWWOOZZOOWWOOZZO.......",
    ".......OWWOOZZOOWWOOZZO.......",
    ".......OOOOOOOOOOOOOOOO.......",
    "..............................",
    "..............................",
]

GATO_CORES = {
    "O": "#6b4330",
    "W": "#f6eee4",
    "S": "#e0cdb8",
    "Z": "#cdb79d",
    "P": "#f9a8c9",
    "E": "#2b2320",
    "N": "#e5668f",
}

# Novelo de la rosa (pixel art)
NOVELO = [
    "...OOOOOO.....",
    "..OHHLLPPO....",
    ".OHLLPDPPPO...",
    "OHLPPDPPDPPO..",
    "OLPPDPPPPDPO..",
    "OLPDPPPDPPPO..",
    "OPDPPPDPPPDO..",
    "OPPPPDPPPDPOOO",
    ".OPPDPPPDPPODO",
    ".ODPPPPPDPOPPO",
    "..OODPPPPOOOO.",
    "....OOOOOO....",
]
NOVELO_CORES = {
    "O": "#4a0a35",
    "P": "#ff4fb0",
    "L": "#ff9ad5",
    "H": "#ffd6ee",
    "D": "#c21e84",
}

PATA = [
    "..X.X..",
    "X.....X",
    "..XXX..",
    ".XXXXX.",
    ".XX.XX.",
]
PATA_COR = "#f9a8d4"


def buscar_contribuicoes():
    consulta = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            weeks { contributionDays { contributionCount weekday } }
          }
        }
      }
    }"""
    corpo = json.dumps({"query": consulta, "variables": {"login": USUARIO}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=corpo,
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "gerar-gato",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resposta:
        dados = json.load(resposta)

    semanas = dados["data"]["user"]["contributionsCollection"][
        "contributionCalendar"]["weeks"]

    grade = []
    for semana in semanas:
        coluna = [0] * 7
        for dia in semana["contributionDays"]:
            coluna[dia["weekday"]] = dia["contributionCount"]
        grade.append(coluna)
    return grade


def dados_exemplo():
    aleatorio = random.Random(7)
    grade = []
    for _ in range(53):
        grade.append([
            aleatorio.choice([0, 0, 0, 1, 2, 4, 7]) for _ in range(7)
        ])
    return grade


def nivel_de(contagem, maximo):
    if contagem <= 0:
        return 0
    if maximo <= 0:
        return 1
    razao = contagem / maximo
    if razao > 0.75:
        return 4
    if razao > 0.5:
        return 3
    if razao > 0.25:
        return 2
    return 1


def sprite(matriz, cores, escala, cor_unica=None):
    retangulos = []
    for y, linha in enumerate(matriz):
        for x, letra in enumerate(linha):
            if letra == ".":
                continue
            cor = cor_unica or cores[letra]
            retangulos.append(
                f'<rect x="{round(x * escala, 2)}" y="{round(y * escala, 2)}" '
                f'width="{round(escala, 2)}" height="{round(escala, 2)}" fill="{cor}"/>'
            )
    return "".join(retangulos)


def pct(tempo, total):
    return round(tempo / total * 100, 3)


def janela(inicio, final, total):
    pi, pf = pct(inicio, total), pct(final, total)
    partes = []
    if pi > 0:
        partes.append(f"0%,{pi}%{{opacity:0}}")
        partes.append(f"{round(pi + 0.001, 3)}%,{pf}%{{opacity:1}}")
    else:
        partes.append(f"0%,{pf}%{{opacity:1}}")
    if pf < 100:
        partes.append(f"{round(pf + 0.001, 3)}%,100%{{opacity:0}}")
    return "".join(partes)


def montar_caminho(novelos):
    por_linha = {}
    for c, r in novelos:
        por_linha.setdefault(r, []).append(c)

    ordem = []
    for i, r in enumerate(sorted(por_linha)):
        colunas = sorted(por_linha[r], reverse=(i % 2 == 1))
        ordem.extend((c, r) for c in colunas)

    posicao = (0, 0)
    passos = [posicao]
    indices_captura = {}

    for alvo in ordem:
        c, r = posicao
        tc, tr = alvo
        while r != tr:
            r += 1 if tr > r else -1
            passos.append((c, r))
        while c != tc:
            c += 1 if tc > c else -1
            passos.append((c, r))
        posicao = (c, r)
        indices_captura[len(passos) - 1] = alvo

    return passos, indices_captura, ordem


def gerar(grade):
    colunas = len(grade)
    maximo = max((max(col) for col in grade), default=0)

    celulas = []
    novelos = []
    for c, coluna in enumerate(grade):
        for r, contagem in enumerate(coluna):
            nivel = nivel_de(contagem, maximo)
            celulas.append((c, r, nivel))
            if nivel > 0:
                novelos.append((c, r))

    if not novelos:
        novelos = [(colunas // 2, 3)]


    if len(novelos) > MAX_NOVELOS:
        passo = len(novelos) / MAX_NOVELOS
        novelos = [novelos[int(i * passo)] for i in range(MAX_NOVELOS)]

    passos, capturas, ordem = montar_caminho(novelos)
    total_novelos = len(ordem)


    tempos = [0.0]
    capturados = 0
    niveis_no_passo = [1]
    instante_captura = {}
    nivel_atual = 1
    for i in range(1, len(passos)):
        duracao = TEMPO_BASE * (FATOR_NIVEL ** (nivel_atual - 1))
        tempos.append(tempos[-1] + duracao)
        niveis_no_passo.append(nivel_atual)
        if i in capturas:
            capturados += 1
            instante_captura[capturas[i]] = tempos[-1]
            nivel_atual = min(NIVEIS, 1 + capturados * NIVEIS // (total_novelos + 1))

    fim_caminho = tempos[-1]
    total = fim_caminho + PAUSA_FINAL

    largura = MARGEM_X * 2 + colunas * CELULA
    altura = TOPO + 7 * CELULA + 22

    def centro(c, r):
        return (
            MARGEM_X + c * CELULA + QUADRADO / 2,
            TOPO + r * CELULA + QUADRADO / 2,
        )

    css = [
        "text{font-family:'JetBrains Mono','Courier New',monospace;"
        f"font-size:13px;fill:{TEXTO};font-weight:700}}",
    ]
    corpo = []


    corpo.append(
        f'<rect width="{largura}" height="{altura}" rx="8" fill="{FUNDO}"/>'
    )


    for c, r, nivel in celulas:
        x = MARGEM_X + c * CELULA
        y = TOPO + r * CELULA
        corpo.append(
            f'<rect x="{x}" y="{y}" width="{QUADRADO}" height="{QUADRADO}" '
            f'rx="2" fill="{CORES_NIVEL[nivel]}"/>'
        )


    novelo_svg = '<use xlink:href="#nv"/>'
    for i, alvo in enumerate(ordem):
        cx, cy = centro(*alvo)
        t = instante_captura.get(alvo, fim_caminho)
        nome = f"n{i}"
        css.append(f"@keyframes {nome}{{{janela(0, t, total)}}}")
        corpo.append(
            f'<g transform="translate({cx - 6.3:.1f},{cy - 5.4:.1f})">'
            f'<g style="animation:{nome} {total:.2f}s linear infinite">'
            f"{novelo_svg}</g></g>"
        )


    pata_svg = '<use xlink:href="#pt"/>'
    duracao_pata = 1.6
    for i in range(1, len(passos) - 1, 2):
        cx, cy = centro(*passos[i])
        t = tempos[i]
        nome = f"p{i}"
        css.append(
            f"@keyframes {nome}{{0%,{pct(t, total)}%{{opacity:0}}"
            f"{pct(t + 0.05, total)}%{{opacity:.75}}"
            f"{pct(min(t + duracao_pata, total), total)}%,100%{{opacity:0}}}}"
        )
        corpo.append(
            f'<g transform="translate({cx - 4.5:.1f},{cy - 3.2:.1f})">'
            f'<g style="opacity:0;animation:{nome} {total:.2f}s linear infinite">'
            f"{pata_svg}</g></g>"
        )


    # direcao em cada passo: 1 = direita, -1 = esquerda (vertical mantem a direcao)
    direcao = [1]
    for i in range(1, len(passos)):
        dx = passos[i][0] - passos[i - 1][0]
        direcao.append((1 if dx > 0 else -1) if dx != 0 else direcao[-1])

    ESC = 1.2
    LARG = len(GATO_QUADRO_0[0]) * ESC
    CABECA_X = 25 * ESC

    def posicao_gato(i):
        cx, cy = centro(*passos[i])
        if direcao[i] == 1:
            return cx - CABECA_X, cy - 8 * ESC, 1
        return cx + CABECA_X, cy - 8 * ESC, -1

    quadros = []
    for i in range(len(passos)):
        x, y, lado = posicao_gato(i)
        quadros.append(
            f"{pct(tempos[i], total)}%"
            f"{{transform:translate({x:.1f}px,{y:.1f}px) scale({lado},1)}}"
        )
    x, y, lado = posicao_gato(len(passos) - 1)
    quadros.append(f"100%{{transform:translate({x:.1f}px,{y:.1f}px) scale({lado},1)}}")
    css.append("@keyframes gato{" + "".join(quadros) + "}")
    css.append("@keyframes q0{0%,49%{opacity:1}50%,100%{opacity:0}}")
    css.append("@keyframes q1{0%,49%{opacity:0}50%,100%{opacity:1}}")
    corpo.append(
        f'<g style="animation:gato {total:.2f}s linear infinite">'
        f'<g style="animation:q0 .32s linear infinite"><use xlink:href="#g0"/></g>'
        f'<g style="opacity:0;animation:q1 .32s linear infinite"><use xlink:href="#g1"/></g>'
        "</g>"
    )

    instantes = sorted(instante_captura.values())
    for j in range(len(instantes) + 1):
        inicio = 0 if j == 0 else instantes[j - 1]
        final = instantes[j] if j < len(instantes) else total
        nome = f"s{j}"
        css.append(f"@keyframes {nome}{{{janela(inicio, final, total)}}}")
        corpo.append(
            f'<text x="{MARGEM_X}" y="28" style="opacity:{1 if j == 0 else 0};'
            f'animation:{nome} {total:.2f}s linear infinite">'
            f"PONTOS: {j * 10}</text>"
        )


    marcos = [0.0]
    for n in range(2, NIVEIS + 1):
        for i in range(1, len(passos)):
            if niveis_no_passo[i] >= n:
                marcos.append(tempos[i])
                break
        else:
            marcos.append(fim_caminho)
    for n in range(1, NIVEIS + 1):
        inicio = marcos[n - 1]
        final = marcos[n] if n < len(marcos) else total
        nome = f"l{n}"
        css.append(f"@keyframes {nome}{{{janela(inicio, final, total)}}}")
        corpo.append(
            f'<text x="{largura - MARGEM_X}" y="28" text-anchor="end" '
            f'style="opacity:{1 if n == 1 else 0};'
            f'animation:{nome} {total:.2f}s linear infinite">'
            f"NIVEL {n}</text>"
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{largura}" height="{altura}" '
        f'viewBox="0 0 {largura} {altura}" shape-rendering="crispEdges">'
        "<title>Gatinho perseguindo novelos de la nos commits</title>"
        "<defs>"
        f'<g id="nv">{sprite(NOVELO, NOVELO_CORES, 0.9)}</g>'
        f'<g id="g0">{sprite(GATO_QUADRO_0, GATO_CORES, 1.2)}</g>'
        f'<g id="g1">{sprite(GATO_QUADRO_1, GATO_CORES, 1.2)}</g>'
        f'<g id="pt">{sprite(PATA, None, 1.3, PATA_COR)}</g>'
        "</defs>"
        f"<style>{''.join(css)}</style>"
        + "".join(corpo)
        + "</svg>"
    )
    return svg


# Moldura pixel art em volta do grafico (feita por montar_moldura.py; aqui so usamos o PNG pronto)
MOLDURA_PNG = Path(__file__).parent / "assets" / "moldura-atividade.png"
MOLDURA = (910, 248)          # largura, altura do PNG
FURO = (29, 39, 852, 188)     # x, y, largura, altura do espaco vazio dentro da moldura


def emoldurar(svg):
    """Embrulha o SVG do gatinho na moldura. Se o PNG nao existir, devolve o SVG sem moldura."""
    if not MOLDURA_PNG.exists():
        return svg
    import re
    m = re.search(r'<svg[^>]*\swidth="(\d+)"[^>]*\sheight="(\d+)"', svg)
    w, h = int(m.group(1)), int(m.group(2))
    fx, fy, fw, fh = FURO
    x, y = fx + (fw - w) / 2, fy + (fh - h) / 2
    interno = svg.replace("<svg ", f'<svg x="{x:g}" y="{y:g}" ', 1)
    png = base64.b64encode(MOLDURA_PNG.read_bytes()).decode()
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{MOLDURA[0]}" height="{MOLDURA[1]}" viewBox="0 0 {MOLDURA[0]} {MOLDURA[1]}">'
        f'<title>Atividade no GitHub, com o gatinho perseguindo novelos</title>'
        f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="{FUNDO}"/>'
        f"{interno}"
        f'<image href="data:image/png;base64,{png}" x="0" y="0" width="{MOLDURA[0]}" height="{MOLDURA[1]}"/>'
        "</svg>"
    )


def main():
    if TOKEN:
        grade = buscar_contribuicoes()
    else:
        print("GITHUB_TOKEN nao definido: usando dados de exemplo.")
        grade = dados_exemplo()

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(emoldurar(gerar(grade)), encoding="utf-8")
    print(f"Gerado: {SAIDA}")


if __name__ == "__main__":
    main()
