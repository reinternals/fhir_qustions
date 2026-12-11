"""Gera o deck do Anki dos recursos FHIR R4 a partir de recursos_fhir_r4_scope_and_usage.md.

Uso (na raiz do repositório):  python anki/build_resources_deck.py

Dois cartões por recurso:
  - "nome -> escopo": frente com o nome do recurso; verso com o Scope and Usage completo.
  - "escopo -> nome": frente com o primeiro parágrafo descritivo, com o nome escondido;
    verso com o nome do recurso. Só é criado quando o recurso tem texto descritivo.

Saída: anki/fhir_recursos_pt.apkg e anki/fhir_recursos_pt.txt. Usa apenas a biblioteca padrão.
"""

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_anki import inline_md, write_apkg, write_txt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
SOURCE = ROOT / "recursos_fhir_r4_scope_and_usage.md"
CFG = {"deck": "FHIR R4 Recursos - Scope and Usage (PT-BR)", "out": "fhir_recursos_pt"}

MATURITY_RE = re.compile(r"^\*\*Maturidade:\*\* (.+?) · \[Página R4\]\((\S+)\)$")
MASK = "<b>[ ? ]</b>"


def parse(path: Path):
    """Lê o markdown e devolve a lista de recursos com grupo, categoria, maturidade, link e corpo."""
    resources, group, category, current = [], None, None, None
    started = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## ") and line != "## Índice":
            started = True
            group, current = line[3:].strip(), None
        elif not started:
            continue
        elif line.startswith("### "):
            category, current = line[4:].strip(), None
        elif line.startswith("#### "):
            current = {"name": line[5:].strip(), "group": group, "category": category, "body": []}
            resources.append(current)
        elif line.strip() == "---":
            current = None
        elif current is not None:
            m = MATURITY_RE.match(line.strip())
            if m and "maturity" not in current:
                current["maturity"], current["url"] = m.group(1), m.group(2)
            else:
                current["body"].append(line)
    return resources


def body_to_html(lines) -> str:
    """Markdown simples (parágrafos, listas aninhadas, tabelas, citações, código) para HTML."""
    out, para, list_stack, table, code = [], [], [], [], None

    def flush_para():
        if para:
            out.append("<p>" + " ".join(inline_md(p.strip()) for p in para) + "</p>")
            para.clear()

    def close_lists(level=0):
        while len(list_stack) > level:
            out.append("</li></ul>")
            list_stack.pop()

    def flush_table():
        if table:
            rows = [r for r in table if not re.match(r"^\|[\s\-|]+\|$", r)]
            cells = [[inline_md(c.strip()) for c in r.strip().strip("|").split("|")] for r in rows]
            html_rows = [
                "<tr>" + "".join(f"<{'th' if i == 0 else 'td'}>{c}</{'th' if i == 0 else 'td'}>" for c in row) + "</tr>"
                for i, row in enumerate(cells)
            ]
            out.append('<table border="1" cellpadding="4" style="border-collapse:collapse">' + "".join(html_rows) + "</table>")
            table.clear()

    for line in lines:
        if code is not None:
            if line.startswith("```"):
                out.append("<pre><code>" + "<br>".join(html.escape(c, quote=False) for c in code) + "</code></pre>")
                code = None
            else:
                code.append(line)
            continue
        if line.startswith("```"):
            flush_para(); close_lists(); flush_table()
            code = []
            continue
        item = re.match(r"^( *)(?:-|\d+\.) (.*)$", line)
        if item:
            flush_para(); flush_table()
            level = len(item.group(1)) // 2 + 1
            if level > len(list_stack):
                while len(list_stack) < level:
                    out.append("<ul><li>")
                    list_stack.append(level)
            else:
                close_lists(level)
                out.append("</li><li>")
            out.append(inline_md(item.group(2)))
        elif line.startswith("|"):
            flush_para(); close_lists()
            table.append(line)
        elif line.startswith("> "):
            flush_para(); close_lists(); flush_table()
            out.append('<p style="color:#888"><i>' + inline_md(line[2:]) + "</i></p>")
        elif not line.strip():
            flush_para(); flush_table()
        elif list_stack and line.startswith("  "):
            out.append("<br>" + inline_md(line.strip()))
        else:
            close_lists(); flush_table()
            para.append(line)
    flush_para(); close_lists(); flush_table()
    return "".join(out)


