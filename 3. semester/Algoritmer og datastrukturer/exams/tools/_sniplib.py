"""Shared loader / validator / matcher for the exam snippet toolkit (stdlib only)."""
from __future__ import annotations

import difflib
import re
import tomllib
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNIPPET_DIR = ROOT / "snippets"

TOPICS = ("basics linear hashing recursion sorting heap trees graphs mst "
          "design strings complexity checklist answer").split()
REQUIRED = ("id", "title", "topic", "aliases")
KNOWN = set(REQUIRED) | {"complexity", "notes", "pseudo", "cpp", "tags", "checklist", "answer"}
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
STOPWORDS = {"of", "the", "a", "an", "in", "og", "i", "af", "en", "et", "til", "to", "for"}


# ---------------------------------------------------------------- text helpers
def _strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def _fold(tok: str, mapping: dict[str, str]) -> str:
    for k, v in mapping.items():
        tok = tok.replace(k, v)
    return _strip_accents(tok)


_AE = {"æ": "ae", "ø": "oe", "å": "aa"}
_PLAIN = {"æ": "a", "ø": "o", "å": "a"}


def token_forms(text: str) -> list[tuple[str, str]]:
    """Split into words; each word as (ae/oe/aa-folded, plain-folded)."""
    out = []
    for tok in re.findall(r"[^\W_]+", text.lower()):
        out.append((_fold(tok, _AE), _fold(tok, _PLAIN)))
    return out


def normalise(text: str) -> str:
    """Lowercase, fold æøå -> ae/oe/aa, drop punctuation/hyphens/underscores."""
    return " ".join(a for a, _ in token_forms(text))


def compact(text: str) -> str:
    return normalise(text).replace(" ", "")


_TAB = re.compile(r"\\\$|\$\{\d+\|([^}|,]*)[^}]*\|\}|\$\{\d+(?::([^{}]*))?\}|\$\d+")


def strip_tabstops(text: str) -> str:
    """Remove VS Code tab stops, keep defaults; `\\$` becomes `$`."""
    def repl(m: re.Match) -> str:
        if m.group(0) == "\\$":
            return "\\$"  # kept for now so it is not read as a tab stop
        return m.group(1) or m.group(2) or ""
    prev = None
    while prev != text:
        prev, text = text, _TAB.sub(repl, text)
    return text.replace("\\$", "$")


def clean_body(text: str) -> str:
    return strip_tabstops(text.strip("\n")).rstrip() + "\n"


# ------------------------------------------------------------ answer templates
# An `answer` body is plain prose with LaTeX. In it a backslash is ALWAYS literal LaTeX
# (\[ \( \frac \{ \\ ...), `\$` is a literal dollar, `${1:default}` / `${1}` / `$1` / `${1|a,b|}` are
# tab stops, and any other `$` is an error. The VS Code generator re-escapes backslashes itself.
_TAB_RE = re.compile(r"\$\{(\d+)\}|\$(\d+)|\$\{(\d+):((?:[^{}$]|\{(?:[^{}$]|\{[^{}$]*\})*\})*)\}|\$\{(\d+)\|([^{}$|]*)\|\}")


def answer_tokens(text: str) -> tuple[list[tuple], list[str]]:
    """Scan an answer body. Tokens: ('text', s) or ('tab', n, default, form). Plus error strings."""
    toks: list[tuple] = []
    errs: list[str] = []
    buf: list[str] = []

    def flush():
        if buf:
            toks.append(("text", "".join(buf)))
            buf.clear()

    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\":
            nxt = text[i + 1] if i + 1 < n else ""
            if nxt == "$":
                buf.append("$")
                i += 2
            elif nxt == "\\":  # LaTeX line break: two literal backslashes
                buf.append("\\\\")
                i += 2
            else:
                buf.append("\\")
                i += 1
        elif c == "$":
            m = _TAB_RE.match(text, i)
            if not m:
                line = text.count("\n", 0, i) + 1
                errs.append(f"line {line}: unescaped '$' (write \\$ for a literal dollar; tab stops are "
                            "${1:default}, and a default may not contain $)")
                i += 1
                continue
            flush()
            if m.group(1) is not None:
                toks.append(("tab", int(m.group(1)), "", "plain"))
            elif m.group(2) is not None:
                toks.append(("tab", int(m.group(2)), "", "plain"))
            elif m.group(3) is not None:
                sub, e2 = answer_tokens(m.group(4))
                errs += e2
                toks.append(("tab", int(m.group(3)), "".join(t[1] if t[0] == "text" else t[2] for t in sub), "default"))
            else:
                opts = m.group(6).split(",")
                toks.append(("tab", int(m.group(5)), opts[0], "choice:" + m.group(6)))
            i = m.end()
        else:
            buf.append(c)
            i += 1
    flush()
    return toks, errs


