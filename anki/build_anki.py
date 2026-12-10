"""Gera dois arquivos de importação do Anki (EN e PT-BR) a partir dos bancos de questões.

Uso (na raiz do repositório):  python anki/build_anki.py

Saída: anki/fhir_deck_en.txt e anki/fhir_deck_pt.txt (texto separado por tab, com HTML).
Não depende de nenhuma biblioteca externa.
"""

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent

DECKS = {
    "en": {
        "deck": "FHIR Foundational Implementer (EN)",
        "answer_label": "Answer",
        "questions": ["question_bank.md", "question_bank_server.md"],
        "answers": ["question_bank_answers.md", "question_bank_server_answers.md"],
        "out": "fhir_deck_en.txt",
    },
    "pt": {
        "deck": "FHIR Foundational Implementer (PT-BR)",
        "answer_label": "Resposta",
        "questions": ["question_bank_pt.md", "question_bank_server_pt.md"],
        "answers": ["question_bank_answers_pt.md", "question_bank_server_answers_pt.md"],
        "out": "fhir_deck_pt.txt",
    },
}

HEADING_RE = re.compile(r"^## (\d[A-Z])\. (.+)$")
QUESTION_RE = re.compile(r"^\*\*Q(\d+)\.\*\* (.*)$")
OPTION_RE = re.compile(r"^- ([A-D])\. (.*)$")
ANSWER_RE = re.compile(r"^\*\*Q(\d+) — ([A-D])\.\*\* (.*)$")


def inline_md(text: str) -> str:
    """Converte o markdown de uma linha (código, negrito, links) para HTML."""
    codes = []

    def keep_code(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(
        r"\x00(\d+)\x00",
        lambda m: f"<code>{html.escape(codes[int(m.group(1))], quote=False)}</code>",
        text,
    )
    return text.replace("\t", " ")


def block_md(lines) -> str:
    """Converte várias linhas (com blocos ``` de código) para HTML."""
    parts, in_code, code = [], False, []
    for line in lines:
        if line.startswith("```"):
            if in_code:
                parts.append("<pre><code>" + html.escape("\n".join(code), quote=False) + "</code></pre>")
                code = []
            in_code = not in_code
            continue
        if in_code:
            code.append(line)
        elif line.strip():
            parts.append(inline_md(line.strip()))
    # Dentro do <pre> as quebras de linha viram <br> para caber numa única linha do arquivo.
    joined = "<br>".join(parts)
    return re.sub(
        r"<pre><code>(.*?)</code></pre>",
        lambda m: "<pre><code>" + m.group(1).replace("\n", "<br>") + "</code></pre>",
        joined,
        flags=re.S,
    )


def parse_questions(path: Path):
    questions, block, current = {}, None, None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        h = HEADING_RE.match(line)
        q = QUESTION_RE.match(line)
        if h:
            block, current = (h.group(1), h.group(2)), None
        elif q:
            current = {"block": block, "stem": [q.group(2)], "options": []}
            questions[int(q.group(1))] = current
        elif line.startswith("#") or line == "---":
            current = None
        elif current is not None:
            o = OPTION_RE.match(line)
            if o:
                current["options"].append((o.group(1), o.group(2)))
            else:
                current["stem"].append(line)
    return questions


def parse_answers(path: Path):
    answers = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        a = ANSWER_RE.match(line.strip())
        if a:
            answers[int(a.group(1))] = (a.group(2), a.group(3))
    return answers


def build(lang: str, cfg: dict) -> int:
    questions, answers = {}, {}
    for name in cfg["questions"]:
        questions.update(parse_questions(ROOT / name))
    for name in cfg["answers"]:
        answers.update(parse_answers(ROOT / name))

    errors = []
    for n, q in sorted(questions.items()):
        if len(q["options"]) != 4:
            errors.append(f"Q{n}: {len(q['options'])} alternativas")
        if n not in answers:
            errors.append(f"Q{n}: sem resposta")
    for n in answers:
        if n not in questions:
            errors.append(f"Q{n}: resposta sem questão")
    if errors:
        sys.exit(f"[{lang}] problemas encontrados:\n" + "\n".join(errors))

    rows = [
        "#separator:tab",
        "#html:true",
        "#notetype:Basic",
        f"#deck:{cfg['deck']}",
        "#guid column:1",
        "#tags column:4",
    ]
    for n, q in sorted(questions.items()):
        code, name = q["block"]
        letter, rationale = answers[n]
        option_text = dict(q["options"])[letter]

        front = (
            f'<div style="font-size:0.75em;color:#888">Q{n} · {code}. {inline_md(name)}</div><br>'
            + block_md(q["stem"])
            + "<br><br>"
            + "<br>".join(f"<b>{l}.</b> {inline_md(t)}" for l, t in q["options"])
        )
        back = (
            f"<b>{cfg['answer_label']}: {letter}</b> — {inline_md(option_text)}"
            f"<br><br>{inline_md(rationale)}"
        )
        part = "Part" + code[0]
        tags = f"FHIR::{part} FHIR::{part}::{code}"
        guid = f"fhir-{lang}-q{n:03d}"
        rows.append("\t".join([guid, front, back, tags]))

    (OUT / cfg["out"]).write_text("\n".join(rows) + "\n", encoding="utf-8")
    return len(questions)


if __name__ == "__main__":
    for lang, cfg in DECKS.items():
        count = build(lang, cfg)
        print(f"{cfg['out']}: {count} cartões")
