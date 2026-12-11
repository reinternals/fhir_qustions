"""Gera os decks do Anki (EN e PT-BR) a partir dos bancos de questões.

Uso (na raiz do repositório):  python anki/build_anki.py

Saída, para cada idioma:
  - anki/fhir_deck_<lang>.apkg : pacote do Anki (desktop, AnkiDroid e AnkiMobile)
  - anki/fhir_deck_<lang>.txt  : texto separado por tab, com HTML (importação no desktop)

Usa apenas a biblioteca padrão do Python.
"""

import hashlib
import html
import json
import re
import sqlite3
import sys
import tempfile
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent

DECKS = {
    "en": {
        "deck": "FHIR Foundational Implementer (EN)",
        "answer_label": "Answer",
        "questions": ["question_bank.md", "question_bank_server.md", "question_bank_terminology.md"],
        "answers": [
            "question_bank_answers.md",
            "question_bank_server_answers.md",
            "question_bank_terminology_answers.md",
        ],
        "out": "fhir_deck_en",
    },
    "pt": {
        "deck": "FHIR Foundational Implementer (PT-BR)",
        "answer_label": "Resposta",
        "questions": ["question_bank_pt.md", "question_bank_server_pt.md", "question_bank_terminology_pt.md"],
        "answers": [
            "question_bank_answers_pt.md",
            "question_bank_server_answers_pt.md",
            "question_bank_terminology_answers_pt.md",
        ],
        "out": "fhir_deck_pt",
    },
}

HEADING_RE = re.compile(r"^## (\d[A-Z])\. (.+)$")
QUESTION_RE = re.compile(r"^\*\*Q(\d+)\.\*\* (.*)$")
OPTION_RE = re.compile(r"^- ([A-D])\. (.*)$")
ANSWER_RE = re.compile(r"^\*\*Q(\d+) — ([A-D])\.\*\* (.*)$")


# ---------------------------------------------------------------- markdown -> HTML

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
    """Converte várias linhas (com blocos ``` de código) para HTML numa única linha."""
    parts, in_code, code = [], False, []
    for line in lines:
        if line.startswith("```"):
            if in_code:
                parts.append("<pre><code>" + "<br>".join(html.escape(c, quote=False) for c in code) + "</code></pre>")
                code = []
            in_code = not in_code
            continue
        if in_code:
            code.append(line)
        elif line.strip():
            parts.append(inline_md(line.strip()))
    return "<br>".join(parts)


# ---------------------------------------------------------------- leitura dos .md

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


def load_cards(lang: str, cfg: dict):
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

    cards = []
    for n, q in sorted(questions.items()):
        code, name = q["block"]
        letter, rationale = answers[n]
        option_text = dict(q["options"])[letter]
        front = (
            f'<div class="meta" style="font-size:0.75em;color:#888;margin-bottom:0.8em">Q{n} · {code}. {inline_md(name)}</div>'
            + block_md(q["stem"])
            + '<div class="options" style="margin-top:0.9em">'
            + "<br>".join(f"<b>{l}.</b> {inline_md(t)}" for l, t in q["options"])
            + "</div>"
        )
        back = (
            f"<b>{cfg['answer_label']}: {letter}</b> — {inline_md(option_text)}"
            f"<br><br>{inline_md(rationale)}"
        )
        part = "Part" + code[0]
        cards.append({
            "guid": f"fhir-{lang}-q{n:03d}",
            "front": front,
            "back": back,
            "tags": [f"FHIR::{part}", f"FHIR::{part}::{code}"],
        })
    return cards


# ---------------------------------------------------------------- saída .txt

def write_txt(cfg: dict, cards, path: Path):
    rows = [
        "#separator:tab",
        "#html:true",
        "#notetype:Basic",
        f"#deck:{cfg['deck']}",
        "#guid column:1",
        "#tags column:4",
    ]
    for c in cards:
        rows.append("\t".join([c["guid"], c["front"], c["back"], " ".join(c["tags"])]))
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- saída .apkg

CSS = """.card { font-family: arial, sans-serif; font-size: 18px; text-align: left; color: black; background-color: white; }
.meta { font-size: 0.75em; color: #888; margin-bottom: 0.8em; }
.options { margin-top: 0.9em; line-height: 1.5; }
code { font-family: monospace; background: rgba(127,127,127,0.15); padding: 0 2px; border-radius: 3px; }
pre { white-space: pre-wrap; background: rgba(127,127,127,0.12); padding: 6px; border-radius: 4px; }
.nightMode .meta { color: #aaa; }"""

SCHEMA = """
CREATE TABLE col (id integer primary key, crt integer not null, mod integer not null, scm integer not null,
  ver integer not null, dty integer not null, usn integer not null, ls integer not null, conf text not null,
  models text not null, decks text not null, dconf text not null, tags text not null);
CREATE TABLE notes (id integer primary key, guid text not null, mid integer not null, mod integer not null,
  usn integer not null, tags text not null, flds text not null, sfld integer not null, csum integer not null,
  flags integer not null, data text not null);
CREATE TABLE cards (id integer primary key, nid integer not null, did integer not null, ord integer not null,
  mod integer not null, usn integer not null, type integer not null, queue integer not null, due integer not null,
  ivl integer not null, factor integer not null, reps integer not null, lapses integer not null, left integer not null,
  odue integer not null, odid integer not null, flags integer not null, data text not null);
CREATE TABLE revlog (id integer primary key, cid integer not null, usn integer not null, ease integer not null,
  ivl integer not null, lastIvl integer not null, factor integer not null, time integer not null, type integer not null);
CREATE TABLE graves (usn integer not null, oid integer not null, type integer not null);
CREATE INDEX ix_notes_usn on notes (usn);
CREATE INDEX ix_cards_usn on cards (usn);
CREATE INDEX ix_revlog_usn on revlog (usn);
CREATE INDEX ix_cards_nid on cards (nid);
CREATE INDEX ix_cards_sched on cards (did, queue, due);
CREATE INDEX ix_revlog_cid on revlog (cid);
CREATE INDEX ix_notes_csum on notes (csum);
"""