def _tidy(text: str) -> str:
    return "\n".join(l.rstrip() for l in text.split("\n")).rstrip()


def answer_plain(text: str) -> str:
    """Ready-to-paste answer: tab stops replaced by their default words."""
    toks, _ = answer_tokens(text.strip("\n"))
    return _tidy("".join(t[1] if t[0] == "text" else t[2] for t in toks)) + "\n"


def answer_raw(text: str) -> str:
    """Answer exactly as written (tab stops visible)."""
    return _tidy(text.strip("\n")) + "\n"


def _vs_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace("$", "\\$").replace("}", "\\}")


def answer_vscode(text: str) -> str:
    """The text as it must appear in a VS Code snippet body (before JSON encoding)."""
    toks, _ = answer_tokens(text.strip("\n"))
    out = []
    for t in toks:
        if t[0] == "text":
            out.append(t[1].replace("\\", "\\\\").replace("$", "\\$"))
        elif t[3] == "plain":
            out.append("${%d}" % t[1])
        elif t[3] == "default":
            out.append("${%d:%s}" % (t[1], _vs_escape(t[2])))
        else:
            out.append("${%d|%s|}" % (t[1], t[3][7:]))
    return _tidy("".join(out))


_MATH_RE = re.compile(r"\\\[(.*?)\\\]|\\\((.*?)\\\)", re.S)


def latex_parts(text: str) -> list[str]:
    r"""The math of an answer (\[ .. \] and \( .. \) unwrapped), tab stops replaced by defaults."""
    plain = answer_plain(text)
    out = []
    for m in _MATH_RE.finditer(plain):
        body = m.group(1) if m.group(1) is not None else m.group(2)
        body = "\n".join(l.strip() for l in body.strip().split("\n"))
        if body:
            out.append(body)
    return out


def check_answer(text: str) -> list[str]:
    errs = answer_tokens(text.strip("\n"))[1]
    plain = answer_plain(text)
    for ln, line in enumerate(plain.split("\n"), 1):
        st = line.lstrip()
        if st.startswith("|"):
            errs.append(f"line {ln}: markdown table line (starts with '|'); use plain sentences or '- ' bullets")
        if st.startswith("```") or st.startswith("~~~"):
            errs.append(f"line {ln}: code fence not allowed in an answer (plain text only)")
    if plain.count("\\[") != plain.count("\\]"):
        errs.append("unbalanced \\[ ... \\] display math")
    if plain.count("\\(") != plain.count("\\)"):
        errs.append("unbalanced \\( ... \\) inline math")
    return errs


# --------------------------------------------------------------------- loading
def checklist_bodies(text: str) -> tuple[str, str]:
    """A `checklist` field (plain lines like '[ ] mention X', '## Section') becomes a pseudo (#) and a cpp (//) comment body."""
    out = {"#": [], "//": []}
    for line in text.strip("\n").splitlines():
        line = line.rstrip()
        if line.startswith("## "):
            line = "--- " + line[3:].strip() + " ---"
        for mark, lines in out.items():
            lines.append(f"{mark} {line}" if line else mark)
    return "\n".join(out["#"]), "\n".join(out["//"])


