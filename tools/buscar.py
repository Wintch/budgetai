#!/usr/bin/env python3
"""buscar: the one or two sections of the guides that answer a question, instead of a whole page.

  python3 tools/buscar.py monotributo recategorizacion        the best 2 sections (about 1,500 characters each)
  python3 tools/buscar.py "factura de luz" --top 1            only the best one
  python3 tools/buscar.py --page UTILITIES_AR.md --section 3   one section in full (the number a result printed)
  python3 tools/buscar.py --list UTILITIES_AR.md              the sections of one page, numbered

Why: an assistant answering a money question read docs/INDEX.md and then a whole page (up to 23 KB), about 8,000 tokens that stayed in
the conversation. Most questions need one section. Each result says its page, its section, and the page's status and expiry date from
its front-matter; a page past `expires` is flagged STALE and must be re-checked before it is quoted (as docs/INDEX.md says).

Matching is plain and offline: accents and case are folded, words of 3+ letters count, a word in a heading or in the page's topics
counts more than one in the text, and a section that has every word of the question ranks first. Standard library only.
"""
import argparse, datetime, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(os.path.dirname(HERE), "docs")
STOP = set("que con los las del por para una uno unos unas como cual cuales donde cuando the and for with from how what".split())


def fold(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s)


# The guides are written in English and questions come in Spanish: a few everyday money words map to the guides' own words, and long
# words are compared by their first 7 letters, so "recategorizacion" meets "recategorisation" and "electricidad" meets "electricity".
SYN = {"luz": "electricity", "factura": "bill", "facturas": "bill", "boleta": "bill", "impuesto": "tax", "impuestos": "tax",
       "alquiler": "rent", "sueldo": "salary", "deuda": "debt", "deudas": "debt", "ahorro": "savings", "ahorrar": "savings",
       "plata": "money", "dinero": "money", "pago": "payment", "pagar": "payment", "cuota": "payment", "multa": "fine",
       "multas": "fine", "agua": "water", "garrafa": "gas", "supermercado": "groceries", "precios": "prices", "cobrar": "income",
       "ingresos": "income", "vencimiento": "due", "vencimientos": "due", "propina": "tips", "propinas": "tips"}


def stem(w):
    return w[:7] if len(w) > 7 else w


def words(s):
    return [stem(SYN.get(w, w)) for w in fold(s).split() if len(w) >= 3 and w not in STOP]


def front(text):
    """(front-matter dict, body). Simple `key: value` lines between the first two `---` lines."""
    meta, body = {}, text
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        body = text[m.end():]
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            if k.strip() and v.strip():
                meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, body


def sections(body):
    """[(heading, text)] split at ## and ### headings; the text before the first heading is the page's lead."""
    out, head, buf = [], "(intro)", []
    for line in body.splitlines():
        if re.match(r"^#{2,3} ", line):
            if "".join(buf).strip():
                out.append((head, "\n".join(buf).strip()))
            head, buf = line.lstrip("#").strip(), []
        elif not re.match(r"^# ", line):
            buf.append(line)
    if "".join(buf).strip():
        out.append((head, "\n".join(buf).strip()))
    return out


def pages(docs):
    for name in sorted(os.listdir(docs)):
        if name.endswith(".md") and name != "INDEX.md":
            meta, body = front(open(os.path.join(docs, name), encoding="utf-8").read())
            yield name, meta, sections(body)


def stale(meta, today=None):
    try:
        return datetime.date.fromisoformat(meta.get("expires", "")[:10]) < (today or datetime.date.today())
    except ValueError:
        return False


def label(name, meta, i, head, today=None):
    st = meta.get("status", "?") + (", expires " + meta["expires"][:10] if meta.get("expires") else "")
    return f"== {name} § {i} {head} ({st}{', STALE: re-check before quoting' if stale(meta, today) else ''})"


def search(query, docs=DOCS, top=2, cut=1500, today=None):
    q = list(dict.fromkeys(words(query)))
    if not q:
        return []
    scored = []
    for name, meta, secs in pages(docs):
        page_words = set(words(meta.get("topics", "") + " " + meta.get("title", "")))
        for i, (head, text) in enumerate(secs, 1):
            hw, tw = set(words(head)), words(text)
            score = sum(3 * (w in hw) + 2 * (w in page_words) + min(tw.count(w), 5) for w in q)
            covered = sum(1 for w in q if w in hw or w in page_words or w in tw)
            if score:
                scored.append(((covered == len(q), score), name, meta, i, head, text))
    scored.sort(key=lambda x: x[0], reverse=True)
    out = []
    for _, name, meta, i, head, text in scored[:top]:
        body = text if len(text) <= cut else text[:cut].rsplit(" ", 1)[0] + \
            f" [...] (whole section: python3 tools/buscar.py --page {name} --section {i})"
        out.append(label(name, meta, i, head, today) + "\n" + body)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="the guide sections that answer a question")
    ap.add_argument("query", nargs="*")
    ap.add_argument("--top", type=int, default=2)
    ap.add_argument("--cut", type=int, default=1500)
    ap.add_argument("--page")
    ap.add_argument("--section", type=int)
    ap.add_argument("--list")
    ap.add_argument("--docs", default=DOCS)
    a = ap.parse_args(argv)
    if a.list or a.page:
        name = os.path.basename(a.list or a.page)
        path = os.path.join(a.docs, name)
        if not os.path.isfile(path):
            print(f"no page {name}; see docs/INDEX.md")
            return 1
        meta, body = front(open(path, encoding="utf-8").read())
        secs = sections(body)
        if a.list or not a.section:
            for i, (head, text) in enumerate(secs, 1):
                print(f"{i}. {head} ({len(text)} chars)")
            return 0
        if not 1 <= a.section <= len(secs):
            print(f"{name} has sections 1-{len(secs)}")
            return 1
        head, text = secs[a.section - 1]
        print(label(name, meta, a.section, head) + "\n" + text)
        return 0
    found = search(" ".join(a.query), a.docs, a.top, a.cut)
    print("\n\n".join(found) if found else "Nothing matched. Look at docs/INDEX.md for the page, or say it is not covered.")
    return 0 if found else 2


if __name__ == "__main__":
    sys.exit(main())