def stable_id(text: str) -> int:
    """Id numérico fixo, derivado de um texto, para o deck e o tipo de nota não duplicarem ao reimportar."""
    return 1_500_000_000_000 + int(hashlib.sha1(text.encode()).hexdigest()[:8], 16) % 100_000_000_000


def strip_html(text: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def write_apkg(lang: str, cfg: dict, cards, path: Path):
    now = int(time.time())
    deck_id = stable_id(f"deck-{lang}")
    model_id = stable_id(f"model-{lang}")

    model = {
        "id": model_id, "name": f"FHIR Q&A ({lang.upper()})", "type": 0, "mod": now, "usn": -1,
        "sortf": 0, "did": deck_id, "tags": [], "vers": [], "css": CSS,
        "latexPre": "\\documentclass[12pt]{article}\n\\special{papersize=3in,5in}\n\\usepackage{amssymb,amsmath}\n"
                    "\\pagestyle{empty}\n\\setlength{\\parindent}{0in}\n\\begin{document}\n",
        "latexPost": "\\end{document}", "latexsvg": False,
        "req": [[0, "any", [0]]],
        "flds": [
            {"name": n, "ord": i, "sticky": False, "rtl": False, "font": "Arial", "size": 20, "media": []}
            for i, n in enumerate(["Front", "Back"])
        ],
        "tmpls": [{
            "name": "Card 1", "ord": 0, "did": None, "bqfmt": "", "bafmt": "",
            "qfmt": "{{Front}}", "afmt": "{{FrontSide}}<hr id=answer>{{Back}}",
        }],
    }
    deck_common = {
        "mod": now, "usn": -1, "collapsed": False, "browserCollapsed": False, "desc": "",
        "newToday": [0, 0], "revToday": [0, 0], "lrnToday": [0, 0], "timeToday": [0, 0],
        "dyn": 0, "conf": 1, "extendNew": 10, "extendRev": 50,
    }
    decks = {
        "1": {"id": 1, "name": "Default", **deck_common},
        str(deck_id): {"id": deck_id, "name": cfg["deck"], **deck_common},
    }
    dconf = {"1": {
        "id": 1, "name": "Default", "mod": 0, "usn": 0, "maxTaken": 60, "autoplay": True, "timer": 0,
        "replayq": True, "dyn": False,
        "new": {"bury": True, "delays": [1, 10], "initialFactor": 2500, "ints": [1, 4, 7], "order": 1, "perDay": 20, "separate": True},
        "rev": {"bury": True, "ease4": 1.3, "fuzz": 0.05, "ivlFct": 1, "maxIvl": 36500, "minSpace": 1, "perDay": 200},
        "lapse": {"delays": [10], "leechAction": 0, "leechFails": 8, "minInt": 1, "mult": 0},
    }}
    conf = {
        "activeDecks": [1], "curDeck": 1, "newSpread": 0, "collapseTime": 1200, "timeLim": 0,
        "estTimes": True, "dueCounts": True, "curModel": None, "nextPos": len(cards) + 1,
        "sortType": "noteFld", "sortBackwards": False, "addToCur": True,
    }

    with tempfile.TemporaryDirectory() as tmp:
        db_path = Path(tmp) / "collection.anki2"
        db = sqlite3.connect(db_path)
        db.executescript(SCHEMA)
        db.execute(
            "INSERT INTO col VALUES (1, ?, ?, ?, 11, 0, 0, 0, ?, ?, ?, ?, '{}')",
            (now, now * 1000, now * 1000, json.dumps(conf), json.dumps({str(model_id): model}),
             json.dumps(decks), json.dumps(dconf)),
        )
        base_id = now * 1000
        for i, c in enumerate(cards):
            sort_field = strip_html(c["front"])
            csum = int(hashlib.sha1(sort_field.encode("utf-8")).hexdigest()[:8], 16)
            note_id = base_id + i
            db.execute(
                "INSERT INTO notes VALUES (?, ?, ?, ?, -1, ?, ?, ?, ?, 0, '')",
                (note_id, c["guid"], model_id, now, " " + " ".join(c["tags"]) + " ",
                 c["front"] + "\x1f" + c["back"], sort_field, csum),
            )
            db.execute(
                "INSERT INTO cards VALUES (?, ?, ?, 0, ?, -1, 0, 0, ?, 0, 0, 0, 0, 0, 0, 0, 0, '')",
                (base_id + i, note_id, deck_id, now, i + 1),
            )
        db.commit()
        db.close()

        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(db_path, "collection.anki2")
            z.writestr("media", "{}")


if __name__ == "__main__":
    for lang, cfg in DECKS.items():
        cards = load_cards(lang, cfg)
        write_txt(cfg, cards, OUT / f"{cfg['out']}.txt")
        write_apkg(lang, cfg, cards, OUT / f"{cfg['out']}.apkg")
        print(f"{cfg['out']}: {len(cards)} cartoes (.apkg e .txt)")