class Snippet:
    def __init__(self, d: dict, source: str):
        self.id = d["id"]
        self.title = d["title"]
        self.topic = d["topic"]
        self.aliases = list(d["aliases"])
        self.tags = list(d.get("tags", []))
        self.complexity = (d.get("complexity") or "").strip()
        self.notes = (d.get("notes") or "").strip()
        self.pseudo = (d.get("pseudo") or "").strip("\n")
        self.cpp = (d.get("cpp") or "").strip("\n")
        self.answer = (d.get("answer") or "").strip("\n")
        if d.get("checklist") and not (self.pseudo or self.cpp):
            self.pseudo, self.cpp = checklist_bodies(d["checklist"])
        self.source = source
        self._index()

    def body(self, kind: str) -> str:
        if kind == "answer":
            return answer_plain(self.answer)
        return strip_tabstops(getattr(self, kind).strip("\n")).rstrip() + "\n"

    def _index(self) -> None:
        # phrases: id/title/aliases (strong); extras: topic/tags (weak)
        self.phrases = []
        for text in [self.id, self.title, *self.aliases]:
            words = token_forms(text)
            if words:
                self.phrases.append(words)
        self.compacts = {compact(t) for t in [self.id, self.title, *self.aliases]}
        self.extra = [w for t in [self.topic, *self.tags] for w in token_forms(t)]


def validate_dict(d: dict, source: str) -> list[str]:
    """Return a list of error strings for one snippet table."""
    errs = []
    sid = d.get("id", "?")
    where = f"{source}: snippet '{sid}'"
    for k in REQUIRED:
        if k not in d:
            errs.append(f"{where}: missing required field '{k}'")
    for k in ("id", "title", "topic", "complexity", "notes", "pseudo", "cpp", "checklist", "answer"):
        if k in d and not isinstance(d[k], str):
            errs.append(f"{where}: '{k}' must be a string")
    for k in ("aliases", "tags"):
        if k in d and not (isinstance(d[k], list) and all(isinstance(x, str) and x.strip() for x in d[k])):
            errs.append(f"{where}: '{k}' must be a list of non-empty strings")
    if isinstance(d.get("id"), str) and not ID_RE.match(d["id"]):
        errs.append(f"{where}: id must be kebab-case (a-z, 0-9, hyphens)")
    if isinstance(d.get("title"), str) and not d["title"].strip():
        errs.append(f"{where}: title is empty")
    if isinstance(d.get("topic"), str) and d["topic"] not in TOPICS:
        errs.append(f"{where}: topic '{d['topic']}' not in {', '.join(TOPICS)}")
    bodies = [k for k in ("pseudo", "cpp", "checklist", "answer") if k in d]
    if not bodies:
        errs.append(f"{where}: needs at least one of 'pseudo' / 'cpp' / 'checklist' / 'answer'")
    if d.get("topic") == "answer":
        if "answer" not in d:
            errs.append(f"{where}: topic 'answer' needs an 'answer' field")
        if isinstance(d.get("id"), str) and not d["id"].startswith("ans-"):
            errs.append(f"{where}: answer ids must start with 'ans-'")
        if isinstance(d.get("title"), str) and not d["title"].startswith("Answer: "):
            errs.append(f"{where}: answer titles must start with 'Answer: '")
    elif "answer" in d:
        errs.append(f"{where}: 'answer' is only allowed with topic = 'answer'")
    if isinstance(d.get("answer"), str) and d["answer"].strip():
        for e in check_answer(d["answer"]):
            errs.append(f"{where}: answer: {e}")
    for k in bodies:
        if isinstance(d[k], str) and not d[k].strip():
            errs.append(f"{where}: '{k}' is empty")
    return errs


