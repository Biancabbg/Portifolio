
#!/usr/bin/env python3

"""Gera ../index.html a partir de data.py + templates/index.template.html.
Uso (dentro da pasta python/): python build.py
"""

import html
import sys

from pathlib import Path
from data import DATA


TEMPLATE = Path(__file__).parent / "templates" / "index.template.html"

e = html.escape


# Gera a lista de habilidades
def skills_html(d):
    return "".join(
        f'<div class="grupo-habilidades"><h3>{e(g)}</h3><ul class="etiquetas">'
        + "".join(f"<li>{e(s)}</li>" for s in items)
        + "</ul></div>"
        for g, items in d["skills"].items()
    )


# Gera os cartões de projetos
def projetos_html(d):
    out = []

    for p in d["projetos"]:
        tags = "".join(f"<li>{e(t)}</li>" for t in p["tags"])

        out.append(
            f'<article class="cartao-projeto">'
            f'<p class="tipo-projeto">{e(p["tipo"])}</p>'
            f'<h3>{e(p["nome"])}</h3>'
            f'<p>{e(p["desc"])}</p>'
            f'<ul class="etiquetas etiquetas-pequenas">{tags}</ul>'
            f'<a class="botao botao-secundario" href="{e(p["link"])}" '
            f'target="_blank" rel="noopener">Ver no GitHub</a>'
            f'</article>'
        )

    return "".join(out)


# Gera a seção de experiência e formação
def exp_html(d):
    out = []

    for x in d["experiencia"]:
        itens = "".join(f"<li>{e(i)}</li>" for i in x["itens"])

        out.append(
            f'<article class="item-trajetoria">'
            f'<div class="periodo">{e(x["periodo"])}</div>'
            f'<div>'
            f'<h3>{e(x["cargo"])}</h3>'
            f'<p class="texto-secundario">{e(x["empresa"])}</p>'
            f'<ul class="lista-atividades">{itens}</ul>'
            f'</div>'
            f'</article>'
        )

    for f in d["formacao"]:
        out.append(
            f'<article class="item-trajetoria">'
            f'<div class="periodo">{e(f["periodo"])}</div>'
            f'<div>'
            f'<h3>{e(f["curso"])}</h3>'
            f'<p class="texto-secundario">{e(f["inst"])}</p>'
            f'</div>'
            f'</article>'
        )

    return "".join(out)


# Monta a página completa
def build(d):
    page = TEMPLATE.read_text(encoding="utf-8")

    rep = {
        "{{TITLE}}": f'{d["nome"]} – Portfólio',
        "{{NOME}}": e(d["nome"]),
        "{{CURTO}}": e(d["curto"]),
        "{{CARGO}}": e(d["cargo"]),
        "{{OBJ}}": e(d["objetivo"]),
        "{{CIDADE}}": e(d["cidade"]),
        "{{EMAIL}}": e(d["email"]),
        "{{TEL}}": e(d["tel"]),
        "{{LINKEDIN}}": e(d["linkedin"]),
        "{{GITHUB}}": e(d["github"]),
        "{{SOBRE}}": "".join(f"<p>{e(p)}</p>" for p in d["sobre"]),
        "{{SKILLS}}": skills_html(d),
        "{{PROJETOS}}": projetos_html(d),
        "{{EXP}}": exp_html(d),
        "{{COMP}}": "".join(f"<li>{e(c)}</li>" for c in d["competencias"]),
        "{{PYSKILLS}}": ", ".join(f'"{s}"' for s in d["skills"]["Linguagens"]),
    }

    for chave, valor in rep.items():
        page = page.replace(chave, valor)

    return page


# Executa a geração do HTML
if __name__ == "__main__":

    destino = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).parent.parent / "index.html"
    )

    destino.write_text(build(DATA), encoding="utf-8")

    print(f"Portfólio gerado em {destino}")
