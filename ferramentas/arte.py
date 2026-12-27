"""Desenha a arte fixa do perfil em assets/. Rode de novo depois de mudar textos ou cores."""
from html import escape
from pathlib import Path

from icones import MARCAS, PROPRIOS

PASTA = Path(__file__).resolve().parent.parent / "assets"
FONTE = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
GRAFITE, AMBAR, CIANO, CLARO, APAGADO = "#15171A", "#FFB000", "#4FD1D9", "#F4F1EA", "#B4B8BE"
SECOES, SECAO_CYBER = 9, 7
# nome: (símbolo, cor do símbolo)
SIMBOLOS = {
    "Claude Code": ("claude", "#E08B6D"), "Codex": ("agente", CLARO), "Ollama": ("ollama", CLARO),
    "Whisper": ("voz", AMBAR), "Obsidian": ("obsidian", "#A78BFA"),
    "Python": ("python", "#6CB2EB"), "SQL": ("banco", AMBAR), "JavaScript": ("javascript", "#F7DF1E"), "HTML": ("html5", "#FF7043"),
    "Linux": ("linux", "#FCC624"), "Git + GitHub": ("git", "#F4694C"), "Excel + VBA": ("microsoftexcel", "#4CC38A"),
    "ZPL": ("etiqueta", AMBAR), "Linx ERP": ("engrenagem", AMBAR), "WMS Alcis": ("predio", AMBAR),
    "Redes": ("rede", CIANO),
    "Wireshark": ("wireshark", CIANO), "Burp Suite": ("burpsuite", CIANO), "OWASP ZAP": ("zap", CIANO),
    "Nmap": ("radar", CIANO), "ffuf": ("funil", CIANO), "SQLMap": ("agulha", CIANO), "Nuclei": ("atomo", CIANO), "Wazuh": ("olho", CIANO),
}
NIVEIS = {"Básico": 1, "Intermediário": 2, "Avançado": 3}
LINGUAGENS = [("Python", "Intermediário"), ("SQL", "Intermediário"), ("JavaScript", "Básico"), ("HTML", "Básico")]
FERRAMENTAS = [
    ("Inteligência artificial", AMBAR, ["Claude Code", "Codex", "Ollama", "Whisper", "Obsidian"]),
    ("No trabalho", AMBAR, ["Excel + VBA", "Linx ERP", "WMS Alcis"]),
    ("Nos projetos e no dia a dia", AMBAR, ["ZPL", "Linux", "Git + GitHub"]),
    ("Estudando", CIANO, ["Redes"]),
]
TRILHA = ["Wireshark", "Nmap", "Burp Suite", "OWASP ZAP", "ffuf", "SQLMap", "Nuclei", "Wazuh"]


def simbolo(nome, x, y, tamanho, cor):
    if nome in MARCAS:
        estilo, desenho = f'fill="{cor}"', MARCAS[nome]
    else:
        estilo, desenho = f'fill="none" stroke="{cor}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"', PROPRIOS[nome]
    return f'<path transform="translate({x} {y}) scale({tamanho / 24:.3f})" d="{desenho}" {estilo}/>'


def svg(largura, altura, titulo, corpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" viewBox="0 0 {largura} {altura}" '
            f'role="img" font-family="{FONTE}"><title>{escape(titulo)}</title>{corpo}</svg>\n')


