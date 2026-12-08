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
          "design strings complexity checklist").split()
REQUIRED = ("id", "title", "topic", "aliases")
KNOWN = set(REQUIRED) | {"complexity", "notes", "pseudo", "cpp", "tags", "checklist"}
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
        if d.get("checklist") and not (self.pseudo or self.cpp):
            self.pseudo, self.cpp = checklist_bodies(d["checklist"])
        self.source = source
        self._index()

    def body(self, kind: str) -> str:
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
    for k in ("id", "title", "topic", "complexity", "notes", "pseudo", "cpp", "checklist"):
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
    bodies = [k for k in ("pseudo", "cpp", "checklist") if k in d]
    if not bodies:
        errs.append(f"{where}: needs at least one of 'pseudo' / 'cpp' / 'checklist'")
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
