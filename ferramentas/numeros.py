"""Consulta o GitHub e desenha assets/atividade.svg e assets/linguagens.svg. Sem dependências."""
import json
import os
import sys
import urllib.request
from html import escape
from pathlib import Path

USUARIO = "DaniloFaarias"
PASTA = Path(__file__).resolve().parent.parent / "assets"
CONSULTA = """query($login:String!){user(login:$login){
  contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}
  repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){totalCount nodes{
    name languages(first:20,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""
FONTE = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
CORES = ["#FFB000", "#4FD1D9", "#E8E4DA", "#A9793A", "#6F7680"]


class FalhaNaConsulta(Exception):
    pass


def consultar(token):
    pedido = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": CONSULTA, "variables": {"login": USUARIO}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": "perfil-readme"})
    try:
        with urllib.request.urlopen(pedido, timeout=30) as r:
            return json.load(r)
    except (OSError, ValueError) as e:
        raise FalhaNaConsulta(str(e)) from e


def resumir(resposta):
    usuario = (resposta.get("data") or {}).get("user")
    if resposta.get("errors") or not usuario:
        raise FalhaNaConsulta(f"resposta sem dados: {resposta.get('errors') or resposta.get('message')}")
    calendario = usuario["contributionsCollection"]["contributionCalendar"]
    soma = {}
    for repo in usuario["repositories"]["nodes"]:
        if repo["name"].lower() == USUARIO.lower():
            continue
        for item in repo["languages"]["edges"]:
            nome = item["node"]["name"]
            soma[nome] = soma.get(nome, 0) + item["size"]
    ordem = sorted(soma.items(), key=lambda x: -x[1])
    if len(ordem) > 5:
        ordem = ordem[:4] + [("Outras", sum(v for _, v in ordem[4:]))]
    total = sum(v for _, v in ordem) or 1
    return {"contribuicoes": calendario["totalContributions"],
            "repositorios": usuario["repositories"]["totalCount"],
            "semanas": [sum(d["contributionCount"] for d in s["contributionDays"]) for s in calendario["weeks"]],
            "linguagens": [(n, v / total) for n, v in ordem]}


def moldura(titulo, descricao, corpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416 200" role="img" font-family="{FONTE}">'
            f'<title>{escape(descricao)}</title><rect x="1" y="1" width="414" height="198" rx="10" fill="#15171A" stroke="#33373D" stroke-width="2"/>'
            f'<text x="22" y="34" font-size="14" font-weight="700" letter-spacing="1" fill="#FFB000">{escape(titulo)}</text>{corpo}</svg>\n')


def svg_atividade(d):
    maior = max(d["semanas"], default=0) or 1
    passo = 372 / max(len(d["semanas"]), 1)
    barras = ""
    for i, n in enumerate(d["semanas"]):
        altura = max(2, 50 * n / maior)
        barras += (f'<rect x="{22 + i * passo:.1f}" y="{162 - altura:.1f}" width="{passo * .66:.1f}" height="{altura:.1f}" '
                   f'fill="{"#FFB000" if n else "#4A4F57"}"/>')
    corpo = (f'<text x="22" y="80" font-size="36" font-weight="700" fill="#F4F1EA">{d["contribuicoes"]}</text>'
             f'<text x="246" y="80" font-size="36" font-weight="700" fill="#F4F1EA">{d["repositorios"]}</text>'
             f'<text x="22" y="98" font-size="13" fill="#B4B8BE">contribuições</text>'
             f'<text x="246" y="98" font-size="13" fill="#B4B8BE">repositórios próprios</text>{barras}'
             '<text x="22" y="184" font-size="13" fill="#B4B8BE">por semana, últimos 12 meses</text>')
    return moldura("ATIVIDADE", f'{d["contribuicoes"]} contribuições em 12 meses e {d["repositorios"]} repositórios próprios', corpo)


def svg_linguagens(d):
    if not d["linguagens"]:
        return moldura("LINGUAGENS", "Sem linguagens ainda", '<text x="22" y="100" font-size="15" fill="#B4B8BE">sem código público ainda</text>')
    x, barra, lista = 22.0, "", ""
    for i, (nome, parte) in enumerate(d["linguagens"]):
        largura = 372 * parte
        barra += f'<rect x="{x:.1f}" y="54" width="{max(largura - 2, 1):.1f}" height="18" fill="{CORES[i]}"/>'
        x += largura
        y = 98 + i * 21
        pct = "<1%" if parte < .01 else f"{parte * 100:.0f}%"
        lista += (f'<rect x="22" y="{y - 11}" width="12" height="12" fill="{CORES[i]}"/>'
                  f'<text x="44" y="{y}" font-size="15" fill="#F4F1EA">{escape(nome)}</text>'
                  f'<text x="394" y="{y}" font-size="15" text-anchor="end" fill="#B4B8BE">{escape(pct)}</text>')
    descricao = "Linguagens do código público: " + ", ".join(f"{n} {p * 100:.0f}%" for n, p in d["linguagens"])
    return moldura("LINGUAGENS DO CÓDIGO PÚBLICO", descricao, barra + lista)


def gravar(d, pasta):
    imagens = {"atividade.svg": svg_atividade(d), "linguagens.svg": svg_linguagens(d)}
    for nome, svg in imagens.items():
        (pasta / nome).write_text(svg, encoding="utf-8", newline="\n")


def principal(pasta=PASTA):
    try:
        gravar(resumir(consultar(os.environ.get("GITHUB_TOKEN", ""))), pasta)
    except FalhaNaConsulta as e:
        print(f"Consulta falhou, imagens anteriores mantidas: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(principal())