def load_all(snippet_dir: Path | None = None) -> tuple[list[Snippet], list[str], list[str]]:
    """Load every *.toml in snippet_dir. Returns (valid snippets, errors, warnings)."""
    d = Path(snippet_dir) if snippet_dir else SNIPPET_DIR
    snippets: list[Snippet] = []
    errors: list[str] = []
    warnings: list[str] = []
    seen: dict[str, str] = {}
    for f in sorted(d.glob("*.toml")):
        try:
            with open(f, "rb") as fh:
                data = tomllib.load(fh)
        except (tomllib.TOMLDecodeError, UnicodeDecodeError, OSError) as e:
            errors.append(f"{f.name}: cannot parse: {e}")
            continue
        for key in data:
            if key != "snippet":
                warnings.append(f"{f.name}: unknown top-level key '{key}'")
        items = data.get("snippet", [])
        if not isinstance(items, list):
            errors.append(f"{f.name}: 'snippet' must be an array of tables ([[snippet]])")
            continue
        if not items:
            warnings.append(f"{f.name}: contains no [[snippet]]")
        for i, item in enumerate(items, 1):
            src = f"{f.name}#{i}"
            errs = validate_dict(item, src)
            for k in item:
                if k not in KNOWN:
                    warnings.append(f"{src}: unknown field '{k}'")
            sid = item.get("id")
            if isinstance(sid, str):
                if sid in seen:
                    errs.append(f"{src}: duplicate id '{sid}' (also in {seen[sid]})")
                else:
                    seen[sid] = src
            if errs:
                errors.extend(errs)
            else:
                snippets.append(Snippet(item, f.name))
    return snippets, errors, warnings


# -------------------------------------------------------------------- matching
def _word_score(q: tuple[str, str], w: tuple[str, str]) -> float:
    best = 0.0
    for qq in set(q):
        for ww in set(w):
            if qq == ww:
                return 10.0
            if len(qq) >= 2 and ww.startswith(qq):
                best = max(best, 7.0)
            elif len(ww) >= 4 and qq.startswith(ww):
                best = max(best, 5.0)
            elif len(qq) >= 4 and qq in ww:
                best = max(best, 3.5)
            elif len(qq) >= 4 and len(ww) >= 4:
                r = difflib.SequenceMatcher(None, qq, ww).ratio()
                if r >= 0.78:
                    best = max(best, 6.0 * r)
                elif len(ww) > len(qq):  # typo inside a prefix, e.g. "qiuck" -> "quicksort"
                    r = difflib.SequenceMatcher(None, qq, ww[:len(qq)]).ratio()
                    if r >= 0.8:
                        best = max(best, 4.5 * r)
    return best


def _phrase_words(words: list[tuple[str, str]]) -> list[tuple[str, str]]:
    if len(words) > 1:  # joined form, so "binarysearch" matches "binary search"
        words = words + [("".join(a for a, _ in words), "".join(b for _, b in words))]
    return words


def score(snip: Snippet, qtokens: list[tuple[str, str]]) -> float:
    """0 when some query word matches nothing, otherwise a ranking score."""
    if not qtokens:
        return 0.0
    union = 0.0
    for q in qtokens:
        best = max(
            (_word_score(q, w) for p in snip.phrases for w in _phrase_words(p)),
            default=0.0,
        )
        best = max([best] + [0.6 * _word_score(q, w) for w in snip.extra])
        if best <= 0:
            return 0.0
        union += best
    best_phrase = 0.0
    for p in snip.phrases:
        words = _phrase_words(p)
        scores = [max(_word_score(q, w) for w in words) for q in qtokens]
        if all(s > 0 for s in scores):
            s = sum(scores) + 3.0 * min(1.0, len(qtokens) / len(p))
            best_phrase = max(best_phrase, s)
    return union + 1.5 * best_phrase


def parse_query(words: list[str]) -> list[tuple[str, str]]:
    toks = token_forms(" ".join(words))
    kept = [t for t in toks if t[0] not in STOPWORDS]
    return kept or toks


def search(snippets: list[Snippet], words: list[str]) -> list[tuple[float, Snippet]]:
    """Ranked matches, best first (stable for equal scores)."""
    qc = "".join(a for a, _ in token_forms(" ".join(words)))
    q = parse_query(words)
    out = []
    for s in snippets:
        sc = score(s, q)
        if sc > 0:
            if qc and qc in s.compacts:
                sc += 100  # exact id/title/alias, any word order excluded but separators ignored
            out.append((sc, s))
    out.sort(key=lambda x: -x[0])
    return out


def clear_top(ranked: list[tuple[float, Snippet]]) -> bool:
    if len(ranked) <= 1:
        return bool(ranked)
    return ranked[0][0] >= 1.3 * ranked[1][0]


def find_by_id(snippets: list[Snippet], sid: str) -> Snippet | None:
    return next((s for s in snippets if s.id == sid), None)