SKIP_PREFIXES = (
    "**", ">", "- ", "|", "Este recurso é referenciado", "A especificação R4 não traz",
    '"Todo"', '"TODO"', "Observe que este conteúdo é preliminar", "Os implementadores devem estar",
)


def prompt_paragraph(r) -> str | None:
    """Primeiro parágrafo que descreve o recurso (ignora avisos, notas e frases de workflow)."""
    paragraphs, buf = [], []
    for line in r["body"] + [""]:
        if line.strip():
            buf.append(line.strip())
        elif buf:
            paragraphs.append(" ".join(buf))
            buf = []
    for p in paragraphs:
        if p.startswith(SKIP_PREFIXES):
            continue
        if re.match(r"^(Este recurso é um|\w+ é um dos recursos de|\w+ é um recurso de|O recurso \w+ é um recurso de)", p):
            continue
        if len(p) >= 60:
            return p
    return None


def mask_name(text: str, name: str) -> str:
    words = re.findall(r"[A-Z][a-z]+|[A-Z]+(?![a-z])", name)
    patterns = [re.escape(name)]
    if len(words) > 1:
        patterns.append(r"\s*".join(re.escape(w) for w in words))
    # Mascara só o texto visível: as URLs dos links ficam intactas.
    pieces = re.split(r"(\]\([^)]*\))", text)
    for i in range(0, len(pieces), 2):
        for pat in patterns:
            pieces[i] = re.sub(rf"(?<![\w#]){pat}s?(?![\w])", "\x01", pieces[i], flags=re.I)
    html_text = inline_md("".join(pieces))
    return html_text.replace("\x01", MASK)


def tag_part(text: str) -> str:
    base = text.split(" (")[0]
    return re.sub(r"[^A-Za-z0-9]+", "_", base).strip("_")


def build():
    resources = parse(SOURCE)
    if not resources:
        sys.exit("nenhum recurso encontrado no arquivo de origem")
    cards, reverse = [], 0
    for r in resources:
        name = r["name"]
        meta = (
            f'<div class="meta" style="font-size:0.75em;color:#888;margin-bottom:0.8em">'
            f'{inline_md(r["group"])} · {inline_md(r["category"])} · Maturidade {r.get("maturity", "?")}</div>'
        )
        link = f'<p><a href="{r["url"]}">Página R4 de {name}</a></p>'
        tags = [
            "FHIR::Recursos",
            f"FHIR::Recursos::{tag_part(r['group'])}::{tag_part(r['category'])}",
            f"FHIR::Maturidade::{r.get('maturity', 'x')}",
        ]
        cards.append({
            "guid": f"fhir-res-pt-{name.lower()}-escopo",
            "front": meta + f"<b>{name}</b><br><br>Qual é o escopo e uso (Scope and Usage) deste recurso?",
            "back": body_to_html(r["body"]) + link,
            "tags": tags + ["FHIR::Recursos::nome_para_escopo"],
        })
        p = prompt_paragraph(r)
        if p:
            reverse += 1
            cards.append({
                "guid": f"fhir-res-pt-{name.lower()}-nome",
                # Só o grupo: a categoria às vezes entrega o nome (ex.: "Evidence-Based Medicine").
                "front": (
                    f'<div class="meta" style="font-size:0.75em;color:#888;margin-bottom:0.8em">'
                    f'{inline_md(r["group"])}</div>'
                    "Qual recurso FHIR é descrito abaixo?<br><br>" + mask_name(p, name)
                ),
                "back": f"<b>{name}</b>" + link,
                "tags": tags + ["FHIR::Recursos::escopo_para_nome"],
            })
    write_txt(CFG, cards, OUT / f"{CFG['out']}.txt")
    write_apkg("res-pt", CFG, cards, OUT / f"{CFG['out']}.apkg")
    print(f"{CFG['out']}: {len(resources)} recursos, {len(cards)} cartoes ({reverse} do tipo escopo -> nome)")


if __name__ == "__main__":
    build()
