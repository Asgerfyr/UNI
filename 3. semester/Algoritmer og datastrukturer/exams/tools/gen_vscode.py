#!/usr/bin/env python3
"""Generate VS Code snippets + CHEATSHEET.md + COMPLEXITY.md from snippets/*.toml."""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _sniplib as lib  # noqa: E402

MAX_PREFIXES = 80
SEPS = (" ", "-", "_", "")


def name_variants(name: str) -> list[str]:
    """Prefix spellings of one name, most useful first (ordered, deduped later)."""
    raw = name.strip().lower()
    forms = lib.token_forms(name)
    ae_words = [a for a, _ in forms]
    plain_words = [b for _, b in forms]
    out = [raw]
    for words in (ae_words, plain_words):
        out += [sep.join(words) for sep in SEPS]
    if len(ae_words) > 1:  # raw (unfolded) with separators too
        out += [sep.join(raw.replace("-", " ").replace("_", " ").split()) for sep in SEPS]
    if 1 < len(ae_words) <= 3:
        for words in (ae_words, plain_words):
            for perm in itertools.permutations(words):
                out += [sep.join(perm) for sep in SEPS]
    return out


def prefixes_for(snip: lib.Snippet) -> list[str]:
    seen: dict[str, None] = {}
    names = [snip.id, *snip.aliases, snip.title]
    # tier 1: the spellings of every name as written/folded, tier 2: everything else
    per_name = [name_variants(n) for n in names]
    for tier in (slice(0, 4), slice(4, None)):
        for variants in per_name:
            for p in variants[tier]:
                if p and p not in seen:
                    seen[p] = None
    return list(seen)[:MAX_PREFIXES]


def vscode_body(text: str) -> list[str]:
    return text.strip("\n").rstrip().split("\n")


def build(snippets: list[lib.Snippet]) -> tuple[dict, list[str]]:
    owner: dict[str, str] = {}
    log: list[str] = []
    entries: dict[str, dict] = {}
    for s in snippets:
        base = []
        for p in prefixes_for(s):
            if p in owner and owner[p] != s.id:
                log.append(f"prefix clash '{p}': kept for {owner[p]}, dropped for {s.id}")
                continue
            owner[p] = s.id
            base.append(p)
        desc = s.title + (f" | {s.complexity}" if s.complexity else "")
        for kind in ("pseudo", "cpp"):
            body = getattr(s, kind)
            if not body:
                continue
            pre = base
            if kind == "cpp":
                pre = []
                for p in base:
                    q = p + ".cpp"
                    if owner.get(q, s.id) != s.id:
                        log.append(f"prefix clash '{q}': dropped for {s.id}")
                        continue
                    owner[q] = s.id
                    pre.append(q)
            if pre:
                entries[f"{s.title} ({kind})"] = {
                    "prefix": pre,
                    "body": vscode_body(body),
                    "description": f"[{kind}] {desc}",
                }
    return entries, log


def cheatsheet(snippets: list[lib.Snippet]) -> str:
    out = ["# Cheat sheet (generated, do not edit)", ""]
    for t in lib.TOPICS:
        group = [s for s in snippets if s.topic == t]
        if not group:
            continue
        out += [f"## {t}", ""]
        for s in group:
            out.append(f"### {s.title} (`{s.id}`)")
            out.append("")
            out.append("Aliases: " + ", ".join(s.aliases))
            if s.complexity:
                out.append(f"\nComplexity: {s.complexity}")
            if s.notes:
                out.append(f"\nNotes: {s.notes}")
            kind = "pseudo" if s.pseudo else "cpp"
            out += ["", "```" + ("text" if kind == "pseudo" else "cpp"), s.body(kind).rstrip(), "```", ""]
    return "\n".join(out) + "\n"


def complexity_table(snippets: list[lib.Snippet]) -> str:
    out = ["# Complexity (generated, do not edit)", "", "| Topic | Snippet | Complexity |", "|---|---|---|"]
    for s in sorted(snippets, key=lambda s: (lib.TOPICS.index(s.topic), s.id)):
        c = (s.complexity or "-").replace("|", "\\|")
        out.append(f"| {s.topic} | {s.title} (`{s.id}`) | {c} |")
    return "\n".join(out) + "\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    snippets, errors, _ = lib.load_all()
    for e in errors:
        print("skipped (invalid):", e, file=sys.stderr)
    entries, log = build(snippets)
    for line in log[:8]:
        print("note:", line, file=sys.stderr)
    if len(log) > 8:
        print(f"note: ... and {len(log) - 8} more prefix clashes (first owner wins)", file=sys.stderr)
    out = lib.ROOT.parent / ".vscode" / "exam.code-snippets"
    write(out, json.dumps(entries, indent=2, ensure_ascii=False) + "\n")
    write(lib.ROOT / "generated" / "CHEATSHEET.md", cheatsheet(snippets))
    write(lib.ROOT / "generated" / "COMPLEXITY.md", complexity_table(snippets))
    nprefix = sum(len(e["prefix"]) for e in entries.values())
    print(f"{len(snippets)} snippets -> {len(entries)} VS Code entries, {nprefix} prefixes, "
          f"{len(log)} clashes, {len(errors)} invalid skipped")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