def banner():
    nos = {"LOGÍSTICA": (450, 74, AMBAR, "caixa"), "PYTHON": (600, 56, AMBAR, "python"), "SQL": (492, 176, AMBAR, "banco"),
           "IA": (752, 74, AMBAR, "ia"), "LINUX": (646, 146, AMBAR, "linux"), "REDES": (570, 240, CIANO, "rede"),
           "PENTEST": (752, 220, CIANO, "alvo")}
    ligacoes = [("LOGÍSTICA", "PYTHON"), ("LOGÍSTICA", "SQL"), ("PYTHON", "SQL"), ("PYTHON", "IA"), ("IA", "LINUX"), ("PYTHON", "LINUX"),
                ("SQL", "LINUX"), ("LINUX", "REDES"), ("LINUX", "PENTEST"), ("REDES", "PENTEST")]
    linhas = "".join(
        f'<path d="M{nos[a][0]} {nos[a][1]}L{nos[b][0]} {nos[b][1]}" stroke="{nos[b][2]}" stroke-width="1.5" opacity=".45"'
        + (' class="f" stroke-dasharray="5 6"' if nos[b][2] == CIANO else "") + "/>" for a, b in ligacoes)
    pontos = "".join(
        f'<circle cx="{x}" cy="{y}" r="22" fill="{GRAFITE}" stroke="{cor}" stroke-width="2"/>{simbolo(icone, x - 12, y - 12, 24, cor)}'
        f'<text x="{x}" y="{y + 40}" font-size="14" font-weight="700" text-anchor="middle" fill="{CLARO}" stroke="{GRAFITE}" stroke-width="5" paint-order="stroke">{nome}</text>'
        for nome, (x, y, cor, icone) in nos.items())
    return svg(846, 300, "Danilo Farias: sistemas, automação e IA, a caminho do pentest", f'''
<style>.c{{animation:p 1.2s steps(1) infinite}}.f{{animation:f 1.6s linear infinite}}@keyframes p{{50%{{opacity:0}}}}@keyframes f{{to{{stroke-dashoffset:-22}}}}@media(prefers-reduced-motion:reduce){{.c,.f{{animation:none}}}}</style>
<rect x="1" y="1" width="844" height="298" rx="14" fill="{GRAFITE}" stroke="#33373D" stroke-width="2"/>
<text x="40" y="62" font-size="19" fill="{CIANO}">$ whoami</text>
<text x="38" y="132" font-size="58" font-weight="700" fill="{CLARO}" textLength="270" lengthAdjust="spacingAndGlyphs">DANILO</text>
<text x="38" y="192" font-size="58" font-weight="700" fill="{CLARO}" textLength="270" lengthAdjust="spacingAndGlyphs">FARIAS</text>
<text x="40" y="232" font-size="19" fill="{AMBAR}" textLength="262">sistemas, automação e IA</text>
<text x="40" y="260" font-size="19" fill="{CIANO}" textLength="200">a caminho: pentest</text><rect class="c" x="248" y="244" width="11" height="20" fill="{CIANO}"/>
{linhas}{pontos}''')


def selo(n):
    cor = CIANO if n == SECAO_CYBER else AMBAR
    return svg(34, 30, f"{n:02}", f'<rect x="1" y="1" width="32" height="28" rx="5" fill="{GRAFITE}" stroke="{cor}" stroke-width="2"/>'
               f'<text x="17" y="21" font-size="16" font-weight="700" text-anchor="middle" fill="{cor}">{n:02}</text>')


def etiqueta(nome, cor, a_aprender=False):
    texto, (icone, cor_icone) = len(nome) * 9, SIMBOLOS[nome]
    traco = ' stroke-dasharray="4 3"' if a_aprender else ""
    return svg(texto + 56, 38, nome, f'<rect x="1" y="1" width="{texto + 54}" height="36" rx="6" fill="{GRAFITE}" stroke="{cor}" stroke-width="1.5"{traco}/>'
               f'{simbolo(icone, 12, 9, 20, cor_icone)}'
               f'<text x="42" y="24" font-size="15" fill="{CLARO}" textLength="{texto}" lengthAdjust="spacingAndGlyphs">{escape(nome)}</text>')


def cartao(nome, nivel):
    icone, cor = SIMBOLOS[nome]
    barras = "".join(f'<rect x="{72 + i * 38}" y="60" width="32" height="6" rx="3" fill="{cor if i < NIVEIS[nivel] else "#3A3F46"}"/>' for i in range(3))
    return svg(202, 80, f"{nome}: {nivel.lower()}", f'<rect x="1" y="1" width="200" height="78" rx="8" fill="{GRAFITE}" stroke="#33373D" stroke-width="2"/>'
               f'{simbolo(icone, 18, 22, 36, cor)}<text x="72" y="30" font-size="17" font-weight="700" fill="{CLARO}">{nome}</text>'
               f'<text x="72" y="49" font-size="13" fill="{APAGADO}">{nivel}</text>{barras}')


def arquivo(nome):
    limpo = nome.lower().replace("ç", "c")
    return "-".join("".join(c if c.isalnum() else " " for c in limpo).split()) + ".svg"


def principal():
    for sub in ("chips", "niveis"):
        (PASTA / sub).mkdir(parents=True, exist_ok=True)
    imagens = {"banner.svg": banner()}
    imagens |= {f"selo-{n:02}.svg": selo(n) for n in range(1, SECOES + 1)}
    imagens |= {f"niveis/{arquivo(n)}": cartao(n, nivel) for n, nivel in LINGUAGENS}
    imagens |= {f"chips/{arquivo(n)}": etiqueta(n, cor) for _, cor, nomes in FERRAMENTAS for n in nomes}
    imagens |= {f"chips/{arquivo(n)}": etiqueta(n, CIANO, a_aprender=True) for n in TRILHA}
    for nome, conteudo in imagens.items():
        (PASTA / nome).write_text(conteudo, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    principal()
