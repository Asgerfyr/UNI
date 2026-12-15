#!/usr/bin/env python3
"""Find an exam snippet fast.  Usage: python tools/snip.py quick sort  (see --help)."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _sniplib as lib  # noqa: E402

CLIPBOARDS = [["wl-copy"], ["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"],
              ["pbcopy"], ["clip.exe"], ["clip"]]

HELP = """snip - exam snippet finder
  python tools/snip.py quick sort        find (any word order, Danish or English)
  python tools/snip.py hurtigsortering --cpp -c    cpp only, copy to clipboard
  -n 2        pick result number 2 from the list
  --list [topic]    all ids       --complexity [words]   complexity table
  python tools/snip.py answer loop       answer templates (prose for Word): svar loekke, --topic answer
      --plain  ready-to-paste text    --latex  only the math (paste in Word: Alt+=, then paste)
  --check     validate snippet files      -h  full help
"""


def copy_to_clipboard(text: str) -> str | None:
    """Return the tool used, or None if no clipboard tool worked."""
    for cmd in CLIPBOARDS:
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input=text.encode("utf-8"), check=True, timeout=5)
                return cmd[0]
            except (subprocess.SubprocessError, OSError):
                continue
    return None


def load_or_warn():
    snippets, errors, _ = lib.load_all()
    if errors:
        print(f"warning: {len(errors)} snippet problem(s), run --check", file=sys.stderr)
    return snippets


def cmd_check() -> int:
    snippets, errors, warnings = lib.load_all()
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"{len(snippets)} valid snippets, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def cmd_list(topic: str) -> int:
    snippets = load_or_warn()
    topics = [t for t in lib.TOPICS if not topic or t.startswith(topic.lower())]
    if not topics:
        print("unknown topic; choose from:", " ".join(lib.TOPICS))
        return 1
    for t in topics:
        group = [s for s in snippets if s.topic == t]
        if group:
            print(f"[{t}]")
            for s in group:
                print(f"  {s.id:34} {s.title}")
    return 0


def cmd_complexity(words: list[str]) -> int:
    snippets = load_or_warn()
    if words:
        snippets = [s for _, s in lib.search(snippets, words)]
    for s in snippets:
        print(f"{s.id:34} {s.complexity or '-'}")
    return 0 if snippets else 1


def show_answer(s: lib.Snippet, plain: bool, latex: bool, copy: bool) -> int:
    meta = [f"== {s.title} ({s.id}) =="]
    if s.notes:
        meta.append(f"notes: {s.notes}")
    print("\n".join(meta), file=sys.stderr)
    if latex:
        parts = lib.latex_parts(s.answer)
        if not parts:
            print("(no math in this answer)", file=sys.stderr)
        text = "\n".join(parts) + ("\n" if parts else "")
    elif plain or copy:
        text = s.body("answer")
    else:
        text = lib.answer_raw(s.answer)
    sys.stdout.write(text)
    if copy:
        tool = copy_to_clipboard(text if (latex or plain) else s.body("answer"))
        what = "math" if latex else "text"
        print(f"(copied {what} via {tool})" if tool else
              "(no clipboard tool found: wl-copy/xclip/xsel/pbcopy/clip; text printed above)", file=sys.stderr)
    return 0


def show(s: lib.Snippet, kind: str | None, copy: bool, plain: bool = False, latex: bool = False) -> int:
    if s.answer and not (s.pseudo or s.cpp):
        return show_answer(s, plain, latex, copy)
    if plain or latex:
        print(f"'{s.id}' is not an answer template (--plain/--latex apply to answers only)", file=sys.stderr)
        return 1
    kinds = [kind] if kind else [k for k in ("pseudo", "cpp") if getattr(s, k)]
    if kind and not getattr(s, kind):
        print(f"'{s.id}' has no {kind} version", file=sys.stderr)
        return 1
    meta = [f"== {s.title} ({s.id}) =="]
    if s.complexity:
        meta.append(f"complexity: {s.complexity}")
    if s.notes:
        meta.append(f"notes: {s.notes}")
    single = len(kinds) == 1
    print("\n".join(meta), file=sys.stderr if single else sys.stdout)
    for k in kinds:
        if not single:
            print(f"\n--- {k} ---")
        sys.stdout.write(s.body(k))
    if copy:
        text = s.body(kinds[0])
        tool = copy_to_clipboard(text)
        print(f"(copied {kinds[0]} via {tool})" if tool else
              "(no clipboard tool found: wl-copy/xclip/xsel/pbcopy/clip; code printed above)",
              file=sys.stderr)
    return 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="snip", description="Find exam snippets by name, alias, "
                                 "Danish or English, any word order, typos tolerated.")
    ap.add_argument("words", nargs="*", help="search words")
    ap.add_argument("--cpp", action="store_true", help="only the C++ version")
    ap.add_argument("--pseudo", action="store_true", help="only the pseudocode version")
    ap.add_argument("--topic", metavar="T", help="only this topic (e.g. answer); alone: list it")
    ap.add_argument("--plain", action="store_true", help="answers: plain text, tab stops as default words")
    ap.add_argument("--latex", action="store_true", help="answers: only the math, unwrapped, for Word's equation box")
    ap.add_argument("-c", "--copy", action="store_true", help="copy code to clipboard")
    ap.add_argument("-n", type=int, metavar="N", help="pick result number N")
    ap.add_argument("--list", nargs="?", const="", metavar="TOPIC", help="list ids by topic")
    ap.add_argument("--check", action="store_true", help="validate snippet files")
    ap.add_argument("--complexity", action="store_true", help="complexity table")
    a = ap.parse_args(argv)

    if a.check:
        return cmd_check()
    if a.list is not None:
        return cmd_list(a.list)
    if a.complexity:
        return cmd_complexity(a.words)
    if a.topic and not a.words:
        return cmd_list(a.topic)
    if not a.words:
        print(HELP)
        return 0
    kind = "cpp" if a.cpp else "pseudo" if a.pseudo else None
    if a.cpp and a.pseudo:
        kind = None

    pool = load_or_warn()
    if a.topic:
        pool = [x for x in pool if x.topic.startswith(a.topic.lower())]
    ranked = lib.search(pool, a.words)
    if not ranked:
        print("no match for:", " ".join(a.words), "\ntry: --list", file=sys.stderr)
        return 1
    if a.n is not None:
        if not 1 <= a.n <= len(ranked):
            print(f"-n must be 1..{len(ranked)}", file=sys.stderr)
            return 1
        return show(ranked[a.n - 1][1], kind, a.copy, a.plain, a.latex)
    if lib.clear_top(ranked):
        return show(ranked[0][1], kind, a.copy, a.plain, a.latex)

    ranked = ranked[:9]
    for i, (_, s) in enumerate(ranked, 1):
        print(f"{i}) {s.id:32} {s.title}", file=sys.stderr)
    if sys.stdin.isatty():
        try:
            pick = input("number> ").strip()
        except (EOFError, KeyboardInterrupt):
            return 1
        if pick.isdigit() and 1 <= int(pick) <= len(ranked):
            return show(ranked[int(pick) - 1][1], kind, a.copy, a.plain, a.latex)
        print("no selection", file=sys.stderr)
        return 1
    print("several matches: repeat with -n NUMBER", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
